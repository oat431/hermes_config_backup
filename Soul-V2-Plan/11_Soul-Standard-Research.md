---
title: "Soul Standard Research"
tags: [hermes, soul, plan, v2, research, soul-creator]
created: 2026-12-18
status: draft
---

# 11 · Is there a SOUL.md standard? (research for the soul creator)

> **Index:** [[00_Soul-V2-Plan-Index]] · **Uses:** [[01_Design-Principles]], [[07_Hermes-Fit]]
> **Why:** before rebuilding the soul creator (today a section inside the `hermes-profile-setup` skill), check what Hermes and the wider agent world already define as a "soul", so the new skill follows a standard where one exists and only invents where none does.
> Checked 2026-12-18 against the Hermes docs online and the installed source (`%LOCALAPPDATA%\hermes\hermes-agent`, commit `e84079c`, 2026-12-16).

## Verdict

❌ **There is no ratified SOUL.md standard.** The name started as an OpenClaw convention and several groups now publish competing formats.

✅ **For Hermes, the official docs plus the source are the standard that counts.** They set where SOUL.md lives, what it should hold, how it loads, and its size limit. Everything else below is ideas to borrow from.

## 1. What Hermes itself defines (official)

Sources: docs pages *Use SOUL.md with Hermes* and *Personality & SOUL.md*, plus `agent/prompt_builder.py` and `hermes_cli/default_soul.py`.

| Rule | Detail |
|---|---|
| Role | SOUL.md is the **identity, slot #1** of the system prompt. It **replaces** the built-in default identity; nothing is wrapped around it |
| Location | Only `$HERMES_HOME/SOUL.md` (per profile: `profiles/<name>/SOUL.md`). Never read from the working directory |
| What goes in | Tone, personality, communication style, directness/warmth, what to avoid stylistically, how to handle uncertainty, disagreement and ambiguity |
| What stays out | Repo conventions, file paths, commands, ports, architecture, project workflow → `AGENTS.md`. "If it should follow you everywhere, SOUL.md; if it belongs to a project, AGENTS.md" |
| Suggested shape | `# Identity` · `# Style` · `# Avoid` · `# Defaults` (headings optional) |
| Strong soul | Stable, broadly applicable, specific in voice, not loaded with temporary instructions. Weak: project details, contradictions, micro-managing every reply, generic filler ("be helpful") |
| Load path | Prompt-injection scan (a hit only warns for SOUL.md, see `/context`), then truncation, then verbatim |
| Size cap | `context_file_max_chars`, else dynamic: 6% of the model's context window in chars, floor **20,000 chars**, ceiling 500K. Over the cap: keep the first 70% and last 20%, cut the middle |
| Live edits | A running session keeps its old soul. A **new session** picks up the change |
| Prompt stack | SOUL.md → tool guidance → memory/user → skills index → context files (AGENTS.md) → timestamp → platform hints → `/personality` overlay |
| Overlay | `/personality <name>` and `agent.personalities` in config are session overlays on top of the soul. `display.personality` also injects a preamble, so leave it empty on persona profiles |
| Bot Mode | A `## Messaging other agents` section is **stripped at load** (`bots/roster_probe.py`). The server injects the live roster itself. Never use that heading in a soul |

### The Nous default soul (seeded on first run)

The text every new profile gets is a short **voice** soul: match reply length to the ask, finished work = what changed / verified / left, no filler, no restating, plain claims, say when unsure, agree only when right, depth on demand. It is a good baseline for the "Style" part of any soul, and the official example personas (pragmatic engineer, research partner, teacher, tough reviewer) are all 8–15 lines.

### Agent distributions (the official *package* format)

`hermes profile install <git-url>` installs a whole agent from a repo:

```text
my-agent/
├── distribution.yaml   # name, version, description, hermes_requires, env_requires
├── SOUL.md
├── config.yaml
├── skills/
├── cron/
└── mcp.json
```

This is the nearest thing Hermes has to a "soul standard" for sharing: the soul ships **with** its skills and config. It maps well onto v2 (one role soul + its hats and packs). ⚠️ A SOUL.md planted by a distribution is not approval-gated like your own file, so only install distributions you wrote or reviewed.

### Node-style soul template (Kanban)

`optional-skills/creative/kanban-video-orchestrator/assets/soul.md.tmpl` is a fill-in template for an agent that works as one node in a team: role name · project context (files to read) · what you do · inputs you read · outputs you produce · toolsets and skills · rules · common commands. This is the shape of the **node build** in [[07_Hermes-Fit]].

## 2. Prior art outside the official docs

| Source | What it is | Worth borrowing |
|---|---|---|
| **Soul Finder** (RegeneratusLabs, MIT, in the Hermes plugin catalog) | Plugin + skill: offers to build a SOUL.md on first run, `/soul` audits and refines a stale one | Two soul **classes** (below); audit → draft → condense → decide where context goes → ship with approval; SOUL/AGENTS/memory decision tree; tone check "cheeky ≠ mean"; pitfalls (per-profile souls, `display.personality`, new session needed). Catalog lists **linux/macos only**, so borrow ideas, don't install on Windows |
| **OpenClaw templates** (docs.openclaw.ai) | Multi-file workspace: `SOUL.md` (values, tone, boundaries), `IDENTITY.md` (name, emoji, vibe), `AGENTS.md` (operating rules, red lines), plus `USER`, `MEMORY`, `TOOLS`, `HEARTBEAT` | The split itself; "have opinions"; "you're a guest in someone's life"; "this file is yours to evolve, tell the user if you change it" |
| **Soul Spec** (ClawSouls) | Package spec: `soul.json` manifest + `SOUL.md` required; `IDENTITY`, `AGENTS`, `STYLE`, `HEARTBEAT` optional; SoulScan linter (schema, injection, secrets, consistency) | The idea of a **linter** for souls. The spec churns fast (v0.5.2 current, v0.6 draft), so don't adopt the format |
| **Soul.md RFC-1** (rokoss21, CC BY 4.0) | A very long provider-neutral spec for persona, voice and decision style | Too heavy to follow; skip |
| **BetterClaw guide** | Five sections: who you are, how you talk, what you always do, what you never do, when you're unsure | Same shape as the Hermes official one; confirms it |

### Soul Finder's two classes

| Class | Size | Holds | Fits |
|---|---|---|---|
| **Voice** | ~15–30 lines | Tone and style only | A personal assistant voice |
| **Persona** | 60–100+ lines | Voice + operating stance, decision framework, values | A role with a job |

## 3. What this means for us

### Where our souls sit against the standard

| Soul | Class | Against the official rules |
|---|---|---|
| v1 specialists (110–350 lines) | Persona, overloaded | ❌ Vault paths, template tables, curricula inside the soul: the exact "project details" the docs warn against. v2 already fixes this by moving them into hat skills |
| v2 role souls (≤120 lines, [[01_Design-Principles]] §3) | Persona | ✅ Mostly. Hats name **skills**, not paths or commands, so they stay soul-level. The routing table moved to the knowledge base on 2026-12-22. Keep vault paths out |
| Main soul (161 lines, wide: "move this, delete that, back up this", routing, soul creation) | Persona + router | ✅ Rewritten 2026-12-22, 95 lines: voice, modes and hard rules stay; triggers and close calls are in the fleet registry; how to move and delete safely is a card |
| Graph/bot nodes | Node | Use the Kanban node template shape; pair with `skills.auto_load` |

### Merged template (proposal, to confirm)

Hermes official sections first, v2 anatomy after:

```markdown
# SOUL.md — <Name> <emoji>

## Identity        who, role, mission (2–4 lines)            ← Hermes "Identity"
## Style           voice, length, directness (4–8 bullets)   ← Hermes "Style"
## Avoid           stylistic and behavioural no-gos          ← Hermes "Avoid"
## Defaults        when unsure / disagreeing / ambiguous     ← Hermes "Defaults"
## Core Principles 4–6, hold across every hat                ← v2
## Hats            hat → when → hat skill                    ← v2 (Persona only)
## Skill Routing   where the routing table is, and a fallback  ← v2 (Persona only)
## Boundaries      hard rules, confirm-before list           ← v2
## Handoffs        which soul for what                       ← v2
```

Voice-class souls stop after **Defaults**. Session Protocol and Memory & Continuity from §3 could move into one shared skill instead of being repeated in every soul (open point S4).

### What a new soul-creator skill should do

✅ **Built 2026-12-22:** `skills/packs/hermes-admin/soul-creator/`.

The v1 creator was one section of `hermes-profile-setup` (449 lines that also cover memory cleanup, provider migration, sync and replication). A separate skill makes soul work loadable on its own and leaves `hermes-profile-setup` for profile plumbing.

| Mode | Input | Output |
|---|---|---|
| **New** | An idea for a role | Grill (numbered questions, lettered options, ≤10 per round) → pick class → draft from the template → review gate |
| **Audit / refine** | An existing soul | Split each section into soul / hat skill / pack skill / AGENTS.md / memory; condense; show a diff |
| **v1 → v2** | A v1 soul | Role soul + hat skill(s) with the knowledge moved into `references/` |
| **Adapt** | A foreign soul (OpenClaw etc.) | Mapping table already in `hermes-profile-setup` |
| **Lint** | Any soul | Checks below |

**Lint checks** (a script, like the existing `verify_soul_refs.py`):

- [ ] Line budget per class (Voice ≤30, Persona ≤120) and well under the 20,000-char floor
- [ ] No file paths, commands, ports or URLs (they belong in skills or AGENTS.md)
- [ ] No `## Messaging other agents` heading
- [ ] No secrets, IPs, personal figures (this repo is public)
- [ ] No phrases that trip the injection scanner (check `/context` after install)
- [ ] Every skill named in Hats and in the soul's `01_skill-routing.md` exists
- [ ] Has Identity, Style, Avoid, Defaults

Keep from today's creator: grill-first, the review-first gate, the install checklist, the smoke test, "open a new chat, don't just restart".

## Open points

| #   | Question                                                                    | Default                                                                        |
| --- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| S1  | Name and home of the new skill                                              | ✅ `soul-creator`, in `hermes-admin` for the main profile                       |
| S2  | Adopt the merged template (Identity/Style/Avoid/Defaults + v2 sections)?    | ✅ Yes: `souls/_templates/soul-template.md`                                     |
| S3  | Keep the Voice / Persona / Node classes?                                    | ✅ Yes: in `soul-creator`                                                       |
| S4  | Session Protocol + Memory & Continuity: in every soul, or one shared skill? | ✅ One shared skill: `session-protocol`                                         |
| S5  | Ship each v2 soul as an agent distribution?                                 | Later, after the pilot. Decide it together with P2 in [[12_Pre-Flight-Script]] |
| S6  | Review the main soul against this before building the creator?              | ✅ Done 2026-12-22                                                               |

## Sources

- Hermes docs: [Use SOUL.md with Hermes](https://hermes-agent.nousresearch.com/docs/guides/use-soul-with-hermes), [Personality & SOUL.md](https://hermes-agent.nousresearch.com/docs/user-guide/features/personality); *Agent Distributions* (`apps/docs/content/en/user-guide/profile-distributions.md` in the source)
- Hermes source: `hermes_cli/default_soul.py`, `agent/prompt_builder.py` (`load_soul_md`, `_truncate_content`), `bots/roster_probe.py`, `hermes_cli/profile_distribution.py`, `plugin-catalog/soul-finder.yaml`
- [Soul Finder](https://github.com/RegeneratusLabs/Soul-Finder) and its [skill](https://raw.githubusercontent.com/RegeneratusLabs/Soul-Finder/main/skills/soul-finder/SKILL.md)
- [OpenClaw SOUL.md template](https://docs.openclaw.ai/reference/templates/SOUL.md)
- [Soul Spec overview (ClawSouls)](https://docs.clawsouls.ai/docs/spec/overview)
- [Soul.md RFC-1](https://github.com/rokoss21/soul.md)
- [BetterClaw SOUL.md guide](https://www.betterclaw.io/blog/hermes-soul-md-guide)
