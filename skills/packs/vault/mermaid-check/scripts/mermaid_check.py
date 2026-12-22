#!/usr/bin/env python3
"""Fast text check of the mermaid diagrams in notes. Finds known traps; only a render proves a diagram works.

    python mermaid_check.py <note-or-folder> [...]

Reports, with file and line:
  - a fence that is never closed, or a diagram that swallowed headings or another code block
  - round brackets in a label without quotes:  A[Test (Pact)]  needs  A["Test (Pact)"]
  - a label that starts like a list ("1. Name"), which mermaid turns into an error text
  - &#40; and similar, which show up as "&("; mermaid's own form is #40;
  - a title glued to a colour (#1FB854#000000), and more than one %%{init}%% line
Exit code: 0 clean, 1 something found, 2 no notes. Python standard library only.
"""
import re
import sys
from pathlib import Path

FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")


def diagrams(lines):
    """Yield (line number, body, closed) for each mermaid block."""
    fence, tag, start = None, "", 0
    for i, line in enumerate(lines):
        m = FENCE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                if tag.startswith("mermaid"):
                    yield start, lines[start:i], True
                fence = None
        elif m:
            fence, tag, start = m.group(1), m.group(2).strip(), i + 1
    if fence and tag.startswith("mermaid"):
        yield start, lines[start:], False


def problems(body, closed):
    if not closed:
        yield 0, "never closed"
    if sum(x.strip().startswith("%%{init") for x in body) > 1:
        yield 0, "more than one init line"
    for n, line in enumerate(body, 1):
        if re.match(r"\s*(```|#{1,6} )", line):
            yield n, "a heading or another code block sits inside the diagram"
        if line.strip().startswith("%%"):
            continue
        bare = re.sub(r'"[^"]*"', '""', line)
        if re.search(r"\w\[[^\[\]]*[^\[\](/\\]\([^\[\]]*\]", bare):
            yield n, "round brackets in a label without quotes"
        if re.search(r'"\d+\.\s', line):
            yield n, "label starts like a list"
        if re.search(r"&#\d+;", line):
            yield n, "&#..; shows as text, write #..;"
        if re.search(r"#[0-9A-Fa-f]{6}#", line):
            yield n, "two colours glued together"


def main(args):
    files = []
    for a in args:
        p = Path(a)
        files += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    if not files:
        print(__doc__)
        return 2
    blocks = found = 0
    for f in files:
        for start, body, closed in diagrams(f.read_text(encoding="utf-8").splitlines()):
            blocks += 1
            for n, text in problems(body, closed):
                found += 1
                print(f"{f}:{start + n}: {text}")
    print(f"{len(files)} notes, {blocks} diagrams, {found} problems")
    return 1 if found else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
