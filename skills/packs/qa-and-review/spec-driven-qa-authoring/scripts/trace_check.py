#!/usr/bin/env python3
"""Compare requirement IDs with test case IDs in a folder of Markdown files. Changes nothing.

Usage: python trace_check.py DOCS_FOLDER [--req REGEX] [--case REGEX]

By default it expects document-kit names and IDs:
  SRS-*.md  AC-01.2.3, NFR-01.1     SEC-*.md  SEC-R-01.1
  TP-*.md   TC-01.1 (cases)         TR-*.md   results per case
With --req and --case, requirements are read from every file that isn't a TP, TR or test file.
Exit code 1 if there is anything to look at, 2 if there was nothing to compare.
"""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

REQ = r"(?:AC-\d+\.\d+\.\d+|NFR-(?:\d+|G)\.\d+|SEC-R-\d+\.\d+)"
CASE = r"TC-\d+\.\d+"
# [name], [n / N], [YYYY-MM-DD]; not [x] tasks, [[wikilinks]], [text](links) or [^notes]
PLACEHOLDER = re.compile(r"(?<!\[)\[(?![xX]\]|\[|\^)[A-Za-z][^\[\]\n]{0,80}\](?![\](:])")


def body(path):
    """Text without frontmatter, comments and code, so examples don't count."""
    text = path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return re.sub(r"```.*?```", "", text, flags=re.S)


def cells(line):
    return [c.strip(" *`") for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--req", help="pattern for requirement IDs, e.g. \"AC-\\d+[a-z]?\"")
    ap.add_argument("--case", help="pattern for test case IDs, e.g. \"TC-\\d+\"")
    a = ap.parse_args()
    root = Path(a.folder)
    if not root.is_dir():
        sys.exit(f"Not a folder: {root}")
    edge = r"(?<![\w.-]){}(?![\w-]|\.\d)"
    req, case = re.compile(edge.format(a.req or REQ)), re.compile(edge.format(a.case or CASE))
    own = bool(a.req or a.case)

    reqs, cases, verifies, results = {}, defaultdict(list), defaultdict(set), defaultdict(set)
    holes = {}
    for path in sorted(root.rglob("*.md")):
        name, text = path.name, body(path)
        # NN in the name means it's the blank template itself
        if re.search(r"-NN\b", name):
            continue
        plan = name.startswith("TP-") or (own and "test" in name.lower() and "report" not in name.lower())
        record = name.startswith("TR-") or (own and "report" in name.lower())
        found = PLACEHOLDER.findall(text)
        if found:
            holes[name] = found
        if plan:
            for line in text.splitlines():
                row = cells(line)
                heads = case.findall(row[0]) if row else []
                if heads and req.search(line):
                    cases[heads[0]].append(name)
                    verifies[heads[0]].update(req.findall(line))
        elif record:
            for line in text.splitlines():
                for c in case.findall(line):
                    results[c].add(name)
        elif own or name.startswith(("SRS-", "SEC-")):
            for r in req.findall(text):
                reqs.setdefault(r, name)

    if not reqs and not cases:
        print("No requirement or case IDs found. Check the folder, or give --req and --case.")
        return 2

    tested = set().union(*verifies.values()) if verifies else set()
    report = [
        ("Requirements without a test case", [f"{r}  ({reqs[r]})" for r in sorted(set(reqs) - tested)]),
        ("Cases for a requirement that doesn't exist",
         [f"{c} -> {r}  ({cases[c][0]})" for c in sorted(cases) for r in sorted(verifies[c] - set(reqs))]),
        ("Case ID used more than once", [f"{c}  ({', '.join(f)})" for c, f in sorted(cases.items()) if len(f) > 1]),
        ("Results for an unknown case", [f"{c}  ({', '.join(sorted(f))})" for c, f in sorted(results.items()) if c not in cases]),
        ("Placeholders left in", [f"{n}: {len(h)}, e.g. {h[0]}" for n, h in sorted(holes.items())]),
    ]
    covered = len(set(reqs) & tested)
    print(f"{covered} of {len(reqs)} requirements have a case. {len(cases)} cases, {len(results)} with a result.")
    problems = 0
    for title, lines in report:
        if lines:
            problems += len(lines)
            print(f"\n{title}: {len(lines)}")
            print("\n".join("  " + x for x in lines))
    return 1 if problems else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
