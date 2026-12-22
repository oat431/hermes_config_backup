---
title: "Soul V2 Plan Index"
tags: [hermes, soul, fleet, plan, v2]
created: 2026-12-12
updated: 2026-12-21
status: draft
---

# Soul V2 Plan: AI-SDLC-v2 and Life-Style-v2

> **What this is:** the improvement plan for a second soul collection built on the **role soul + skill** model. One soul per role family; specific knowledge comes from skills loaded at the start of a session ("talk to Operator, load `network-ops` first").
> **What this is not:** an edit of the current souls. `soul-collection/AI-SDLC/` and `soul-collection/Life Styles/` aren't rewritten. Each v1 soul and its skills stay until their v2 fleet is drafted, and are then moved or removed (D9).
>
> **Checked 2026-12-21:** no v1 specialist profile is installed in Hermes any more; only `default` is. They were exported on 2026-12-14/15 and then removed. So nothing runs side by side unless an export is imported again ([[05_Rollout-and-Validation]]).

## Why

| Today (v1) | Problem |
|---|---|
| 18 profiles (17 specialists + main), one soul per job | Many souls share the same background, so routing is fuzzy (the main soul already needs a tie-break table) |
| Souls are 110–350 lines, 4,333 lines total | Most of each soul is knowledge (vault paths, curricula tables, formulas), loaded every session whether needed or not |
| Skills live under the profile that happened to write them | Duplicates and misplaced skills: Go skills under `product-owner`, interview skills under `full-stack`, `nginx-streaming-proxy` under `ui-ux` |
| Each profile has its own memory | Related history is split across profiles (homelab facts in `devops`, PC facts mixed in too) |

Your roles vault already designed the answer: `document_template\25_Merge_Documents\roles\R00-Roles-Index.md` says *"Positions are hats, not headcount."* V2 makes the souls follow it.

## Target at a glance

| Collection | v1 profiles | v2 profiles |
|---|---|---|
| AI-SDLC | 8 | 5 (one per fleet: manager, designer, worker, auditor, operator) |
| Life Style | 10 | 4 (selfhood, sanctuarium, praeceptor, artificium) |
| Main | 1 | 1 (rewritten 2026-12-22, new registry) |
| **Total** | **19** | **10** |

> **Step zero (before anything else):** every repo under one root, `~/knowledge_base`, see [[09_Knowledge-Base-Folder]]. Paths are rewritten; the fresh clone onto C: is still to do.

## Where v2 lives (2026-12-21)

New folders get their final names now, without `-v2`, so nothing is renamed when v1 goes.

```text
hermes_config_backup/
├── agent-knowledge-base/   # doc 08: _common/ + one folder per soul
├── souls/                  # main/, ai-sdlc/, life-style/, _templates/
├── skills/                 # hats/, packs/, shared/ (doc 04)
├── Soul-V2-Plan/
├── soul-collection/        # v1, shrinks fleet by fleet
└── workflow/               # v1, shrinks fleet by fleet
```

## Documents

| # | Document | Covers |
|---|---|---|
| 01 | [[01_Design-Principles]] | The role soul + skill model, soul anatomy and size budget, hat vs pack skills, when to merge and when not |
| 02 | [[02_AI-SDLC-V2]] | Five fleet souls, the hats each wears, v1 → v2 mapping |
| 03 | [[03_Life-Style-V2]] | Four life souls over ten domains of living, boundaries, open points, v1 → v2 mapping |
| 04 | [[04_Skill-Library-Reorg]] | `skills/` layout, duplicates to merge, misplaced skills to move, skills to extract from v1 souls |
| 05 | [[05_Rollout-and-Validation]] | Phases, pilot, test prompts, success criteria, rollback |
| 06 | [[06_Example-IT-Support]] | **Example only, not the real draft.** Worked example: an `it-support` soul, 4 hats, 2 new packs (`examples/it-support/`), sample sessions, and the same parts as a graph node |
| 07 | [[07_Hermes-Fit]] | Checked against the Hermes source: v2 runs natively (souls, skill index, bundles, shared dirs, auto_load), the self-evolving skill loop keeps working, and 3 settings to get right |
| 08 | [[08_Agent-Knowledge-Base]] | A central knowledge layer for agents, in this repo at `agent-knowledge-base/` (agent-first folders, one owner per item, others link; `_common/` for ownerless rules and styles), link and staleness checks, RAG only on evidence |
| 09 | [[09_Knowledge-Base-Folder]] | Step zero: every repo under `~/knowledge_base` (one root, any OS); how to write the path per tool; status; fresh-clone steps and what a clone would lose |
| 10 | [[10_Todo]] | What is left to do: this weekend, next, later, and housekeeping |
| 11 | [[11_Soul-Standard-Research]] | Is there a SOUL.md standard? Hermes official rules (identity slot, size cap, what stays out), outside prior art (Soul Finder, OpenClaw, Soul Spec), a merged template, and what a new `soul-creator` skill should do |
| 12 | [[12_Pre-Flight-Script]] | Spec for one script that lets anyone check and install this setup: `check`, `facts`, `install` |

## Open decisions (yours)

| # | Decision | Default in this plan |
|---|---|---|
| D1 | Profile slugs for the five fleet souls | ✅ **Decided 2026-12-21:** `manager`, `designer`, `worker`, `auditor`, `operator`. IT support became the `it-technician` hat of `operator` |
| D2 | Does `ui-ux` join the Designer soul, or stay its own profile? | ✅ **Decided 2026-12-21:** joins `designer` as the `ux-designer` hat |
| D3 | Life-Style grouping | ✅ **Decided 2026-12-18:** four souls by domain of living: `selfhood`, `sanctuarium`, `praeceptor`, `artificium` ([[03_Life-Style-V2]]) |
| D4 | Where does `audiophile` live? | ✅ Settled by D3: `artificium` (play and making) |
| D5 | Which AI-SDLC soul goes first (the pilot) | ✅ **Decided 2026-12-21:** `operator`. Its soul, skills and knowledge base are drafted and wait for review |
| D6 | How long v1 and v2 run side by side before a v1 profile is retired | ⏳ **Needs a new answer:** no v1 profile is live. Suggested: two weeks of real use of each v2 soul, and import a v1 export only when a comparison is wanted |
| D7 | Main soul routing: update `hermes-main-soul.md` to point at v2, or add a separate v2 registry first | ✅ **Done 2026-12-22:** a new main soul (`souls/main/main-soul.md`, draft) and a new registry in the knowledge base (`agent-knowledge-base/main/facts/fleet-registry.md`). The live one changes only with your OK |
| D8 | Which collection goes first | ✅ **Decided 2026-12-21:** AI-SDLC first, life souls after; finance and health skills later |
| D9 | What happens to the v1 folders | ✅ **Decided 2026-12-21:** **move, don't copy.** When a fleet is drafted, its v1 skills are moved into `skills/` and changed there, and what they replace is removed in the same pass. Procedure in [[04_Skill-Library-Reorg]] §1. The complete v1 is commit `c840c86`. (Earlier the same day: keep everything until the end.) |

## Guardrails

- No v1 `SOUL.md`, profile `config.yaml`, or live profile folder is modified by this plan. New profiles are created; old ones are retired only after D6.
- The main soul (`hermes-main-soul.md`) is changed only with explicit permission (D7).
- Every phase ends with a commit in this repo, so any step can be reverted.
