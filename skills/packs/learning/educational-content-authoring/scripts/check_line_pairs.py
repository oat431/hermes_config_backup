"""Check English and Thai quote pairs in a song lesson.

Usage: python check_line_pairs.py NOTE.md [NOTE.md ...]

Consecutive blockquote groups are read as pairs: English first, Thai second.
Reports pairs with a different number of lines and Chinese characters inside
Thai lines. Exit code 1 when something was found. Standard library only.
"""
import re
import sys

THAI = re.compile(r"[\u0e00-\u0e7f]")
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")


def groups(text):
    """Return [(language, first line number, [lines])] for each quote group."""
    out, current, lang, start = [], [], None, 0
    for number, line in enumerate(text.splitlines(), 1):
        body = line[1:].strip() if line.startswith(">") else ""
        kind = None
        if body and not body.startswith("[!"):
            kind = "th" if THAI.search(body) else "en"
        if kind != lang and current:
            out.append((lang, start, current))
            current = []
        if kind:
            if not current:
                start = number
            current.append(body)
        lang = kind
    if current:
        out.append((lang, start, current))
    return out


def check(path):
    with open(path, encoding="utf-8") as handle:
        found = groups(handle.read())
    problems, pairs = [], 0
    for first, second in zip(found, found[1:]):
        if first[0] == "en" and second[0] == "th":
            pairs += 1
            if len(first[2]) != len(second[2]):
                problems.append(
                    f"line {first[1]}: {len(first[2])} English and {len(second[2])} Thai lines"
                )
    for lang, start, lines in found:
        for offset, line in enumerate(lines):
            if lang == "th" and CJK.search(line):
                problems.append(f"near line {start + offset}: Chinese characters in Thai text")
    return pairs, problems


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) > 1 else 2
    bad = False
    for path in sys.argv[1:]:
        pairs, problems = check(path)
        print(f"{path}: {pairs} pairs, {len(problems)} problems")
        for problem in problems:
            print("  " + problem)
        bad = bad or bool(problems)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
