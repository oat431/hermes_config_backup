"""Mechanical checks for notes in an Obsidian vault.

Usage:
  python check_vault_notes.py --vault VAULT --scan FOLDER_OR_FILE [--scan ...]
                              [--skip Audit] [--no-links]

Checks each note: frontmatter, closed code fences, wikilinks that resolve in the
vault, old `graph` diagrams, doubled backslashes in front of a formula command,
Latin or Chinese letters glued to Thai text, the broken form of the Thai word
for "-ness", and traces of self-correction. It cannot judge facts, grades or
whether a diagram renders. Exit code 1 when something was found.
Standard library only.
Chinese characters are fine in a note about loanwords: look at each finding.
"""
import argparse
import os
import re
import sys

FENCE = re.compile(r"^\s*(```+|~~~+)")
LINK = re.compile(r"\[\[([^\[\]]+?)\]\]")
RULES = [
    ("Chinese characters", re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")),
    ("foreign letter inside a Thai word",
     re.compile(r"[\u0e01-\u0e4e][A-Za-z]+[\u0e01-\u0e4e]")),
    ("broken Thai word (sara am instead of sara aa)", re.compile("\u0e04\u0e27\u0e33")),
    ("Devanagari letters", re.compile(r"[\u0900-\u097f]")),
    ("trace of a correction",
     re.compile(r"\.\.\.\s*no:|\(corrected\b|\(replace\b|\bPLACEHOLDER\b", re.I)),
    ("doubled backslash in a formula",
     re.compile(r"\\\\(frac|times|div|text|sqrt|boxed|begin|end|ce|pm|Rightarrow)\b")),
]


def index(vault):
    names, paths = set(), set()
    for root, dirs, files in os.walk(vault):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in files:
            rel = os.path.relpath(os.path.join(root, name), vault).replace(os.sep, "/")
            for form in (rel, rel[:-3] if rel.lower().endswith(".md") else rel):
                paths.add(form.lower())
                names.add(form.rsplit("/", 1)[-1].lower())
    return names, paths


def resolves(target, note, vault, names, paths):
    target = target.replace("\\|", "|").split("|", 1)[0].split("#", 1)[0].strip().rstrip("\\")
    if not target:
        return True
    low = target.lower()
    if "/" not in low:
        return low in names
    here = os.path.relpath(os.path.dirname(note), vault).replace(os.sep, "/")
    joined = os.path.normpath(os.path.join(here, low)).replace(os.sep, "/").lower()
    if low.lstrip("/") in paths or joined in paths:
        return True
    return not low.startswith(".") and any(p.endswith("/" + low) for p in paths)


def check(note, vault, names, paths, links):
    with open(note, encoding="utf-8-sig") as handle:
        text = handle.read()
    found = []
    if not text.startswith("---\n") or "\n---" not in text[4:]:
        found.append((1, "no frontmatter"))
    fence, mermaid, first = None, False, False
    for number, line in enumerate(text.splitlines(), 1):
        mark = FENCE.match(line)
        if mark:
            token = mark.group(1)
            if fence is None:
                fence = (token, number)
                mermaid = first = line.strip().lower().endswith("mermaid")
            elif token[0] == fence[0][0] and len(token) >= len(fence[0]):
                fence, mermaid = None, False
            continue
        if mermaid and first and line.strip() and not line.strip().startswith("%%"):
            first = False
            if re.match(r"\s*graph\s", line):
                found.append((number, "old `graph` diagram, use flowchart"))
        for label, rule in RULES:
            if rule.search(line):
                found.append((number, label))
        if links and fence is None:
            for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                if not resolves(target, note, vault, names, paths):
                    found.append((number, f"link does not resolve: {target}"))
    if fence:
        found.append((fence[1], "code fence is not closed"))
    return found


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", required=True)
    parser.add_argument("--scan", action="append", required=True,
                        help="folder or file, inside the vault or absolute")
    parser.add_argument("--skip", action="append", default=[], help="folder name to leave out")
    parser.add_argument("--no-links", action="store_true")
    args = parser.parse_args()

    vault = os.path.abspath(os.path.expanduser(args.vault))
    notes = []
    for item in args.scan:
        path = os.path.join(vault, os.path.expanduser(item))
        if os.path.isfile(path):
            notes.append(path)
        elif os.path.isdir(path):
            for root, dirs, files in os.walk(path):
                dirs[:] = [d for d in dirs if not d.startswith(".") and d not in args.skip]
                notes += [os.path.join(root, f) for f in files if f.lower().endswith(".md")]
        else:
            print(f"not found: {path}")
            return 2
    names, paths = index(vault)
    total = bad = 0
    for note in sorted(set(notes)):
        found = check(note, vault, names, paths, not args.no_links)
        if found:
            bad += 1
            total += len(found)
            print(os.path.relpath(note, vault).replace(os.sep, "/"))
            for number, message in found:
                print(f"  {number}: {message}")
    print(f"{len(set(notes))} notes, {bad} with findings, {total} findings")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
