---
name: hermes-mcp-lazy-ttl-fix
description: Use when mcp lazy spawns all servers anyway.
version: 1.1.0
author: OraMesLita
license: MIT
metadata:
  hermes:
    tags: [mcp, lazy, config, windows, performance]
    related_skills: [hermes-mcp-cost-tuning]
---

# Re-apply the MCP `lazy: true` fix after a Hermes update

## When to Use

- `mcp_servers.<name>.lazy: true` is configured but servers still spawn at boot.
- A multi-profile install shows dozens of MCP children under one `gateway run`.
- You just ran `hermes update` and MCP process count jumped back up.

Use `references/measuring-mcp-cost.md` for the PowerShell recipes that count MCP
processes and attribute them to a parent; `scripts/reapply_ttl_fix.py` applies the patch.

## Symptom

`mcp_servers.<name>.lazy: true` is set, but every MCP server still spawns at boot. On a
multi-profile install one `gateway run` process can own 80+ MCP children (each `npx`
chain spawns a `cmd.exe` + `node.exe` wrapper, and pipx-shim servers spawn two pythons).
`mcp list` shows `enabled`; no error appears anywhere.

## Root cause (upstream issue #127942, fix PR #135112)

The MCP Python SDK models `ListToolsResult.ttl_ms` as a field **default** of `0`, so a
server that never sent a SEP-2549 hint still reads back as `0`. `schema_cache.py` then
computes `(now - written_at) * 1000 >= 0`, which is **always true** → every cache entry
reads as expired → `_register_lazy_from_cache()` gets `None` → falls through to an eager
connect. `lazy` silently never engages.

Diagnose in seconds — a healthy cache must NOT carry `ttl_ms: 0`:

```python
import json, os
c = json.load(open(os.environ["HERMES_HOME"] + "/cache/mcp_schema_cache.json"))
{ k: v.get("ttl_ms") for k, v in c.items() }   # all 0 => bug present
```

## Fix (two guards, one file)

File: `$HERMES_HOME/hermes-agent/tools/mcp/schema_cache.py`

1. `get_cached_entry()` — treat a non-positive `ttl_ms` as "no TTL":

```python
    expired = (isinstance(ttl_ms, (int, float)) and ttl_ms > 0
               and isinstance(written_at, (int, float))
               and (time.time() - written_at) * 1000.0 >= float(ttl_ms))
```

2. `write_cache_entry()` — never persist a non-positive TTL:

```python
    if isinstance(ttl_ms, (int, float)) and ttl_ms > 0:
```

Run `scripts/reapply_ttl_fix.py` to apply both idempotently (it patches and re-verifies).

⚠️ The upstream PR targets `tools/mcp_schema_cache.py`; older installs use
`tools/mcp/schema_cache.py`. Patch the path that exists.

## Verify it actually engages

Reading the cache is not proof. Call the real registration path and check what stays eager:

```python
import yaml
from tools.mcp import discovery
servers = (yaml.safe_load(open(HOME + "/config.yaml")) or {}).get("mcp_servers") or {}
eager, lazy_tools, lazy_servers = discovery._register_lazy_from_cache(dict(servers))
print(lazy_servers, lazy_tools, sorted(eager))   # want: 4 41 ['github']
```

A server still eager is normally a **fingerprint miss**, not a failure: `lazy` requires one
prior live connect to fill the cache, and any config edit to that server entry changes
`config_fingerprint()`. It connects once, rewrites the cache, and is lazy from then on.

**Do not infer which knob fired from a log line.** `stdio session recycled after
idle_timeout_seconds` proves `idle_timeout_seconds` worked — it says nothing about `lazy`, and
that message appears even when lazy is completely broken. Only the `_register_lazy_from_cache`
counts above prove lazy. Attributing an idle-recycle win to `lazy` reports a fix that is not
there.

**Confirm a drop is caused by this bug, not by your own probing.** Every verification step that
calls a tool or runs `hermes mcp list` re-spawns servers eagerly, so a process count taken right
after testing measures your own activity. Sample the count in a fresh session before touching
anything, and again after an idle window, before crediting a config change.

## After `hermes update`

`hermes update` overwrites `hermes-agent/`, so this patch is lost and every server goes
back to eager. Re-run `scripts/reapply_ttl_fix.py`, then restart the app. When upstream
merges #135112, drop this skill — verify first that `get_cached_entry` returns an entry for a
legacy `ttl_ms: 0` cache.

## Related knobs (config, not code)

`mcp_servers.<name>.idle_timeout_seconds` recycles an idle stdio server and works
independently of this bug — pair it with `lazy` (`900` = 15 min). `single_instance: true`
keeps one live child system-wide for single-writer servers (e.g. postgres).

Disabling a server per profile (`enabled: false`) is narrower than deleting the block: comment
the block out instead of removing it, so the shape and secrets stay recoverable, and disable
the already-disabled ones rather than adding `lazy` keys to them.

## Editing many configs at once

`hermes -p <profile> config set` is the safe writer for one key; for fleet-wide edits, script
it against the YAML but **re-parse every file afterwards** with `yaml.safe_load` and print the
effective per-server keys. A silently mis-indented block still parses as a mapping and only
fails at MCP connect time, in a different session. Keep a `.bak-<reason>` beside each file so a
single `cp` reverts it.

Note that `enabled: false` entries legitimately carry no `lazy`/`idle_timeout_seconds` — do not
flag them as malformed in that check.
