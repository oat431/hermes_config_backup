# `lazy: true` is set, but all servers start at once

**What happens:** Hermes saves the tool list of a server, so it can start the server later. With the list it saves how long it is valid. Most servers say nothing about that, and Hermes stores a 0. When reading, it takes the 0 for "already expired", throws the list away and starts the server. No error appears anywhere.

Reported to Hermes as issue 127942, with repair 135112. **Still present in version 1.0.6** (checked 2026-12-22 in `tools/mcp/schema.py`). `hermes update` replaces the file, so a repair is gone after each update.

## Check and repair

```bash
python scripts/reapply_ttl_fix.py            # looks only
python scripts/reapply_ttl_fix.py --apply    # after a yes
```

It changes two lines in Hermes' own code: a time of 0 or less then means "no limit". A copy stays next to the file. Afterwards restart the app.

If it says **unknown**, the code was rewritten. Read `get_cached_entry` and `write_cache_entry` there: perhaps the fault is gone, and this page can go too.

## Does it work now?

1. Restart the app, open one chat and use no tool server.
2. Count the processes (`measuring-mcp-cost.md`). The lazy servers must not be there.
3. Use one tool. Exactly that server appears.

- A server starts once even with the repair when its entry in the config was changed. Then a new list is saved.
- The message "recycled after idle_timeout_seconds" proves the idle limit works. It says nothing about `lazy`.
- `hermes mcp list` and `hermes mcp test` start servers themselves. Don't count right afterwards.

The desktop app also starts a small helper for each profile. Those aren't MCP servers, and no setting here changes them.
