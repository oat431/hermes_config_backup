---
title: "Pre-Flight Script"
tags: [hermes, plan, v2, install, script, setup]
created: 2026-12-21
status: draft
---

# 12 · Pre-flight script: let anyone install this setup

> **Index:** [[00_Soul-V2-Plan-Index]] · **Related:** [[08_Agent-Knowledge-Base]] (Setup runbook), [[05_Rollout-and-Validation]]
> **Status:** idea from 2026-12-21, written down as a spec to react to. Nothing is built.

## Goal

Someone clones this repo, runs one script, and learns what is missing. If they agree, it installs the souls they pick. The same script rebuilds Panomete's own machine.

Today that is manual: the README's Pre-flight section covers the folders, and `Hermes-Setup-Install.md` has steps 0–9 to follow by hand.

## Three commands

| Command | Does | Changes anything? |
|---|---|---|
| `check` (default) | Reports what is ready and what is missing | No |
| `facts` | Copies the blank templates for the chosen souls so the user can fill in their own details | Creates new files only |
| `install` | Creates the chosen Hermes profiles with their souls and skills | Yes; shows the plan and asks first |

## What `check` looks at

| Check | If missing |
|---|---|
| Git and Hermes are installed, and Hermes is recent enough | Say how to install or update |
| This repo sits in a folder with the other vaults (`VAULTS_ROOT`) | Show the path it worked out, and how to override it |
| Optional vaults (`swe-knowledge`, `occupation-knowledge`, …) | Warn only; list what the souls lose without them |
| Each chosen soul has its `01_skill-routing.md`, and every skill in it is installed in the profile | Name the missing skills |
| Skills in the profile differ from the ones in this repo, because Hermes improved them while working | List them; Panomete decides which version wins. Never overwrite either side |
| Knowledge base pointers resolve | Run the link check from doc 08 |
| Facts are filled in for the chosen souls | Point to `facts` |
| A profile with the same name already exists | Say so; `install` will skip it |
| API keys the chosen souls need | Name the key and where it goes. Never ask for the value |

## Rules

1. **Read-only by default.** Only `install` and `facts` write.
2. **Never overwrite** an existing profile, `SOUL.md`, `config.yaml`, `.env` or facts file.
3. **Never ask for, print or store a key.** Same rule as the setup guide: keys are typed by hand.
4. **Pick souls, not everything.** Someone who wants only `operator` gets only that soul, its hats and its packs.
5. **Safe to run twice.** A second run changes nothing if the first one worked.
6. **Works on Windows, Linux and macOS.**

## Someone else's machine

`agent-knowledge-base/` holds Panomete's facts, and a clone includes them. Without care, a new user's `operator` would describe Panomete's server as theirs. So `facts` must make the user's own facts win. How depends on P1.

## When it gets built

| Phase | Part |
|---|---|
| 3 (pilot) | `check`, for one soul. The pilot shows what an install really needs |
| 6 (cutover) | `facts` and `install`, once all souls exist |
| 7 | Replace the README's Pre-flight section and the manual parts of `Hermes-Setup-Install.md` |

## Open points

| # | Question | Suggested default |
|---|---|---|
| P1 | How are personal facts kept apart from shared ones? | A public `_template-<name>.md`, plus a git-ignored `<name>.local.md` that wins when it exists. This would also fit money and health (L2). ⚠️ Git-ignored files are not backed up by GitHub, so they need their own backup |
| P2 | Use Hermes' own `hermes profile install` for the install step? | Test it in the pilot. It takes a folder with a `distribution.yaml`, a soul and its skills, but it expects each agent to carry its own `skills/`, while v2 shares packs between souls |
| P3 | Language | Python, standard library only, so one script covers all three systems. Confirm in the pilot that a fresh Hermes install leaves a usable Python; if not, check for it first |
| P4 | Does it cover the homelab parts (SearXNG, MCP servers)? | No, only check and link to the setup guide |
