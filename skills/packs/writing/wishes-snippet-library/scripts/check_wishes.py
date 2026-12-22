"""Mechanical checks for the wish snippet files. Reads only; standard library only.

Usage: python check_wishes.py FOLDER_OR_FILE [...]

It cannot tell whether a quote is genuine. Exit code 1 when something was found.
"""
import re
import sys
from pathlib import Path

THAI = re.compile(r"[\u0e00-\u0e7f]")
META = re.compile(r"^\s*\**\s*\*?(Translit|EN|Source)\b[^:]*:", re.I)
BARE = re.compile(r"\[\[00_overview(?:[|#][^\]]*)?\]\]")
TYPE_FILE = re.compile(r"^\d\d-.*-Wishes\.md$")


def check(path):
    found, section, fence, prev = [], "", 0, ""
    lines = path.read_text(encoding="utf-8").splitlines()
    for n, line in enumerate(lines, 1):
        if "\u2014" in line:
            found.append((n, "long dash"))
        if BARE.search(line):
            found.append((n, "link the overview with its path: [[wishes/00_overview]]"))
        if line.startswith("```"):
            if fence:
                fence = 0
                if n < len(lines) and lines[n].strip():
                    found.append((n, "no empty line after the code block"))
            else:
                fence = n
                if prev.strip():
                    found.append((n, "no empty line before the code block"))
        elif fence:
            if META.match(line):
                found.append((n, "source or meaning inside the code block"))
        elif line.startswith("## "):
            section = line
        if fence and TYPE_FILE.match(path.name) and THAI.search(line):
            numbered = re.match(r"## (\d)\.", section)
            if numbered and "Thai" not in section:
                found.append((n, f"Thai wish in section {numbered.group(1)}"))
        prev = line
    if fence:
        found.append((fence, "code block is never closed"))
    return found


def main(args):
    if not args:
        print(__doc__)
        return 2
    files = []
    for a in map(Path, args):
        files += sorted(a.glob("*.md")) if a.is_dir() else [a]
    total = 0
    for f in files:
        for n, what in check(f):
            total += 1
            print(f"{f.name}:{n}: {what}")
    print(f"{len(files)} files, {total} findings")
    return 1 if total else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
