#!/usr/bin/env python3
"""Check, and on request repair, the Hermes fault that makes `lazy: true` MCP servers start at once.

    python reapply_ttl_fix.py            look only, change nothing
    python reapply_ttl_fix.py --apply    repair; keeps a copy next to the file

Reads files only and never imports Hermes, so it can't start or change anything else.
Exit code: 0 repaired or not needed, 1 fault present, 2 the code looks different: read it yourself.
"""
import argparse
import ast
import json
import os
import re
import shutil
import sys
from pathlib import Path

# The file moved between versions. The first one that exists and holds the function counts.
CANDIDATES = ["tools/mcp/schema.py", "tools/mcp/schema_cache.py", "tools/mcp_schema_cache.py"]
NUMBER = r"isinstance\(ttl_ms, \(int, float\)\)"
READ = re.compile(rf"(expired = \(\s*{NUMBER})(?! and ttl_ms > 0)")
WRITE = re.compile(rf"(\n    if {NUMBER})(:)")


def find(home):
    for name in CANDIDATES:
        path = home / "hermes-agent" / name
        if path.is_file() and "def get_cached_entry" in path.read_text(encoding="utf-8"):
            return path
    return None


def state(text):
    """fixed, faulty or unknown, judged for the reading and the writing side together."""
    fixed = [bool(re.search(rf"expired = \(\s*{NUMBER} and ttl_ms > 0", text)),
             bool(re.search(rf"\n    if {NUMBER} and ttl_ms > 0:", text))]
    if all(fixed):
        return "fixed"
    faulty = [len(READ.findall(text)) == 1, len(WRITE.findall(text)) == 1]
    return "faulty" if all(a or b for a, b in zip(fixed, faulty)) else "unknown"


def cache_report(home):
    path = home / "cache" / "mcp_schema_cache.json"
    if not path.is_file():
        return "no saved tool lists yet"
    entries = {k: v for k, v in json.loads(path.read_text(encoding="utf-8")).items() if isinstance(v, dict)}
    zero = sorted(k for k, v in entries.items() if v.get("ttl_ms") == 0)
    return f"{len(entries)} saved tool lists, {len(zero)} of them count as expired at once: {', '.join(zero) or '-'}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="repair the file")
    ap.add_argument("--home", help="Hermes home; default: HERMES_HOME, else the usual place")
    args = ap.parse_args()

    default = Path(os.environ["LOCALAPPDATA"]) / "hermes" if os.name == "nt" else Path.home() / ".hermes"
    home = Path(args.home or os.environ.get("HERMES_HOME") or default)
    path = find(home)
    if path is None:
        print(f"No schema cache code found under {home / 'hermes-agent'}. Did the file move again?")
        return 2

    raw = path.read_bytes()
    text = raw.decode("utf-8").replace("\r\n", "\n")
    now = state(text)
    print(f"File:  {path}\nState: {now}\nCache: {cache_report(home)}")
    if now == "fixed":
        return 0
    if now == "unknown":
        print("The code looks different from what this script knows. Nothing was changed.")
        return 2
    if not args.apply:
        print("Nothing was changed. Repair with --apply, after a yes.")
        return 1

    new = READ.sub(r"\1 and ttl_ms > 0", text)
    new = WRITE.sub(r"\1 and ttl_ms > 0\2", new)
    ast.parse(new)
    if state(new) != "fixed":
        print("The repair didn't work out. Nothing was changed.")
        return 2
    copy = path.with_name(path.name + ".bak-ttlfix")
    shutil.copy2(path, copy)
    path.write_bytes((new.replace("\n", "\r\n") if b"\r\n" in raw else new).encode("utf-8"))
    print(f"Repaired. Copy of the old file: {copy}\nRestart the Hermes app, then count the processes.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
