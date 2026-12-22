#!/usr/bin/env python3
"""Check the agent knowledge base. Python standard library only; changes nothing.

Usage: python agent-knowledge-base/scripts/check_kb.py
Checks frontmatter, owner and audience, unique names, wikilinks, vault pointers,
reachability from a map or the index, and card length. Exit code 1 on any ERROR.
"""
import re
import sys
from pathlib import Path

KB = Path(__file__).resolve().parents[1]
AGENTS = {"operator", "worker", "auditor", "designer", "manager",
          "selfhood", "sanctuarium", "praeceptor", "artificium", "main"}
CARD_LINES = 60
PER_AGENT = {"00_map", "01_skill-routing"}  # same name in every agent folder; session-protocol opens them
errors, warnings = [], []


def rel(p):
    return p.relative_to(KB).as_posix()


def vaults_root():
    paths = KB / "_common" / "facts" / "paths.md"
    if paths.exists():
        m = re.search(r"^\| `VAULTS_ROOT` \|[^|]*\|\s*([^|]+?)\s*\|", paths.read_text(encoding="utf-8"), re.M)
        if m and m.group(1).strip("`") != "none":
            return Path(m.group(1).strip("`")).expanduser()
    return KB.parent.parent


VAULTS = vaults_root()
notes = [p for p in sorted(KB.rglob("*.md")) if p.name != "README.md"]
text = {p: p.read_text(encoding="utf-8") for p in notes}

by_name = {}
for p in notes:
    by_name.setdefault(p.stem, []).append(p)
for name, where in by_name.items():
    if len(where) > 1 and name not in PER_AGENT:
        errors.append(f"name '{name}' is used by {', '.join(map(rel, where))}")

linked, missing_vaults = set(), set()
for p in notes:
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text[p], re.S)
    if not m:
        errors.append(f"{rel(p)}: no frontmatter")
        continue
    fm = m.group(1)
    for key in ("title", "tags", "created"):
        if not re.search(rf"^{key}:", fm, re.M):
            errors.append(f"{rel(p)}: no '{key}'")
    top = p.relative_to(KB).parts[0]
    if top == "_common" or top in AGENTS:
        owner = re.search(r"^owner:\s*(\S+)", fm, re.M)
        if not owner or owner.group(1) != top:
            errors.append(f"{rel(p)}: owner must be '{top}', the folder it is in")
        audience = re.search(r"^audience:\s*\[(.+)\]", fm, re.M)
        names = {a.strip() for a in audience.group(1).split(",")} if audience else set()
        if not names or names - AGENTS - {"all"}:
            errors.append(f"{rel(p)}: audience is missing or names an unknown agent")
    if re.search(r"^sources:", fm, re.M) and not re.search(r"^source_checked:", fm, re.M):
        errors.append(f"{rel(p)}: has sources but no 'source_checked'")
    if "topics" in p.parts and len(text[p].splitlines()) > CARD_LINES:
        warnings.append(f"{rel(p)}: over {CARD_LINES} lines; a card fits on one screen")

    body = text[p]
    for link in re.findall(r"(?<!`)\[\[([^\]|#]+)", body):
        if " " in link:
            errors.append(f"{rel(p)}: wikilink with a space: {link}")
        elif link not in by_name:
            errors.append(f"{rel(p)}: broken link: {link}")
        else:
            linked.update(q for q in by_name[link] if q != p)
    # In backticks, or as a line under `sources:`, a path may contain spaces.
    whole = r"`VAULTS_ROOT/([^`\n]+)`|^\s+- VAULTS_ROOT/(.+?)\s*$"
    pointers = {a or b for a, b in re.findall(whole, body, re.M)}
    pointers |= set(re.findall(r"VAULTS_ROOT/([^\s`)\"'|]+)", re.sub(whole, "", body, flags=re.M)))
    for pointer in pointers:
        if "<" in pointer:
            continue
        vault = pointer.split("/")[0]
        if not (VAULTS / vault).is_dir():
            missing_vaults.add(vault)
        elif not (VAULTS / pointer).exists():
            errors.append(f"{rel(p)}: pointer to a missing note: VAULTS_ROOT/{pointer}")

for p in notes:
    if p not in linked and p.stem not in PER_AGENT | {"00_index", "01_glossary"} and not p.name.startswith("_template-"):
        errors.append(f"{rel(p)}: nothing links to it, so no agent will find it")

if missing_vaults:
    warnings.append(f"not on this machine, pointers skipped: {', '.join(sorted(missing_vaults))}")
for w in warnings:
    print("WARN ", w)
for e in errors:
    print("ERROR", e)
print(f"\n{len(notes)} notes checked against {VAULTS}: {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
