---
name: hermes-mcp-lazy-ttl-fix
description: Use when mcp lazy spawns all servers anyway.
---

# Re-apply the MCP `lazy: true` fix after a Hermes update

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

## After `hermes update`

`hermes update` overwrites `hermes-agent/`, so this patch is lost and every server goes
back to eager. Re-run `scripts/reapply_ttl_fix.py`, then restart the app. When upstream
merges #135112, drop this skill — verify first that `get_cached_entry` returns an entry for a
legacy `ttl_ms: 0` cache.

## Related knobs (config, not code)

`mcp_servers.<name>.idle_timeout_seconds` recycles an idle stdio server and works
independently of this bug — pair it with `lazy` (`900` = 15 min). `single_instance: true`
keeps one live child system-wide for single-writer servers (e.g. postgres).
