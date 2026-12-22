# MediaWiki API: what behaves differently

Checked on 2026-12-22 unless a row says otherwise.

| Thing | bg3.wiki | Fandom |
|---|---|---|
| API path | `/w/api.php` | `/api.php` |
| Plain text (`prop=extracts`) | Works | Missing. Use `prop=revisions` and read wikitext |
| Web pages for programs | Open | Blocked by a bot check. The API is open |
| Structured data (`cargoquery`) | Needs an account (seen 2026-08) | None |

- **Full extracts come one per request.** With several titles only the first has text, the others are empty. Search in bulk, read one by one.
- Only the beginning: add `exintro=1`.
- Where is the API of an unknown wiki? `<api>?action=query&format=json&meta=siteinfo&siprop=general|extensions`: `scriptpath` names the path, `extensions` shows whether TextExtracts exists.
- Wikitext sits in `query.pages[*].revisions[0].slots.main["*"]`. Tables, templates and references are still in it.
- An empty page with `"missing"` means the title is wrong. Search again.
- `baldursgate3.fandom.com` leads to the wiki of the old games. Reachable is not the same as covering the game.
- Titles with letters outside English: encode them in Python (`urllib.parse.quote`), not by hand in the shell.
- A handful of requests with a pause is polite. Not a copy of the wiki.

An MCP server for this exists (`@professional-wiki/mediawiki-mcp-server`). It is not wired in v2; the addresses above do the same job. To wire a server, see the skill `hermes-mcp-diagnosis`.
