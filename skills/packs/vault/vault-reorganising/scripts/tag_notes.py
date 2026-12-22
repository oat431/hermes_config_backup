#!/usr/bin/env python3
"""Add or remove tags in the frontmatter of many notes, by folder. Shows the change first.

    python tag_notes.py <vault> rules.json            # shows what would change
    python tag_notes.py <vault> rules.json --write    # changes the notes

rules.json, checked in order:
    [{"folder": "Database", "add": ["database"]},
     {"folder": "Database/Graphs", "add": ["graph-db"], "remove": ["graphs"]},
     {"name": "*Overview*", "add": ["overview"]}]

"folder" matches whole folder names from the vault root, never part of a word, so "Graph" does not
hit "GraphQL". "name" is a file pattern. Only the tags are touched: other fields, their order and the
line endings stay as they were. Notes whose tags cannot be read safely are listed and skipped.
Python standard library only.
"""
import fnmatch
import json
import re
import sys
from pathlib import Path

SKIP = {".git", ".obsidian", ".trash", "node_modules"}


def wanted(rel, rules):
    add, remove = [], set()
    for r in rules:
        folder = r.get("folder", "").strip("/")
        if folder and not (rel.lower() + "/").startswith(folder.lower() + "/"):
            continue
        if "name" in r and not fnmatch.fnmatch(rel.rsplit("/", 1)[-1].lower(), r["name"].lower()):
            continue
        add += r.get("add", [])
        remove |= set(r.get("remove", []))
    return add, remove


def retag(text, add, remove):
    """Return the new text, or None when the tags cannot be read safely."""
    nl = "\r\n" if "\r\n" in text else "\n"
    m = re.match(r"---\r?\n(.*?\r?\n)?---[ \t]*(?=\r?\n|$)", text, re.S)
    if not m:
        return f"---{nl}tags: [{', '.join(add)}]{nl}---{nl}{nl}{text}" if add else text
    head = m.group(1) or ""
    t = re.search(r"^tags:[ \t]*(.*?)(\r?\n)((?:[ \t]*-[ \t]+.*\r?\n)*)", head, re.M)
    if not t:
        if re.search(r"^tags\s*:", head, re.M):
            return None
        return text if not add else f"---{nl}{head}tags: [{', '.join(add)}]{nl}{text[m.start() + 3 + len(nl) + len(head):]}"
    inline, items = t.group(1).strip(), t.group(3)
    if inline and items or "#" in inline or (inline.startswith("[") != inline.endswith("]")):
        return None
    raw = inline.strip("[]").split(",") if inline else [re.sub(r"^\s*-\s+", "", x) for x in items.splitlines()]
    old = [x.strip().strip("\"'") for x in raw if x.strip()]
    new = [x for x in old if x not in remove]
    new += [x for i, x in enumerate(add) if x not in new and x not in remove and x not in add[:i]]
    if new == old:
        return text
    if items:
        lead = re.match(r"[ \t]*", items).group(0)
        block = f"tags:{t.group(2)}" + "".join(f"{lead}- {x}{t.group(2)}" for x in new)
    else:
        block = f"tags: [{', '.join(new)}]{t.group(2)}"
    start = m.start(1)
    return text[:start + t.start()] + block + text[start + t.end():]


def main(argv):
    if len(argv) < 3 or not Path(argv[1]).is_dir():
        print(__doc__)
        return 2
    root, rules = Path(argv[1]), json.loads(Path(argv[2]).read_text(encoding="utf-8"))
    changed, skipped = 0, []
    for p in sorted(root.rglob("*.md")):
        parts = p.relative_to(root)
        if SKIP & set(parts.parts):
            continue
        rel = parts.as_posix()
        add, remove = wanted(rel, rules)
        if not add and not remove:
            continue
        with open(p, encoding="utf-8", newline="") as f:
            text = f.read()
        new = retag(text, add, remove)
        if new is None:
            skipped.append(rel)
        elif new != text:
            changed += 1
            print(f"{rel}: +{add}" + (f" -{sorted(remove)}" if remove else ""))
            if "--write" in argv:
                with open(p, "w", encoding="utf-8", newline="") as f:
                    f.write(new)
    for rel in skipped:
        print(f"SKIPPED, tags not in a form I can edit safely: {rel}")
    print(f"{changed} notes " + ("changed" if "--write" in argv else "would change (add --write)"))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
