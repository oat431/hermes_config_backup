---
name: hermes-mcp-setup
description: "Use when adding an MCP server to Hermes, choosing which profile gets it, or when servers use too much memory or all start at once."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [hermes, mcp, tools, lazy, performance, windows]
    related_skills: [hermes-mcp-diagnosis, artcraft-mcp-wiring, hermes-profile-setup]
---

# MCP servers in Hermes: add and keep them light

A tool server gives an agent new abilities, runs with your rights, and costs memory and attention. So: few, on purpose, only where they are used.

A server that exists but fails → `hermes-mcp-diagnosis`. PhotoCraft, LightCraft, DeckCraft, FigCraft, PdfCraft → `artcraft-mcp-wiring`.

## Before adding

1. **Is it needed?** Hermes already has files, a shell, web and a browser.
2. **Who makes it?** Prefer the vendor's own server. `npm view <package> version deprecated time.modified` shows whether it is still looked after. An unknown package is a stranger's program with access to your files.
3. **Which profiles?** Servers aren't inherited from main. Each profile has its own list. Add it only where a routing table needs it.
4. **What may it touch?** The smallest folder, a read-only database user, a key with few rights.

## Add

Show the block, wait for a yes, then:

```bash
hermes -p <profile> mcp add <name> -- npx -y <package> <arguments>   # local program
hermes -p <profile> mcp add <name> <url>                             # server on the web
hermes -p <profile> mcp test <name>
```

What the entry should look like in `config.yaml`:

```yaml
mcp_servers:
  filesystem:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-filesystem", "F:/projects"]
    timeout: 120
    connect_timeout: 60
    lazy: true                   # start on first use
    idle_timeout_seconds: 900    # stop after 15 quiet minutes
```

- **`-y` for npx**, or it waits for an answer that nobody gives.
- **Keys go into `.env`**, and the entry refers to them: `"${MCP_GITHUB_API_KEY}"`. Never into `args`: other programs can see those.
- **One parent folder is enough.** A file server includes everything below it. That also means: don't give it your whole home folder.
- **Either `command` or `url`**, not both.
- A database server gets its own user that can only read.

Afterwards `/reload-mcp`, or restart the app. A chat that is open keeps its old tools. Count the tools in a new one.

## Local file search with Everything

`everyfile` finds files by name on all drives at once, but brings no server of its own. A small bridge does it: `references/everyfile-bridge.md`.

## Too many processes, too much memory

1. **Measure** before changing anything: `references/measuring-mcp-cost.md`. It also shows how not to be fooled by processes that only look abandoned.
2. **Remove** servers nobody uses from profiles. Best effect.
3. **`lazy: true` and `idle_timeout_seconds`** for the rest.
4. `single_instance: true` for a server that may run only once.

**`lazy: true` is set, but everything starts anyway?** That is a known fault in Hermes, and each Hermes update brings it back: `references/lazy-start-bug.md`, with a script that checks and repairs.

## Connectors are something else

Connectors in the desktop app run at the provider, so they cost no process on this computer. The sign-in counts for the whole account, but each one is **switched on per agent**. They are not in `config.yaml`. Before promising one as a replacement for a local server, look whether it is in the list: GitHub, draw.io, Postgres, SearXNG and local files had none when this was last checked.

## Finished When

- [ ] `hermes mcp test` is fine, and one tool did something real in a new chat
- [ ] No key stands in `config.yaml` or in the chat
- [ ] The setup guide lists the server, without keys
