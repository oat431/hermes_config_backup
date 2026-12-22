"""Repair the resume.tex that yamlresume makes with the "jake" template.

    python patch_tex.py resume.tex [--city "Bangkok, Thailand"] [--font "Times New Roman"]

Font, margins, section names and order. Prints what was changed. If a place to
patch isn't found, the template has changed: it says so and exits with 1, and
writes nothing. No section is ever dropped.
"""
import argparse
import re
import sys
from pathlib import Path

ORDER = ["Summary", "Work", "Education", "Skills", "Languages"]

p = argparse.ArgumentParser()
p.add_argument("tex", type=Path)
p.add_argument("--city", default="")
p.add_argument("--font", default="Times New Roman")
p.add_argument("--allow-missing", action="store_true", help="write the file even if a patch did not fit")
a = p.parse_args()

text = a.tex.read_text(encoding="utf-8")
done, missing = [], []


def swap(label, pattern, new, required=True):
    global text
    text, n = re.subn(pattern, lambda _: new, text)
    if n:
        done.append(label)
    elif required:
        missing.append(label)


swap("font fallback off", r"\\IfFontExistsTF\{Linux Libertine( O)?\}", r"\IfFontExistsTF{DISABLED}")
if rf"\setmainfont{{{a.font}}}" not in text:
    swap("font", r"\\usepackage\{fontspec\}", "\\usepackage{fontspec}\n\\setmainfont{" + a.font + "}")
swap("margins", r"\[top=[\d.]+cm, bottom=[\d.]+cm, left=[\d.]+cm, right=[\d.]+cm\]\{geometry\}",
     "[top=1.27cm, bottom=1.27cm, left=1.5cm, right=1.5cm]{geometry}")
swap("line spacing", r"\\setstretch\{1\.\d+\}", r"\setstretch{1.0}")
swap("chinese fonts off", r"(?m)^(?=\s*\\(usepackage\[UTF8.*ctex|setCJK(main|sans)font))", "% ", required=False)
swap("Basics is Summary", r"\\section\{Basics\}", r"\section{Summary}", required=False)
swap("Score is GPA", r"\bScore: ", "GPA: ", required=False)
swap("label Keywords removed", r"\\textbf\{Keywords\}: ", "", required=False)
if a.city and a.city in text.split(r"\section{")[0]:
    done.append("city was already there")
elif a.city:
    swap("city", r"\{\\small \\faGithub\}", a.city + r" $|$ {\small \faGithub}")

# sections in the order of ORDER, unknown ones behind them
head, *parts = re.split(r"(?m)^(?=\\section\{)", text)
if parts:
    parts[-1], end, tail = parts[-1].partition(r"\end{document}")
    if not end:
        missing.append("end of document")
    title = lambda s: re.match(r"\\section\{([^}]*)\}", s).group(1)
    rank = lambda s: ORDER.index(title(s)) if title(s) in ORDER else len(ORDER)
    parts.sort(key=rank)
    text = head + "".join(s.rstrip() + "\n\n" for s in parts) + end + tail
    done.append("order: " + ", ".join(map(title, parts)))
else:
    missing.append("sections")

print("patched:", "; ".join(done))
if missing:
    print("NOT FOUND, the template has changed:", "; ".join(missing), file=sys.stderr)
    if not a.allow_missing:
        sys.exit(1)
a.tex.write_text(text, encoding="utf-8", newline="\n")
