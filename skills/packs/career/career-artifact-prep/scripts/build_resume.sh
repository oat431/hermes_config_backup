#!/usr/bin/env bash
# resume.yml -> resume.tex -> patched -> First-Last-Resume.pdf
#   bash build_resume.sh <folder with resume.yml> <First-Last> [city]
# Needs: node (npx), python, xelatex. Works in <folder>/build and leaves the source alone.
set -euo pipefail

src="${1:?folder with resume.yml}"; name="${2:?First-Last}"; city="${3:-}"
here="$(cd "$(dirname "$0")" && pwd)"
[ -f "$src/resume.yml" ] || { echo "no resume.yml in $src" >&2; exit 1; }
for tool in npx xelatex; do command -v "$tool" >/dev/null || { echo "missing: $tool" >&2; exit 1; }; done
py=python; "$py" -c "" 2>/dev/null || py=python3

mkdir -p "$src/build"; cd "$src/build"
cp ../resume.yml .; rm -f resume.tex resume.pdf resume.log
npx yamlresume build resume.yml --no-pdf --no-validate > yamlresume.log 2>&1 || true
[ -f resume.tex ] || { echo "yamlresume made no resume.tex:" >&2; tail -15 yamlresume.log >&2; exit 1; }

"$py" "$here/patch_tex.py" resume.tex --city "$city"

for pass in 1 2; do xelatex -interaction=nonstopmode resume.tex > /dev/null 2>&1 || true; done
[ -f resume.pdf ] || { echo "no PDF. End of the log:" >&2; tail -20 resume.log >&2; exit 1; }

cp resume.pdf "$name-Resume.pdf"
grep -a "Output written" resume.log | sed 's/.*(\([0-9]* page[s]*\).*/pages: \1/'
if grep -aq "^! " resume.log; then echo "LaTeX reported errors, look at the PDF:"; grep -a -m5 "^! " resume.log; fi
echo "built: $PWD/$name-Resume.pdf"
