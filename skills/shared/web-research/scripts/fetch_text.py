"""Turn an HTML page from standard input into readable text.

    curl -sL --max-time 30 "<url>" | python fetch_text.py
    curl -sL --max-time 30 "<url>" | python fetch_text.py --find "breaking change" --around 3

curl does the download, because Python in Git Bash often can't check certificates.
"""
import argparse
import re
import sys
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "svg", "template", "nav", "footer"}
BLOCK = {"p", "div", "li", "tr", "br", "pre", "section", "article", "table", "ul", "ol",
         "h1", "h2", "h3", "h4", "h5", "h6", "dt", "dd", "blockquote"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skipping, self.pre = [], 0, 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skipping += 1
        if tag in BLOCK:
            self.parts.append("\n")
        if tag == "pre":
            self.pre += 1
        if tag in ("td", "th"):
            self.parts.append(" | ")
        if tag[0] == "h" and tag[1:].isdigit():
            self.parts.append("#" * int(tag[1:]) + " ")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skipping:
            self.skipping -= 1
        if tag == "pre" and self.pre:
            self.pre -= 1
        if tag in BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skipping:
            self.parts.append(data if self.pre else re.sub(r"\s+", " ", data))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--find", help="show only lines with this text")
    parser.add_argument("--around", type=int, default=2, help="lines before and after a hit")
    parser.add_argument("--max", type=int, default=20000, help="largest number of characters")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    page = Text()
    page.feed(sys.stdin.buffer.read().decode("utf-8", errors="replace"))
    lines = [line.strip() if not line.startswith("  ") else line.rstrip() for line in "".join(page.parts).splitlines() if line.strip()]
    if len(" ".join(lines)) < 200:
        print("Almost no text. The page is probably built by JavaScript, or it refused the request.", file=sys.stderr)
    if args.find:
        hits = [i for i, line in enumerate(lines) if args.find.lower() in line.lower()]
        keep = sorted({j for i in hits for j in range(max(0, i - args.around), min(len(lines), i + args.around + 1))})
        lines = [("--\n" if n and i != keep[n - 1] + 1 else "") + lines[i] for n, i in enumerate(keep)]
        print(f"{len(hits)} hits", file=sys.stderr)
    text = "\n".join(lines)
    print(text[:args.max])
    if len(text) > args.max:
        print(f"... {len(text) - args.max} characters left out", file=sys.stderr)


if __name__ == "__main__":
    main()
