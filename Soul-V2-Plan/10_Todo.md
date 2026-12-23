---
title: "Soul V2 Todo"
tags: [hermes, soul, plan, v2, todo]
created: 2026-12-18
updated: 2026-12-23
status: active
---

# 10 · Todo

> **Index:** [[00_Soul-V2-Plan-Index]]
> **What this is:** the one place to see what is left. The reasoning stays in the linked docs; tick things off here.
> ⚠️ This repo is public. Personal facts are fine since 2026-12-21; credentials and other people's details are not. Money and health figures never go in here (L2).

## 🎯 Now: one week with the new souls

Decided 2026-12-22: the souls fit. Panomete tries them for a week, then we review them together, **about 2026-12-29**.

### Before the week starts

- [x] 2026-12-22: main soul, 19 skills and two slash commands installed. The old soul and the three replaced skills are in `profile-exports/main-before-v2-20261222` of the Hermes folder
- [x] 2026-12-23: five AI-SDLC profiles installed (manager, designer, worker, auditor, operator) with `install_soul.ps1`, per `Hermes-Setup-Install.md` Step 7. Verified: `SOUL.md` identical to the repo, skill and bundle counts match the dry-run, `config check` clean, `SOUL.md.before-v2` kept in each
- [x] 2026-12-23: three life profiles installed (selfhood, praeceptor, artificium) the same way. Verified: `SOUL.md` identical to the repo, skills and slash commands match the dry-run, `config check` has nothing required (all eight), one smoke question each read the routing table and named the right hat
- [x] 2026-12-23: `sanctuarium` installed before the review (Panomete's call). Its soul is written to start with no skills of its own. `SOUL.md` identical, `config check` has nothing required, one trip question read the routing table and named the Trip planner mode
- [ ] `sanctuarium` has no `00_map.md`, so nothing tells it where the housing, moving and fire safety notes are that its soul says it reads first
- [ ] MCP servers for the nine new profiles (`Hermes-Setup-Install.md`, Step 8): none has any yet, give each only what it needs. The photo skills of `artificium` need LightCraft and PhotoCraft, which main doesn't have either
- [x] 2026-12-22: the two lines with old folder names in the live `MEMORY.md` corrected
- [ ] Old skills still live in the main profile and covered by new ones: `hermes-mcp-lazy-ttl-fix`, `grill-with-docs`, `find-skills` (twice), `hermes-desktop-plugins`, `yuanbao`. Remove them?
- [ ] Run the test prompts of each installed soul once ([[05_Rollout-and-Validation]])

### During the week

Write down only what surprises, one line each: what was asked, what came, what was expected.

- [ ] Is the routing table really opened before the first answer? First tries with `main`: yes for a repair and for a money question, no for "only answer, don't start"
- [ ] Is the hat announced, and is it the right one?
- [ ] Which soul talks too much, asks too much, or agrees too easily?
- [ ] Which soul was not used at all?

### Questions for the review

- [ ] `main`: is the card `moving-deleting-backing-up` strict enough, or in the way?
- [ ] `operator`: some reasons in `decisions/` are reconstructed. Right?
- [ ] `worker`: are the three decisions really yours?
- [ ] `manager`: is ❌ in the project registry "not running", and are the three unfinished apps still wanted?
- [ ] `artificium`: is the gear list in `audio-gear` complete? Which place of the campaign vault is right?
- [ ] `praeceptor`: do the items of the money book fit? Set up a backup for the document vault before filling it in
- [ ] `sanctuarium`: do the two modes fit? Which skills does it need? Candidates with a source: renting and moving, settling in (both in `interview-preparation`), fire safety at home (NOTE 10 in `oralita_md`)
- [ ] `selfhood`: does one voice work for training, health and lessons (L3)?
- [ ] `designer` and `praeceptor` share the sign 🧭

## Next

- [x] **Phase 0** D6 and D7 decided
- [ ] **Phase 0** Run the Hermes setup tests ([[07_Hermes-Fit]], "Add to the rollout")
- [x] **Phase 1 and 2** Knowledge base, templates, checkers, `soul-creator`, all skill packs
- [ ] **Phase 3** Pre-flight script, `check` only ([[12_Pre-Flight-Script]]). Include the comparison of skills in the profile with this repo

## Later

- [x] **Phase 5** Finance skill (`money-roadmap`) and health skills
- [ ] **Phase 6** Pre-flight script, `install` ([[12_Pre-Flight-Script]])
- [x] **Phase 7** `soul-collection/` and `workflow/` removed 2026-12-22. What is left of it: "After removing v1" in [[05_Rollout-and-Validation]]
- [ ] Move the home-lab notes into `operator/facts/` (K4)
- [ ] Write the staleness script (K2). The link check exists: `check_kb.py`
- [ ] Choose the knowledge sources for the life souls (K5)

### Life souls (after the AI-SDLC fleet)

Decide first:

- [x] **L1** (figures only under the money hat) How Praeceptor keeps money figures out of Work and People sessions ([[03_Life-Style-V2]])
- [x] **L2** (blank templates here, filled copies in the private document vault, created if missing) Where the money profile and **the health book** live, now that the knowledge base is public (P1 in [[12_Pre-Flight-Script]])
- [x] **L3** One Selfhood voice: shared values in the soul, tone in the hats (112 lines). To confirm in the review
- [x] **L4** "Don't just agree": done in Selfhood and Praeceptor
- [ ] **L5** Which new hats are needed: fill in the table in NOTE 16 §7 first (`~/knowledge_base/oralita_md/personal/note/NOTE_16_domains-of-living.md`)

The souls themselves are in the trial week above.

- [ ] Confirm the handoff table in [[03_Life-Style-V2]]

## Housekeeping

- [x] 2026-12-22: **Fiber checklist.** `swe-knowledge/checklist/api-checklist/fiber-v3-api.md` corrected for Fiber v3, examples compiled.
- [ ] **React test setup.** `react-vite-spa` was last run with Vite 7 and MSW 2. Try it with Vite 8, Vitest 5 and MSW 3 in the next project.

- [ ] **Design library script.** `build_harness.py` needs `var_ids.json` from the deleted `ui-ux` profile. Details in `agent-knowledge-base/designer/facts/design-tools.md`.

Found while writing this list, 2026-12-18.

- [x] **Money soul and git.** Settled 2026-12-22: the v1 soul is replaced, and the guide no longer says it is gitignored.
- [ ] **Old finance templates.** `oralita_md/templates/finance/` is public. Income is masked in the text but not inside some formulas. Clean them, or replace them by a link to the money book.
- [ ] **Mark the fresh clone as done.** Nine repos are real clones under `~/knowledge_base` since 2026-12-14, but [[09_Knowledge-Base-Folder]] (phase 4) and the index still say "to do".
- [ ] **Check the hand-copied files.** A search of F: and the home folder, six levels deep, did not find these items from doc 09: `oralita_health`, `panomete-tech`, and `MIGRATION_PLAN.md` from `occupation-knowledge`. Confirm they were moved or removed on purpose.
- [ ] **`psychology_book` and `sre-knowledge`** turned up only in the 2026-09-17 backup. Restore them, or let them go.
- [ ] **Finish moving out of F:.** `bg3_adventure_memo`, `oralita_plan_overview`, and `panomete_platform` are still in `F:\obsidian_note`.
- [ ] **`Sahachan_Document`** (50 files) has no git repo, so it has no backup on GitHub.
- [x] **`oralita_md` is public too.** The operator's files say so. Only the old example still calls it private.
- [ ] **Backup schedule: the notes disagree.** `backup-automation.md` says it was installed in July; later audits found no cron job. The commands that settle it are in `agent-knowledge-base/operator/facts/backups.md`.

## Done

- [x] 2026-12-22: **v1 is out.** The last skills merged: eight for Hermes itself (`soul-creator` is new), six for vaults, one for document templates, one for PDF. `soul-collection/` and `workflow/` removed, setup guide rewritten for v2
- [x] 2026-12-22: each soul is called by its role (Auditor, Designer, …), no separate name any more. Only the main soul keeps its own, OraMesLita
- [x] 2026-12-22: `main` soul drafted, with map, routing, fleet registry and a card for files. All ten v2 souls exist as drafts now. 170 of 171 old trigger phrases found in the registry, the last one is worded differently
- [x] 2026-12-22: **skill routing moved** from the nine souls to `agent-knowledge-base/<soul>/01_skill-routing.md` (106 rows, unchanged apart from two hat names of the operator written out). `session-protocol` opens it at the start; the checker compares it with souls and skills
- [x] 2026-12-22: `sanctuarium` soul drafted. All nine v2 profile souls exist as drafts now
- [x] 2026-12-22: praeceptor fleet drafted (soul, 2 hats, 7 pack skills, 7 bundles, money book as a spreadsheet, knowledge base, `life-vault` card). The last two v1 life souls and the merged skills removed after a line-by-line check
- [x] 2026-12-22: artificium fleet drafted (soul, 3 hats, 9 pack skills and the shared phone skill, 7 bundles, knowledge base). The v1 `photo-artisan`, `audiophile` and `journey-writer` souls and the merged skill removed after a line-by-line check
- [x] 2026-12-22: selfhood fleet drafted (soul, 5 hats, 20 pack skills, 8 bundles, knowledge base). The v1 `gym`, `health-guide`, `educator`, `book-summarizer` and `deck` souls and the merged skills removed after a line-by-line check
- [x] 2026-12-22: worker fleet drafted (soul, 4 hats, 12 pack skills, `web-research`, 7 bundles, knowledge base). The v1 `full-stack`, `data-engineer` and `llmops` souls and the merged skills removed after a line-by-line check. **All five AI-SDLC fleets are drafted**
- [x] 2026-12-21: auditor fleet drafted (soul, 5 hats, 13 pack skills, 8 bundles, knowledge base). The v1 `qa-engineer` and `security-engineer` souls and the merged skills removed after a line-by-line check
- [x] 2026-12-21: manager fleet drafted (soul, 2 hats, 5 pack skills, 6 bundles, knowledge base). The v1 `product-owner` soul removed after a line-by-line check; its other skills wait for `worker`, `auditor` and the vault pack
- [x] 2026-12-21: designer fleet drafted (soul, 3 hats, 9 pack skills, `grill-me`, 5 bundles, knowledge base). `ui-ux` joined it (D2). Old skills moved or merged, the v1 `ui-ux` soul removed
- [x] 2026-12-21: operator cleanup. Old homelab, DevOps and PC skills and the v1 `devops` soul removed after a line-by-line check; three other skills moved to `hermes-admin` and `vault`. New procedure: move, don't copy (D9)
- [x] 2026-12-21: operator fleet drafted (soul, 4 hats, 13 pack skills, the shared session skill, 5 bundles, knowledge base), both checkers pass
- [x] 2026-12-21: AI-SDLC first (D8), knowledge base inside this repo (K1), v1 folders deleted at the end (D9)
- [x] 2026-12-18: four life souls decided and named (D3, D4), plan docs updated
- [x] 2026-12-16: domains of living mapped (NOTE 16)
- [x] 2026-12-14: every path rewritten to `~/knowledge_base`, repos cloned onto C:
