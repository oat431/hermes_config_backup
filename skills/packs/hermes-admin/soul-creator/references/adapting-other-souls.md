# Adapting a soul from somewhere else

There is no shared standard for `SOUL.md`. Hermes, OpenClaw and others use the same file name with different ideas of what goes in.

## Mapping

| There | Here |
|---|---|
| OpenClaw `SOUL.md` (values, tone, limits) | The soul |
| OpenClaw `IDENTITY.md` (name, emoji, vibe) | Section Identity |
| OpenClaw `AGENTS.md` (operating rules) | House rules in the knowledge base, or a skill |
| OpenClaw `USER.md`, `MEMORY.md`, daily journal files | Memory and the knowledge base. Hermes finds old chats by itself |
| OpenClaw `TOOLS.md`, `HEARTBEAT.md` | The profile's tools and scheduled jobs |
| Claude Code `CLAUDE.md` | Mostly a project's `AGENTS.md`; only tone and limits are soul material |
| Claude Code subagent (`.claude/agents/*.md`) | A hat skill |
| "I look in the files under `~/.openclaw/…`" | Remove. That path doesn't exist here |
| "my human", "the user" | Panomete |

## Keep, rewrite, drop

- **Keep** the domain thinking: how it weighs signals, what it refuses, its sense of proportion.
- **Rewrite** the tone after the interview. A stranger's tone is the part that fits worst.
- **Drop** installation steps, update commands, links that should be opened at the start, and anything that asks for keys or sends data away.

Example: a personal trainer for OpenClaw brought a good table "signal → what to do" and clear limits. Both stayed, as part of a hat skill. Its journal files, start-up routine and paths went.

## Licence

Note the source and its licence next to the draft. No licence means: take ideas, not sentences.
