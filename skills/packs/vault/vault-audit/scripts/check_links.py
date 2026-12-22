#!/usr/bin/env python3
"""Check the [[links]] of an Obsidian vault, and repair them from a map you wrote.

    python check_links.py <vault> [--under FOLDER] [--collisions] [--json FILE]
    python check_links.py <vault> --map map.json            # shows what would change
    python check_links.py <vault> --map map.json --write    # changes the notes

A link counts as:
  ok         one file matches: exact path, unique end of a path, unique name, or a name in the same folder
  ambiguous  several files match, so Obsidian picks one for you
  relative   starts with ../ or ./ and the file is there (works from that folder only)
  broken     nothing matches; "maybe" names files that match once numbers, case and _ - are ignored

The map is {"old target": "new target"}, without brackets. Aliases, #headings and line endings stay as
they were. A map entry is refused when the old target still works or the new one does not exist.
Code blocks and inline code are skipped. Exit code: 0 clean, 1 broken links or a refused map, 2 wrong use.
Python standard library only.
"""
import argparse
import collections
import json
import posixpath
import re
import sys
from pathlib import Path

SKIP = {".git", ".obsidian", ".trash", "node_modules"}
LINK = re.compile(r"\[\[([^\[\]\n]+?)\]\]")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
INLINE = re.compile(r"(`+)(?:.*?)\1")


def split_link(inner):
    """'Note#Part\\|shown' -> ('Note', '#Part', '\\|shown')"""
    m = re.match(r"(.*?)((?:#[^|\\]*)?)((?:\\?\|.*)?)$", inner, re.S)
    return m.group(1).strip(), m.group(2), m.group(3)


def loose(name):
    name = re.sub(r"^\d+(?:\.\d+)*[ _.\-]+", "", name.strip())
    return re.sub(r"[\s_\-,]+", " ", name).strip().lower()


class Vault:
    def __init__(self, root):
        self.root = Path(root)
        self.paths, self.names, self.loose = set(), collections.defaultdict(list), collections.defaultdict(set)
        self.notes = []
        for p in sorted(self.root.rglob("*")):
            rel = p.relative_to(self.root)
            if SKIP & set(rel.parts) or not p.is_file():
                continue
            rel = rel.as_posix()
            key = rel[:-3] if rel.lower().endswith(".md") else rel
            self.paths.add(key.lower())
            self.names[posixpath.basename(key).lower()].append(key)
            if key != rel:
                self.notes.append(p)
                self.loose[loose(posixpath.basename(key))].add(key)

    def check(self, target, folder):
        t = target.replace("\\", "/").strip("/")
        if t.lower().endswith(".md"):
            t = t[:-3]
        low = t.lower()
        if not low:
            return "ok"                                   # [[#heading]] in the same note
        if low.startswith(("../", "./")):
            full = posixpath.normpath(posixpath.join(folder.lower(), low))
            return "relative" if full in self.paths else "broken"
        if low in self.paths:
            return "ok"
        found = [k for k in self.names.get(posixpath.basename(low), [])
                 if "/" not in low or k.lower().endswith("/" + low)]
        if not found:
            return "broken"
        near = [k for k in found if posixpath.dirname(k).lower() == folder.lower()]
        return "ok" if len(found) == 1 or ("/" not in low and near) else "ambiguous"

    def maybe(self, target):
        return sorted(self.loose.get(loose(posixpath.basename(target.replace("\\", "/"))), []))


def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def links_in(text):
    """Yield (start, end, inner) of each link outside code."""
    pos, fence = 0, None
    for line in text.splitlines(keepends=True):
        m = FENCE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                fence = None
        elif m:
            fence = m.group(1)
        else:
            code = [c.span() for c in INLINE.finditer(line)]
            for k in LINK.finditer(line):
                if not any(a <= k.start() < b for a, b in code):
                    yield pos + k.start(1), pos + k.end(1), k.group(1)
        pos += len(line)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("vault")
    ap.add_argument("--under", default="", help="only look at notes in this folder (links may go anywhere)")
    ap.add_argument("--collisions", action="store_true", help="list names that only differ in number, case, _ or -")
    ap.add_argument("--json", metavar="FILE", help="save the result as JSON")
    ap.add_argument("--map", metavar="FILE", help='repair with {"old target": "new target"}')
    ap.add_argument("--write", action="store_true", help="with --map: change the notes")
    a = ap.parse_args()
    if not Path(a.vault).is_dir():
        print(f"not a folder: {a.vault}")
        return 2
    vault = Vault(a.vault)
    under = a.under.replace("\\", "/").strip("/").lower()
    notes = [p for p in vault.notes
             if not under or p.relative_to(vault.root).as_posix().lower().startswith(under + "/")]
    if not notes:
        print("no notes found there")
        return 2

    if a.map:
        table = {k.lower(): v for k, v in json.loads(Path(a.map).read_text(encoding="utf-8")).items()}
        refused = [f"new target does not work: {v}" for v in table.values() if vault.check(v.split("#")[0], "") != "ok"]
        changes = []
        for p in notes:
            rel, text, edits = p.relative_to(vault.root).as_posix(), read(p), []
            for start, end, inner in links_in(text):
                target, anchor, alias = split_link(inner)
                if target.lower() not in table:
                    continue
                if vault.check(target, posixpath.dirname(rel)) in ("ok", "relative"):
                    refused.append(f"old target still works: [[{target}]] in {rel}")
                    continue
                edits.append((start, end, table[target.lower()] + anchor + alias))
            if edits:
                changes.append((p, rel, text, edits))
        for r in sorted(set(refused)):
            print("REFUSED", r)
        if refused:
            print("Nothing was changed.")
            return 1
        for p, rel, text, edits in changes:
            for start, end, new in reversed(edits):
                print(f"{rel}: [[{text[start:end]}]] -> [[{new}]]")
                text = text[:start] + new + text[end:]
            if a.write:
                with open(p, "w", encoding="utf-8", newline="") as f:
                    f.write(text)
        n = sum(len(c[3]) for c in changes)
        print(f"{n} links in {len(changes)} notes " + ("changed" if a.write else "would change (add --write)"))
        return 0

    count, bad = collections.Counter(), {"broken": collections.defaultdict(list), "ambiguous": collections.defaultdict(list)}
    for p in notes:
        rel = p.relative_to(vault.root).as_posix()
        for _, _, inner in links_in(read(p)):
            target = split_link(inner)[0]
            state = vault.check(target, posixpath.dirname(rel))
            count[state] += 1
            if state in bad:
                bad[state][target].append(rel)
    print(f"{len(notes)} notes, {sum(count.values())} links: " +
          ", ".join(f"{count[s]} {s}" for s in ("ok", "ambiguous", "relative", "broken")))
    for state, targets in bad.items():
        for target, where in sorted(targets.items(), key=lambda x: (-len(x[1]), x[0])):
            hint = vault.maybe(target) if state == "broken" else vault.names[posixpath.basename(target.replace("\\", "/")).lower()]
            print(f"{state} [[{target}]] x{len(where)} in {', '.join(sorted(set(where))[:3])}"
                  + (f"  maybe: {'; '.join(hint[:4])}" if hint else ""))
    if a.collisions:
        for name, keys in sorted(vault.loose.items()):
            if len({posixpath.basename(k).lower() for k in keys}) > 1:
                print(f"collision '{name}': {'; '.join(sorted(keys))}")
    if a.json:
        Path(a.json).write_text(json.dumps({"count": count, **bad}, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if bad["broken"] else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
