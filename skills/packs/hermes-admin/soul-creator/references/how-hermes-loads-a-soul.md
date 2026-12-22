# How Hermes loads a soul

Checked in the source of version 1.0.6 on 2026-12-22 (`agent/prompt_builder.py`, `load_soul_md`). Look again after a large update.

| Question | Answer |
|---|---|
| Which file? | `SOUL.md` in the home of the running profile. Never one from the working folder |
| Where in the prompt? | First. It replaces the built-in identity |
| When is it read? | When the prompt of a session is built. Nobody watches the file |
| Does a running chat notice a change? | No. It keeps its stored prompt. A new chat reads the new file |
| Can running chats be refreshed? | `hermes sessions refresh-prompts` (with `-p <profile>`). Each one rebuilds its prompt once, on its next turn |
| Is it cut? | Yes, when it is over the limit for context files (at least 20,000 characters): the middle goes, start and end stay. 120 lines are far below that |
| Is it checked? | It is scanned for injected instructions. For your own file a hit is a warning. A soul that came with an installed distribution (`distribution.yaml`) is blocked |
| Who overwrites it? | Hermes writes one only if it is missing. The curator doesn't touch it. `hermes profile update` may, in a profile that came from a distribution |
| Which profiles are affected? | Only the one whose home it is, and subagents started with that profile |

So installing an approved soul can't disturb work that is running. It also means that nothing changes until a new chat is opened.

A session layer on top: `/personality <name>` for one session, and `display.personality` in the config for every one. Keep the second empty on profiles with a soul.
