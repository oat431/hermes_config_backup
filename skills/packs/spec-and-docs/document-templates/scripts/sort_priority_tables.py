#!/usr/bin/env python3
"""Sort Markdown tables by their Priority column: red, yellow, green, then by the first column.

    python sort_priority_tables.py FILE            show which tables would change
    python sort_priority_tables.py FILE --write    change the file

Only tables with a column called "Priority" are touched. Code blocks are skipped.
A table with a row of a different width is left alone and reported.
"""
import argparse
import re
import sys
from pathlib import Path

ORDER = {"\U0001f534": 0, "\U0001f7e1": 1, "\U0001f7e2": 2}


def cells(line):
    # A pipe inside `code`, or written as \|, doesn't separate cells.
    masked = re.sub(r"`[^`]*`|\\\|", lambda m: "\0" * len(m.group()), line.strip())
    cuts = [m.start() for m in re.finditer(r"\|", masked)]
    text = line.strip()
    return [text[a + 1:b].strip() for a, b in zip(cuts, cuts[1:])]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    lines = args.file.read_bytes().decode("utf-8").splitlines(keepends=True)
    changed = skipped = 0
    fence = None
    i = 0
    while i < len(lines):
        mark = re.match(r"\s*(```+|~~~+)", lines[i])
        if mark:
            fence = None if fence == mark.group(1)[0] else fence or mark.group(1)[0]
        if fence or i + 1 >= len(lines) or not lines[i].startswith("|") or not re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            i += 1
            continue
        end = i + 2
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        head, rows = cells(lines[i]), lines[i + 2:end]
        if "Priority" in head:
            col = head.index("Priority")
            if any(len(cells(r)) != len(head) for r in rows):
                print(f"line {i + 1}: a row has a different number of cells; left alone")
                skipped += 1
            else:
                def key(row):
                    c = cells(row)
                    return ORDER.get(c[col][:1], 3), c[0].strip("*[] ").lower()
                ends = [re.search(r"(\r?\n)?$", r).group() for r in rows]
                new = [r.rstrip("\r\n") for r in sorted(rows, key=key)]
                new = [r + e for r, e in zip(new, ends)]
                if new != rows:
                    print(f"line {i + 1}: {len(rows)} rows, order changes")
                    lines[i + 2:end] = new
                    changed += 1
        i = end

    print(f"{changed} tables to sort, {skipped} left alone")
    if args.write and changed:
        args.file.write_bytes("".join(lines).encode("utf-8"))
        print("Written.")
    return 1 if skipped else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
