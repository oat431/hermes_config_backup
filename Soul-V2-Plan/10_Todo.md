---
title: "Soul V2 Todo"
tags: [hermes, soul, plan, v2, todo]
created: 2026-12-18
status: active
---

# 10 · Todo

> **Index:** [[00_Soul-V2-Plan-Index]]
> **What this is:** the one place to see what is left. The reasoning stays in the linked docs; tick things off here.
> ⚠️ This repo is public. No income, health, or other personal figures in this note.

## 🎯 This weekend (19–20 December): soul details

Design on paper only. Nothing gets installed, and no v1 soul is touched.

### 1. Decide first

Each has a default, so "use the default" is a valid answer.

- [ ] **L1** How Praeceptor keeps money figures out of Work and People sessions ([[03_Life-Style-V2]])
- [ ] **L2** Where the money client profile lives; it can't be in this repo
- [ ] **L3** How one Selfhood voice covers four domains in under 120 lines
- [ ] **L4** "Don't just agree" as a hard rule in Selfhood and Praeceptor
- [ ] **L5** Which new hats are needed: fill in the table in NOTE 16 §7 first (`~/knowledge_base/oralita_md/personal/note/NOTE_16_domains-of-living.md`)
- [ ] **D1** Names for the five AI-SDLC souls: keep `manager`, `designer`, `worker`, `auditor`, `it-support`, or rename them to match the life souls? ([[00_Soul-V2-Plan-Index]])
- [ ] **D2** `ui-ux`: a hat under Designer, or its own soul?

### 2. Write the shared template

- [x] Research: is there a SOUL.md standard? ([[11_Soul-Standard-Research]])
- [ ] Decide S1–S6 in [[11_Soul-Standard-Research]]
- [ ] Review the main soul against the research (S6)
- [ ] Build the `soul-creator` skill (new / audit / v1→v2 / adapt / lint)

- [ ] Soul template, under 120 lines, with every section from [[01_Design-Principles]] §3
- [ ] Hat skill template

### 3. Detail the life souls

For each: principles, voice, hats, skill routing, hard rules, handoffs.

- [ ] Selfhood: Body, Mind, Learning, Meaning
- [ ] Praeceptor: Work, Money, People
- [ ] Artificium: Play and making
- [ ] Sanctuarium: Home, Places (no v1 soul to start from)
- [ ] Confirm the handoff table in [[03_Life-Style-V2]]

### 4. Detail the AI-SDLC souls

- [ ] `it-support`: review the existing draft in `examples/it-support/` ([[06_Example-IT-Support]])
- [ ] `worker`
- [ ] `auditor`
- [ ] `designer`
- [ ] `manager`

If time runs out, finish steps 1 and 2 and review `it-support`. It is the pilot, so it is the only soul that blocks the next stage.

## Next: build and pilot

Full detail in [[05_Rollout-and-Validation]].

- [ ] **Phase 0** Confirm D5 (pilot), D6 (two weeks side by side), and D7 (separate v2 registry)
- [ ] **Phase 0** Create the private `oralita-agent-knowledge-base` repo ([[08_Agent-Knowledge-Base]], "Start small")
- [ ] **Phase 0** Run the Hermes setup tests ([[07_Hermes-Fit]], "Add to the rollout")
- [ ] **Phase 1** Build `workflow-v2/`: merge duplicates, move misplaced skills, write `network-ops` ([[04_Skill-Library-Reorg]])
- [ ] **Phase 2** Save both templates in `soul-collection/_templates/`
- [ ] **Phase 3** Pilot `it-support` against v1 `devops`

## Later

- [ ] **Phase 4** `worker` → `auditor` → `designer` → `manager`
- [ ] **Phase 5** `selfhood` → `artificium` → `praeceptor` → `sanctuarium`
- [ ] **Phase 6** Write `profile-registry-v2.md`, update the main soul, retire v1 pair by pair
- [ ] Move the home-lab notes into `it-support/facts/` (K4)
- [ ] Write the link-check and staleness scripts (K2)
- [ ] Choose the knowledge sources for the life souls (K5)

## Housekeeping

Found while writing this list, 2026-12-18.

- [ ] **Money soul and git.** `Hermes-Setup-Install.md` (lines 63 and 315) says `financial-advisor-soul.md` is gitignored, but it is tracked and public. Its client profile table is blank in every version. Either ignore and untrack it, or correct the guide. Keep real figures out until then.
- [ ] **Mark the fresh clone as done.** Nine repos are real clones under `~/knowledge_base` since 2026-12-14, but [[09_Knowledge-Base-Folder]] (phase 4) and the index still say "to do".
- [ ] **Check the hand-copied files.** A search of F: and the home folder, six levels deep, did not find these items from doc 09: `oralita_health`, `panomete-tech`, and `MIGRATION_PLAN.md` from `occupation-knowledge`. Confirm they were moved or removed on purpose.
- [ ] **`psychology_book` and `sre-knowledge`** turned up only in the 2026-09-17 backup. Restore them, or let them go.
- [ ] **Finish moving out of F:.** `bg3_adventure_memo`, `oralita_plan_overview`, and `panomete_platform` are still in `F:\obsidian_note`.
- [ ] **`Sahachan_Document`** (50 files) has no git repo, so it has no backup on GitHub.

## Done

- [x] 2026-12-18: four life souls decided and named (D3, D4), plan docs updated
- [x] 2026-12-16: domains of living mapped (NOTE 16)
- [x] 2026-12-14: every path rewritten to `~/knowledge_base`, repos cloned onto C:
