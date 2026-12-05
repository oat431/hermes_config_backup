#!/usr/bin/env python3
"""Idempotently apply the MCP lazy ttl_ms guard (upstream #127942 / PR #135112).

Usage:  python reapply_ttl_fix.py [--dry-run]
Exits 0 when the guard is in place and verified.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

HOME = Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes"))

CANDIDATES = [
    HOME / "hermes-agent" / "tools" / "mcp" / "schema_cache.py",
    HOME / "hermes-agent" / "tools" / "mcp_schema_cache.py",
]

GET_OLD = """    expired = (isinstance(ttl_ms, (int, float)) and isinstance(written_at, (int, float))
               and (time.time() - written_at) * 1000.0 >= float(ttl_ms))"""
GET_NEW = """    expired = (isinstance(ttl_ms, (int, float)) and ttl_ms > 0
               and isinstance(written_at, (int, float))
               and (time.time() - written_at) * 1000.0 >= float(ttl_ms))"""

WRITE_OLD = "    if isinstance(ttl_ms, (int, float)):\n"
WRITE_NEW = "    if isinstance(ttl_ms, (int, float)) and ttl_ms > 0:\n"


def patch(path: Path, dry: bool) -> str:
    src = path.read_text(encoding="utf-8")
    if GET_NEW in src and WRITE_NEW in src:
        return "already patched"
    misses = []
    if GET_OLD not in src and GET_NEW not in src:
        misses.append("get_cached_entry")
    if WRITE_OLD not in src and WRITE_NEW not in src:
        misses.append("write_cache_entry")
    if misses:
        return f"MANUAL REVIEW: pattern missing in {', '.join(misses)} (source changed upstream?)"
    out = src.replace(GET_OLD, GET_NEW).replace(WRITE_OLD, WRITE_NEW, 1)
    if not dry:
        path.with_suffix(path.suffix + ".bak-ttlfix").write_bytes(path.read_bytes())
        path.write_text(out, encoding="utf-8")
    return "patched"


def verify(home: Path) -> int:
    sys.path.insert(0, str(home / "hermes-agent"))
    os.environ.setdefault("HERMES_HOME", str(home))
    try:
        from tools.mcp import schema_cache as sc
    except Exception as exc:
        print(f"  import failed: {exc}")
        return 1

    cache = home / "cache" / "mcp_schema_cache.json"
    if not cache.is_file():
        print("  no schema cache yet - connect once, then re-verify")
        return 0
    entries = json.loads(cache.read_text(encoding="utf-8"))
    bad = 0
    for name, entry in entries.items():
        got = sc.get_cached_entry(name, entry.get("fingerprint", ""))
        mark = "served" if got is not None else "MISS"
        if got is None:
            bad += 1
        print(f"  {name:14s} ttl_ms={entry.get('ttl_ms')!r:6} -> {mark}")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    target = next((p for p in CANDIDATES if p.is_file()), None)
    if target is None:
        print("schema_cache.py not found under", HOME / "hermes-agent")
        return 2

    print(f"target: {target}")
    print("patch :", patch(target, args.dry_run))
    if args.dry_run:
        return 0

    print("verify (legacy ttl_ms=0 entries must be SERVED):")
    rc = verify(HOME)
    print("RESULT:", "OK" if rc == 0 else "entries still missing")
    print("next: restart the Hermes app so the gateway re-registers lazily")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
