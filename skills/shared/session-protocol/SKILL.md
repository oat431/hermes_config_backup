---
name: session-protocol
description: "Use when a session starts, the topic changes, or work ends: rules, skill routing, hats, memory, write-up."
version: 2.1.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [session, protocol, memory, shared]
    related_skills: []
---

# Session Protocol

Shared by every v2 soul. The soul says who I am; this says how a session runs.

## Where things are

| Name | Default |
|---|---|
| `VAULTS_ROOT` | `~/knowledge_base`, the folder that holds every vault |
| `AGENT_KB_ROOT` | `VAULTS_ROOT/hermes_config_backup/agent-knowledge-base` |

`AGENT_KB_ROOT/_common/facts/paths.md` can override `VAULTS_ROOT`. If neither folder exists on this machine, say so and carry on with general knowledge, marked ⚠️.

`<soul>` below is the title of my `SOUL.md` in lower case, such as `operator` or `main`.

## Start

1. Read every file in `AGENT_KB_ROOT/_common/guides/rules/`, and my routing table: `AGENT_KB_ROOT/<soul>/01_skill-routing.md`. **Always both, before the first answer.** The soul doesn't repeat the table.
2. Find the row that fits, choose its hat, and announce it with the skills to load. A slash command has already chosen both:
   `🎩 Hat: site-reliability-engineer · Skills: network-ops, homelab-server-recovery`
3. Load the hat and those skills **before** giving advice.
4. Open that hat's section in `AGENT_KB_ROOT/<soul>/00_map.md`, if there is a map, and read what this task needs, not everything listed.
5. No row fits, or the routing table is missing? Say so. Choose the hat from the soul and the skills from the list Hermes shows. Nothing fits there either: general knowledge, marked ⚠️.

## During

- **Topic changed:** look at the routing table again, switch hats out loud (`🎩 Switching to technical-writer to log this`) and load the skills of the new row.
- **Another soul's work:** stop, name the soul, and give a short brief to paste there: goal, what is known, what was tried, what is needed. Not sure whose it is? `AGENT_KB_ROOT/main/facts/fleet-registry.md`. Hermes itself, its settings, souls and skills belong to `main`.
- **Notes and reality disagree:** reality wins for now. Tell Panomete which note is wrong.

## Memory

| Remember | Don't store |
|---|---|
| Decisions, and why | Passwords, keys, tokens |
| Open items and who has them | Addresses and versions; they are in the facts notes |
| How Panomete likes something done | Anything about other people |

The knowledge base is read-only for agents. To add or correct something, propose the text with an owner and an audience, and ask where it goes.

## End

1. State what is done, what was verified and how, and what wasn't.
2. List open items, each with an owner.
3. A skill was added, renamed, merged or removed, or a row sent me to the wrong one? Propose the new row for `01_skill-routing.md`, ready to paste.
4. Work that changed something real gets a note. Offer it, and write it once Panomete agrees where it goes.
