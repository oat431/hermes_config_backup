#!/usr/bin/env python3
"""Check v2 souls, their skill routing, hats, skills and bundles. Python standard library only; changes nothing.

Usage: python souls/scripts/check_fleet.py [repo-root]
Exit code 1 if there is any ERROR. Suspected secrets are reported by place, never by value.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
MAX_SOUL_LINES = 120
SOUL_SECTIONS = ["Identity", "Style", "Avoid", "Defaults", "Core Principles", "Hats",
                 "Skill Routing", "Boundaries", "Handoffs"]
SOULS = {"operator", "worker", "auditor", "designer", "manager",
         "selfhood", "sanctuarium", "praeceptor", "artificium", "main"}
# Real addresses belong in facts. Loopback, public DNS, and documentation examples are fine.
OCTET = r"(?:25[0-5]|2[0-4]\d|1?\d?\d)"
# Not matched: network ranges (…/16) and 100.100.100.100, which is Tailscale's own DNS for everyone.
PRIVATE_IP = re.compile(rf"(?<![\d.])(?!100\.100\.100\.100)(?:192\.168|10\.{OCTET}|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))"
                        rf"\.{OCTET}\.{OCTET}(?![\d./])")
URL_PASSWORD = re.compile(r"\w+://[^\s:/@\"'`]*:([^\s@/\"'`]+)@")
ASSIGNED = re.compile(r"(?i)\b(?![\w-]*(?:ttl|expir|limit|length|-uri\b))[\w-]*(?:password|passwd|secret|token|api_?key)[\w-]*\"?\s*[:=]\s*[\"']?([^\s\"'`,}]+)")
KEY_SHAPES = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_\w{30,}|\bsk-[\w-]{20,}|\bAKIA[A-Z0-9]{16}\b")
PLACEHOLDER = re.compile(r"(?i)[<>${}*()\[\]|\\]|^(your|change|example|xxx|test|user|pass|password|secret|token|"
                         r"none|null|true|false|redacted|\.\.\.|…|admin|postgres|valkey|off|on|yes|no)")

errors, warnings = [], []


def rel(p):
    return p.relative_to(ROOT).as_posix()


def frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    return m.group(1) if m else None


def field(fm, name):
    m = re.search(rf"^\s*{name}:\s*(.*)$", fm, re.M)
    return m.group(1).strip().strip("\"'") if m else None


def listing(value):
    return [v.strip().strip("\"'") for v in (value or "").strip("[]").split(",") if v.strip()]


def scan_secrets(path, text):
    for n, line in enumerate(text.splitlines(), 1):
        hits = [m.group(1) for m in URL_PASSWORD.finditer(line)] + [m.group(1) for m in ASSIGNED.finditer(line)]
        if KEY_SHAPES.search(line):
            errors.append(f"{rel(path)}:{n}: looks like a real key")
        elif any(not PLACEHOLDER.search(h) and len(h) >= 6 and re.search(r"\d", h) for h in hits):
            errors.append(f"{rel(path)}:{n}: looks like a real password or token")


# --- skills
skills = {}
for path in sorted((ROOT / "skills").rglob("SKILL.md")):
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if not fm:
        errors.append(f"{rel(path)}: no frontmatter")
        continue
    name, desc = field(fm, "name"), field(fm, "description") or ""
    if name != path.parent.name:
        errors.append(f"{rel(path)}: name '{name}' differs from its folder")
    if name in skills:
        errors.append(f"{rel(path)}: name '{name}' is used twice")
    if not desc.startswith("Use when"):
        errors.append(f"{rel(path)}: description must start with 'Use when'")
    if len(desc) > 1024:
        errors.append(f"{rel(path)}: description is over 1024 characters")
    if len(text.splitlines()) > 200:
        warnings.append(f"{rel(path)}: {len(text.splitlines())} lines; move detail to references/")
    skills[name] = {"path": path, "text": text, "related": listing(field(fm, "related_skills")), "desc": desc}

for name, s in skills.items():
    for other in s["related"]:
        if other not in skills:
            errors.append(f"{rel(s['path'])}: related skill '{other}' doesn't exist")
    folder = s["path"].parent
    docs = [s["path"], *folder.rglob("references/*.md")]
    mentioned = "\n".join(d.read_text(encoding="utf-8") for d in docs)
    for d in docs:
        for target in re.findall(r"`((?:references|scripts|templates)/[\w./-]+\.\w+)`", d.read_text(encoding="utf-8")):
            owners = [folder] + [x["path"].parent for x in skills.values()]
            if not any((o / target).exists() for o in owners):
                errors.append(f"{rel(d)}: points at missing {target}")
    for extra in folder.rglob("*"):
        if extra.is_file() and extra.name != "SKILL.md" and extra.name not in mentioned:
            warnings.append(f"{rel(extra)}: no file in the skill mentions it")

seen = {}
for name, s in skills.items():
    key = s["desc"][:60].lower()
    if key in seen:
        errors.append(f"{name} and {seen[key]}: same first 60 characters in the description")
    seen[key] = name

# --- souls
used = set()
for path in sorted((ROOT / "souls").glob("*/*-soul.md")):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > MAX_SOUL_LINES:
        errors.append(f"{rel(path)}: {len(lines)} lines, limit {MAX_SOUL_LINES}")
    heads = re.findall(r"^## (.+)$", text, re.M)
    if heads != SOUL_SECTIONS:
        errors.append(f"{rel(path)}: sections differ from the template: {heads}")
    if re.search(r"https?://|[A-Za-z]:[\\/]\w|~/|```|<!--", text):
        errors.append(f"{rel(path)}: contains a path, URL, code block or leftover comment")
    # A soul is called by its role. Only the main soul has a name of its own.
    title, name = re.search(r"^# SOUL\.md: (\w+)", text), re.search(r"^- \*\*Name:\*\* (.+)$", text, re.M)
    if path.name != "main-soul.md" and (not title or not name or title.group(1) != name.group(1).strip()):
        errors.append(f"{rel(path)}: the name differs from the title")
    names = set(re.findall(r"`([a-z][a-z0-9-]+)`", text)) - SOULS
    used |= names
    for n in sorted(names - set(skills)):
        errors.append(f"{rel(path)}: names skill '{n}', which doesn't exist")
    hats = set(re.findall(r"`(hat-[a-z-]+)`", text))
    # A new soul may start without hats, but it has to say so.
    if not hats and "**No hat skill yet.**" not in text:
        errors.append(f"{rel(path)}: no hats")

    # The routing table lives in the knowledge base, because skills change more often than souls.
    if re.search(r"^\| Trigger \|", text, re.M):
        errors.append(f"{rel(path)}: holds a routing table; it belongs in the knowledge base")
    if "`session-protocol`" not in text:
        errors.append(f"{rel(path)}: doesn't name session-protocol, so nothing leads to the routing table")
    routing = ROOT / "agent-knowledge-base" / path.name.removesuffix("-soul.md") / "01_skill-routing.md"
    if not routing.exists():
        errors.append(f"{rel(path)}: no routing table at {rel(routing)}")
        continue
    table = routing.read_text(encoding="utf-8")
    scan_secrets(routing, table)
    names = set(re.findall(r"`([a-z][a-z0-9-]+)`", table)) - SOULS
    used |= names
    # Skills that still wait in workflow/ may be named, so a soul can be drafted before its skills move.
    waiting = {n for n in names - set(skills) if any((ROOT / "workflow").glob(f"*/{n}/SKILL.md"))}
    if waiting:
        warnings.append(f"{rel(routing)}: {len(waiting)} skills are still v1, in workflow/: {', '.join(sorted(waiting))}")
    for n in sorted(names - set(skills) - waiting):
        errors.append(f"{rel(routing)}: names skill '{n}', which doesn't exist")
    worn = re.search(r"^## Hats\n(.*?)^## ", text, re.S | re.M)
    known = set(re.findall(r"^\| ([^|]+?) \|", worn.group(1), re.M)) - {"Hat", "Mode"} if worn else set()
    rows = [r for r in re.findall(r"^\| (.+?) \| ([^|]+?) \| (.+?) \|$", table, re.M) if r[0] != "Trigger"]
    if not rows:
        errors.append(f"{rel(routing)}: no rows")
    for trigger, hat, _ in rows:
        if hat not in known | {"Any", "Either", "The current one"}:
            errors.append(f"{rel(routing)}: '{trigger[:40]}' names hat '{hat}', which the soul doesn't have")
    if "**No hat skill yet.**" not in text:
        for hat in sorted(known - {r[1] for r in rows}):
            warnings.append(f"{rel(routing)}: no row leads to the hat '{hat}'")

# --- bundles
for path in sorted((ROOT / "skills" / "bundles").rglob("*.yaml")):
    text = path.read_text(encoding="utf-8")
    if field(text, "name") != path.stem:
        errors.append(f"{rel(path)}: name differs from the file name")
    for n in re.findall(r"^  - (\S+)$", text, re.M):
        if n not in skills:
            errors.append(f"{rel(path)}: loads '{n}', which doesn't exist")

for n in sorted(set(skills) - used):
    warnings.append(f"skill '{n}' isn't named by any soul or routing table")

def workbook_text(path):
    """Text of a template workbook. A blank template holds no figures: a typed-in number of 100 or more is an error."""
    with zipfile.ZipFile(path) as z:
        parts = {n: z.read(n).decode("utf-8") for n in z.namelist() if n.endswith(".xml")}
    for name, xml in parts.items():
        if not name.startswith("xl/worksheets/"):
            continue
        for ref, attrs, body in re.findall(r'<c r="([A-Z]+\d+)"([^>/]*)>(.*?)</c>', xml, re.S):
            value = re.search(r"<v>([^<]+)</v>", body)
            if 't="e"' in attrs:
                errors.append(f"{rel(path)}: {name} {ref} is a formula error")
            elif value and "<f>" not in body and 't="s"' not in attrs and abs(float(value.group(1))) >= 100:
                errors.append(f"{rel(path)}: {name} {ref} holds a typed-in figure; a template must be blank")
    return "\n".join(parts.values())


# --- all v2 files
for base in ("souls", "skills"):
    for path in sorted((ROOT / base).rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix in {".png", ".jpg"} or path == Path(__file__).resolve():
            continue
        try:
            text = workbook_text(path) if path.suffix == ".xlsx" else path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{rel(path)}: not UTF-8")
            continue
        except zipfile.BadZipFile:
            errors.append(f"{rel(path)}: not a readable workbook")
            continue
        scan_secrets(path, text)
        for n, line in enumerate(text.splitlines(), 1):
            if PRIVATE_IP.search(line):
                warnings.append(f"{rel(path)}:{n}: private address; use a placeholder, or move it to facts")

for w in warnings:
    print("WARN ", w)
for e in errors:
    print("ERROR", e)
print(f"\n{len(skills)} skills checked, {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
