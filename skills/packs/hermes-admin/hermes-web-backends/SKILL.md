---
name: hermes-web-backends
description: "Use when web search or reading a web page fails in Hermes, returns nothing, or should use another provider."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [hermes, web-search, web-extract, searxng, configuration]
    related_skills: [hermes-mcp-diagnosis, web-research]
---

# Web search and page reading in Hermes

Two tools, two jobs: `web_search` finds pages, `web_extract` reads one. Each can have its own provider, and **some providers can only search**. That is behind most errors.

## Who can do what

Checked in version 1.0.6 on 2026-12-22. The current table: `hermes tools`, "Web Search & Extract".

| Provider | Search | Read | Without a key? |
|---|---|---|---|
| SearXNG (own server) | yes | **no** | yes, needs `SEARXNG_URL` |
| DDGS, Brave (free) | yes | **no** | yes |
| Exa, Parallel, Keenable, Firecrawl | yes | yes | yes, with a limit |
| Tavily | yes | yes | yes, if you choose it yourself |

A Hermes without any web settings rotates through the free ones. As soon as `web.backend` names a provider, that one counts.

## The settings

```yaml
web:
  backend: searxng          # for both jobs, unless a line below says otherwise
  search_backend: ""        # only for searching
  extract_backend: ""       # only for reading
```

Usual mix here: search with the own SearXNG, read with a provider that can read:

```bash
hermes config set web.search_backend searxng
hermes config set web.extract_backend firecrawl
```

The change counts from the next call, without a restart. Show it first and wait for a yes. A provider that reads pages for you sees every address you open. That is a decision for Panomete, not a detail.

## Find the fault

| What you see | Cause | Do |
|---|---|---|
| "search-only backend" | The provider can't read pages | Set `web.extract_backend`. Trying again changes nothing |
| Search finds nothing at all | SearXNG is down, or not reachable from here | Open `<SEARXNG_URL>/search?q=test&format=json` |
| That address says "invalid format" or 403 | JSON isn't switched on in SearXNG | `search.formats: [html, json]` in its `settings.yml`, then restart it |
| Works in one profile only | `SEARXNG_URL` is missing in the other's `.env` | Add it there |
| The MCP server `searxng` works, `web_search` doesn't | Two separate things with separate settings | Repair the one that is broken. Until then, the MCP tool can read pages too |
| A single page stays empty | It is built by scripts, or refuses robots | Use the browser |

While reading is broken, for one page: `curl -sL "<address>"`.

Only names from `.env`, never values. Is the server itself down? That is the `operator`'s work.

## Finished When

- [ ] One search and one page read worked, in the profile where it failed
