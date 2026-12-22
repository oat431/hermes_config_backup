"""Check notes of the personal AI series: characters, links, tables, frontmatter.

    python check_ai_note.py <folder> [note.md ...]

Without file names it checks every numbered note. Changes nothing.
"""
import re
import sys
from pathlib import Path

ALLOWED = [(0x0E00, 0x0E7F), (0x1F000, 0x1FAFF), (0x2600, 0x27BF), (0x2B00, 0x2BFF), (0x2300, 0x23FF)]
ALLOWED_SINGLE = {0xFE0E, 0xFE0F, 0x200D}
FIELDS = ("title:", "date:", "author:", "tags:", "status:")


def allowed(char):
    code = ord(char)
    return code < 128 or code in ALLOWED_SINGLE or any(low <= code <= high for low, high in ALLOWED)


def cells(line):
    line = re.sub(r"`[^`]*`", "", line).replace("\\|", "")
    return line.strip().strip("|").count("|")


def check(path, stems):
    text = path.read_text(encoding="utf-8")
    front = text.split("---", 2)[1] if text.startswith("---") else ""
    for field in FIELDS:
        if field not in front:
            yield 1, f"frontmatter has no {field}"
    if "ai-series" not in front:
        yield 1, "tag ai-series is missing"
    in_code, width = False, None
    for number, line in enumerate(text.splitlines(), 1):
        for char in sorted({c for c in line if not allowed(c)}):
            yield number, f"character U+{ord(char):04X} {char!r}"
        if line.lstrip().startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        for target in re.findall(r"\[\[([^\]|#\\]+)", re.sub(r"`[^`]*`", "", line)):
            if target.strip() not in stems:
                yield number, f"no such note in this vault: {target}"
        if line.lstrip().startswith("|"):
            if width is not None and cells(line) != width:
                yield number, "table row has another number of cells"
            width = cells(line) if width is None else width
        else:
            width = None


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    folder = Path(sys.argv[1]).expanduser()
    notes = [folder / name for name in sys.argv[2:]] or sorted(folder.glob("[0-9][0-9]_*.md"))
    vault = next((p for p in [folder, *folder.resolve().parents] if (p / ".git").exists()), folder)
    stems = {p.stem for p in vault.rglob("*.md")}
    found = 0
    for note in notes:
        for number, message in check(note, stems):
            print(f"{note.name}:{number}: {message}")
            found += 1
    print(f"{len(notes)} notes, {found} findings")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
