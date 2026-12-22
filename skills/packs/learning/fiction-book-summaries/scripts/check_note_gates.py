#!/usr/bin/env python3
"""Mechanical gate checks for fiction-book-summaries notes.

Usage:
  python check_note_gates.py --dir STAGING_OR_VAULT --allow "00-A,01-B,02-C"

Checks every .md file in --dir (non-recursive) for: frontmatter with tags and
no title: field, a source line, a spoiler callout, an H1 (numbered for notes),
required sections for its note type (detected from frontmatter tags: overview /
ensemble / character / book), wikilinks within the allow-list, no em-dashes,
no verbatim quote blocks, balanced code fences. Exit code 1 if any file fails.
"""
from __future__ import annotations

import argparse
import os
import re
import sys

BOOK_SECTIONS = ["## Key Idea", "## The Story", "## Turning Points",
                 "## Character Turns", "## Themes at Work", "## Connections", "## Takeaway"]
CHARACTER_SECTIONS = ["## Who They Are", "## Arc Across the Series",
                      "## Relationships", "## Why They Matter", "## Connections", "## Takeaway"]
ENSEMBLE_SECTIONS = ["## The Ensemble", "## Connections", "## Takeaway"]
OVERVIEW_SECTIONS = ["## Core Ideas", "## Reading Paths"]

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", re.DOTALL)


def check_file(path: str, allow: set) -> list:
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    issues = []
    m = FRONTMATTER_RE.match(text)
    if not m:
        return ["no frontmatter"]
    tags_block = m.group(1)
    if "tags:" not in tags_block:
        issues.append("frontmatter has no tags:")
    if re.search(r"^title:", text, re.M):
        issues.append("has title: field")
    if "> *Source:" not in text:
        issues.append("no source line")
    if "Full spoilers" not in text:
        issues.append("no spoiler callout")
    if not re.search(r"^# ", text, re.M):
        issues.append("no H1")
    tags = tags_block.casefold()
    if "overview" in tags:
        sections = OVERVIEW_SECTIONS
    elif "ensemble" in tags:
        sections = ENSEMBLE_SECTIONS
    elif "character" in tags:
        sections = CHARACTER_SECTIONS
    else:
        sections = BOOK_SECTIONS
        if not re.search(r"^# \d\d: ", text, re.M):
            issues.append('H1 not "# NN: "')
    for section in sections:
        if section not in text:
            issues.append("missing " + section)
    bad = set(WIKILINK_RE.findall(text)) - allow
    if bad:
        issues.append("links outside allow-list: " + str(sorted(bad)))
    if "\u2014" in text:
        issues.append("em-dash x" + str(text.count("\u2014")))
    if re.search(r'^> ["\u201c]', text, re.M):
        issues.append("verbatim quote block present")
    if text.count("```") % 2:
        issues.append("unbalanced code fences")
    return issues


def main() -> int:
    ap = argparse.ArgumentParser(description="Mechanical gate checks for fiction vault notes.")
    ap.add_argument("--dir", required=True, help="directory of staged or promoted .md notes")
    ap.add_argument("--allow", required=True,
                    help="comma-separated canonical link stems, e.g. '00-Overview,01-Book-One'")
    args = ap.parse_args()
    allow = {s.strip() for s in args.allow.split(",") if s.strip()}
    failures = 0
    for name in sorted(os.listdir(args.dir)):
        if not name.endswith(".md"):
            continue
        issues = check_file(os.path.join(args.dir, name), allow)
        if issues:
            failures += 1
        print(name + ": " + ("PASS" if not issues else "FAIL " + "; ".join(issues)))
    print("RESULT: " + ("PASS" if failures == 0 else str(failures) + " file(s) failed"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
