#!/usr/bin/env python3
"""Replace long dashes in notes from a plan: count them, preview the lines, then write.

    python dash_plan.py scan    <root>                    # how many, and where (prose, header, code)
    python dash_plan.py list    <root> > plan.json        # a plan to fill in: one "?" for each dash
    python dash_plan.py preview <root> plan.json [--all]  # the finished lines that read wrong
    python dash_plan.py write   <root> plan.json [--accept-flags]

The plan is {"note.md": {"12": [":", ","]}}: line number, then one token per dash from left to right.
  ":"  explanation or label    ","  aside                    ";"  two full sentences
  "P"  new sentence            "SP" same, after ? ! ...      "("  and ")" a pair of brackets
  "BOLD" colon inside **Label**    "MID" middle dot (# 01 · Title)    "..." a broken-off thought
  "N/A" an empty table cell    "KEEP" the dash is the subject

`write` changes nothing unless every line fits: right number of dashes, no "?", not in the frontmatter
or in a code block, and no line flagged (or you looked and passed --accept-flags). Line endings stay
as they were. Why a preview: a token is chosen from the words around one dash, so it cannot see that
the line already has a colon. Only the finished line shows that.
Exit code: 0 clean, 1 flagged or refused, 2 wrong use. Python standard library only.
"""
import json
import re
import sys
from pathlib import Path

DASH = "\u2014"
SKIP = {".git", ".obsidian", ".trash", "node_modules"}
PLAIN = {":": ": ", ",": ", ", ";": "; ", "(": " (", ")": ") ", "MID": " \u00b7 ", "...": "... ", "N/A": " N/A "}
FLAGS = [
    (r":\s+(and|but|so|yet|because|which|who|while|whereas)\b", "colon before a joining word"),
    (r"::", "double colon"), (r",,", "double comma"), (r"[,;:]\s*\.(?!\.)", "comma or colon before a full stop"),
    (r"\?\s*\.", "full stop after ?"), (r"\s[,.;](?=\s|$)", "space before punctuation"),
    (r"(?<!\.\.)[?!.]\s+[a-z]", "small letter after a sentence"),
]


def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def notes(root):
    root = Path(root)
    if root.is_file():
        return root.parent, [root]
    return root, [p for p in sorted(root.rglob("*.md")) if not SKIP & set(p.relative_to(root).parts)]


def zones(lines):
    """For each line: 'header', 'code' or 'prose'."""
    out, fence, header = [], None, bool(lines) and lines[0].strip() == "---"
    for i, line in enumerate(lines):
        if header:
            out.append("header")
            header = not (i and line.strip() == "---")
            continue
        m = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if fence:
            out.append("code")
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                fence = None
        elif m:
            fence = m.group(1)
            out.append("code")
        else:
            out.append("prose")
    return out


def render(line, tokens):
    """The finished line. Raises ValueError when a token does not fit."""
    parts = line.split(DASH)
    out = parts[0]
    for tok, nxt in zip(tokens, parts[1:]):
        if tok == "KEEP":
            out += DASH + nxt
            continue
        left, right = out.rstrip(), nxt.lstrip()
        if tok == "BOLD":
            if not left.endswith("**"):
                raise ValueError("BOLD needs ** right before the dash")
            out = left[:-2] + ":** " + right
        elif tok in ("P", "SP"):
            ends = left.rstrip("*_\"')").endswith(("?", "!", "...", "."))
            if (tok == "SP") != ends:
                raise ValueError("SP is only for after ? ! or ..., P for everything else")
            out = left + (" " if tok == "SP" else ". ") + right[:1].upper() + right[1:]
        elif tok in PLAIN:
            out = left + PLAIN[tok] + right
        else:
            raise ValueError(f"unknown token {tok!r}")
    return out


def flags(old, new):
    hits = [label for pat, label in FLAGS if len(re.findall(pat, new)) > len(re.findall(pat, old))]
    if new.count(": ") >= 2 and new.count(": ") > old.count(": ") and not new.lstrip().startswith("|"):
        hits.append("two colons")
    return hits


def main(argv):
    if len(argv) < 3 or argv[1] not in ("scan", "list", "preview", "write") or not Path(argv[2]).exists():
        print(__doc__)
        return 2
    mode = argv[1]
    root, files = notes(argv[2])
    if mode in ("scan", "list"):
        total, plan = {"prose": 0, "header": 0, "code": 0}, {}
        for p in files:
            lines = read(p).splitlines()
            rel, here = p.relative_to(root).as_posix(), {"prose": 0, "header": 0, "code": 0}
            for n, (line, zone) in enumerate(zip(lines, zones(lines)), 1):
                k = line.count(DASH)
                here[zone] += k
                if k and zone == "prose":
                    plan.setdefault(rel, {})[str(n)] = ["?"] * k
            for z in total:
                total[z] += here[z]
            if mode == "scan" and any(here.values()):
                print(f"{rel}: " + ", ".join(f"{v} {z}" for z, v in here.items() if v))
        print(json.dumps(plan, ensure_ascii=False, indent=1) if mode == "list"
              else f"{len(files)} notes: " + ", ".join(f"{v} {z}" for z, v in total.items()))
        return 0
    if len(argv) < 4:
        print(__doc__)
        return 2

    plan, refused, flagged, planned, ready = json.loads(read(argv[3])), 0, 0, 0, []
    for rel, spec in plan.items():
        path = root / rel
        if not path.is_file():
            print(f"REFUSED {rel}: no such note")
            refused += 1
            continue
        raw = read(path).splitlines(keepends=True)
        zone = zones([x.rstrip("\r\n") for x in raw])
        for key in sorted(spec, key=int):
            n, planned = int(key), planned + 1
            try:
                if not 1 <= n <= len(raw):
                    raise ValueError("no such line")
                old = raw[n - 1].rstrip("\r\n")
                if zone[n - 1] != "prose":
                    raise ValueError(f"this line is {zone[n - 1]}, edit it by hand")
                if old.count(DASH) != len(spec[key]):
                    raise ValueError(f"{old.count(DASH)} dashes but {len(spec[key])} tokens; make the plan again")
                new = render(old, spec[key])
            except ValueError as e:
                print(f"REFUSED {rel}:{n}: {e}")
                refused += 1
                continue
            hits = flags(old, new)
            flagged += bool(hits)
            if hits or ("--all" in argv and len(spec[key]) > 1):
                print(f"\n[{', '.join(hits) or 'ok'}] {rel}:{n}\n  before: {old.strip()[:200]}\n  after:  {new.strip()[:200]}")
            raw[n - 1] = new + raw[n - 1][len(old):]
        ready.append((path, "".join(raw)))
    print(f"\n{planned} lines planned, {flagged} flagged, {refused} refused")
    if mode == "write":
        if refused or (flagged and "--accept-flags" not in argv):
            print("Nothing was changed.")
            return 1
        for path, text in ready:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        print(f"{len(ready)} notes changed")
        return 0
    return 1 if refused or flagged else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
