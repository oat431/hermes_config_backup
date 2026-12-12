---
title: "Knowledge Base Folder"
tags: [hermes, plan, v2, knowledge-base, migration, vault-layout]
created: 2026-12-12
status: draft
---

# 09 · Step zero: move the knowledge repos under `knowledge_base/`

> **Index:** [[00_Soul-V2-Plan-Index]] · **Related:** [[08_Agent-Knowledge-Base]] (Paths, Setup runbook)
> **Why first:** every pointer written after this move uses the new layout, so doing it before the agent knowledge base and v2 avoids rewriting pointers twice.

## Target layout

```text
F:/obsidian_note/
├── knowledge_base/                        ← VAULTS_ROOT (one root for all knowledge)
│   ├── oralita-agent-knowledge-base/      ← AGENT_KB_ROOT (new, private)
│   ├── swe-knowledge/
│   ├── occupation-knowledge/
│   ├── general-knowledge/
│   ├── cs-knowledge/
│   ├── ai-knowledge/
│   └── …                                  ← every knowledge repo cloned here
├── hermes_config_backup/                  ← config, stays at the root
├── oralita_md/                            ← temporary notebook, stays (K4: home-lab moves into the agent KB)
└── … personal / project folders           ← stay
```

This fits [[08_Agent-Knowledge-Base]] exactly: `VAULTS_ROOT` defaults to the parent of the agent knowledge base, which is now `knowledge_base/`. A new machine needs `mkdir knowledge_base`, then clones into it. The Setup runbook's step 1 becomes "your vaults folder = `<root>/knowledge_base`".

**Rule that follows:** the agent knowledge base only points **inside** `knowledge_base/`. Anything it needs from outside (e.g. home-lab notes in `oralita_md`) moves in first.

## Before the move: remove `swe-knowledge/career-path/`

The career paths already live in `occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/` (copied 2026-12-03: 1,053 notes → 1,055; the old `00_Career_Path_Overview.md` became `00_overview` / `00_guide` / `00_path`). The removal is already planned in **`occupation-knowledge/MIGRATION_PLAN.md`**, Phases 2b and 3. That file stays the authoritative checklist; this section only fixes the **order** and the **v2 view**.

**Order:** finish the career-path removal **before** the `knowledge_base/` move. `swe-knowledge` shrinks from 1,865 to about 810 notes, and nothing has to be junctioned or rewritten twice.

**What still points at `swe-knowledge/career-path` (scan of 2026-12-13):**

| Where | Count | Covered by |
|---|---|---|
| `swe-knowledge` notes outside `career-path` | 8 links in 5 notes | MIGRATION_PLAN Phase 3 (listed in its `HANDOFF.md`) |
| Other vaults | `interview-preparation` 6 files, `oralita_md` 5, `occupation-knowledge` 3 | Not in MIGRATION_PLAN yet: add to Phase 3 |
| `hermes_config_backup` | 33 full paths + ~80 relative `career-path\` rows under a `swe-knowledge` heading (v1 souls, skills) | MIGRATION_PLAN Phase 2b |
| Live Hermes | 9 `SOUL.md`, 25 skill files | MIGRATION_PLAN Phase 2b (SOUL files only after you approve the diff) |
| v2 plan docs | updated 2026-12-13 to the new location | Done |

**v1 decision (C1, open).** Nobody depends on these vaults seriously yet, so v1 pointers may simply break. Two ways:

| Option | Effect | Cost |
|---|---|---|
| A. Delete, accept breakage | v1 souls and skills that read the career path get "not found" and answer from general knowledge | None now; v1 is being replaced anyway |
| B. Delete, then a junction `swe-knowledge/career-path` → the new `software_engineer/` folder | Old paths keep resolving (same folder layout; only the overview file is renamed) | One command; remove it with the other junctions. Must be re-pointed if `occupation-knowledge` itself moves into `knowledge_base/` |

Proposal: **A** for `hermes_config_backup` (rewrite its paths in Phase 2b, since v2 is written fresh anyway) and **B** only if a v1 profile you use daily (e.g. `devops`) starts failing.

## Which folders move (M1, your call)

| Folder | Git repo | Notes | Proposal |
|---|---|---|---|
| `swe-knowledge` | ✅ | 1,865 (≈810 after the career-path removal) | Move |
| `occupation-knowledge` | ✅ | 1,170 | Move (already holds the career paths) |
| `general-knowledge` | ✅ | 797 | Move |
| `cs-knowledge` | ✅ | 124 | Move |
| `ai-knowledge` | ✅ | 34 | Move |
| `document_template` | ✅ | 447 | Move? Templates are reference knowledge, and the roles vault lives here |
| `interview-preparation` | ✅ | 98 | Move? Learning material, but also personal prep |
| `psychology_book` | — | 12 | Move? Not a git repo yet |
| `sre-knowledge` | — | 2 | Move, or merge into `swe-knowledge` |
| `algorithmic-foundations` | — | 0 | Move or delete (empty) |
| `hermes_config_backup` | ✅ | — | **Stay** (config, not knowledge) |
| `oralita_md` | ✅ | 395 | **Stay** (temporary notebook) |
| `bg3_adventure_memo`, `oralita_health`, `oralita_plan_overview`, `Sahachan_Document`, `panomete-tech`, `panomete_platform` | mixed | — | **Stay** (personal or project) |

## Impact (scan of 2026-12-12)

Hardcoded `F:\obsidian_note\…` paths that would break:

| Where | Count | Affected by the move? |
|---|---|---|
| `hermes_config_backup` (souls, skills, docs) | 282 occurrences | Partly: `swe-knowledge` 101, `general-knowledge` 44, `document_template` 24, `interview-preparation` 7, `occupation-knowledge` 5, `cs-knowledge` 1 (≈180 if all move). `oralita_md` 63 and `hermes_config_backup` 18 stay valid |
| Live Hermes souls (`SOUL.md`) | 16 files, ~76 occurrences | Yes, where they point at moved vaults |
| Live Hermes skills | main 24 files / 43 · profiles 295 files / 474 | Yes. Profiles hold copies, so the same reference repeats |
| Hermes memories | 30 files mention the vault root | Possibly (old paths in remembered facts) |
| Hermes `config.yaml` (MCP roots) | 22 × `F:\obsidian_note` | **No**: the root is unchanged, and `knowledge_base/` sits inside it |
| Global `CLAUDE.md` | 1 (vault conventions apply under `F:\obsidian_note\`) | **No** |
| Obsidian vault list | one entry per vault | Yes: reopen each moved vault from its new path |

## Approach: move + junction, then fix at leisure

Rewriting ~600 references before anything works again is the risky way. Instead:

1. **Move** each repo into `knowledge_base/`.
2. **Leave a directory junction** at the old path pointing to the new one. Every old reference (v1 souls, skills, memories) keeps working on day one.
3. **Write all new things against the new layout** (agent knowledge base, v2 souls and skills).
4. **Fix old references gradually.** The `hermes_config_backup` copy first (it's the source of truth), then re-sync live skills. v1 `SOUL.md` files need your OK to edit; they can simply ride on the junctions until v1 is retired.
5. **Remove the junctions** when a scan finds zero old paths, or when v1 is retired.

> A junction is Windows' folder link (`mklink /J`). Git, Obsidian and Hermes see a normal folder. On Linux the same idea is a symlink.

### Junction caveats

- **Search tools see everything twice** (Everything / `everyfile`, recursive grep from the root): once under the old path, once under `knowledge_base/`. Expect duplicate hits until the junctions are removed.
- **Backups may follow junctions** and copy a repo twice. Check any rclone / OneDrive job that covers `F:\obsidian_note`.
- **Open each vault from its new path** in Obsidian, not through the junction, so plugin state (Obsidian Git) belongs to the real folder.

## Steps

0. **Finish the career-path removal** (section above, MIGRATION_PLAN Phases 2b–3).
1. **Decide M1** (table above).
2. **Clean state:** in every repo that moves, commit and push, then confirm `git status` is clean.
3. **Close** Obsidian and stop the Hermes gateway (open files block a move on Windows).
4. **Move and link.** For each repo, in PowerShell:

   ```powershell
   New-Item -ItemType Directory -Path F:\obsidian_note\knowledge_base -Force
   Move-Item F:\obsidian_note\swe-knowledge F:\obsidian_note\knowledge_base\swe-knowledge
   New-Item -ItemType Junction -Path F:\obsidian_note\swe-knowledge -Target F:\obsidian_note\knowledge_base\swe-knowledge
   ```

   The first line creates `knowledge_base/` once. The second moves the repo. The third leaves a junction at the old path so old references still resolve.
5. **Verify** each moved repo: `git -C F:\obsidian_note\knowledge_base\<repo> status` is clean and `remote -v` is unchanged.
6. **Reopen** each moved vault in Obsidian from `knowledge_base\<repo>`.
7. **Smoke test:** start the gateway; in a v1 profile, ask something that reads a moved vault (e.g. a v1 soul's `swe-knowledge` BOK table). It should work through the junction.
8. **Fix references in `hermes_config_backup`** (source of truth), commit, then re-sync live skills as in `Hermes-Setup-Install.md`.
9. **Remove junctions** later, per repo, once the old-path scan for that repo is zero:

   ```powershell
   cmd /c rmdir F:\obsidian_note\swe-knowledge
   ```

   `rmdir` **without `/s`** removes only the junction, never the target. ⚠️ Don't use `Remove-Item -Recurse` or `rmdir /s` on a junction: Windows PowerShell 5.1 can follow it and delete the real repo's contents.

### Rollback

Remove the junction, then move the folder back. Git history and remotes are untouched by either step.

## Decisions

| # | Question | Status |
|---|---|---|
| M1 | Which folders move (table above) | Open |
| M2 | Keep junctions until v1 is retired, or fix every reference now | Proposal: keep junctions; fix `hermes_config_backup` first |
| M3 | Folder name `knowledge_base` (underscore) | ✅ Your choice; repos inside keep their own names |
| C1 | Career-path removal: accept v1 breakage (A) or junction to the new folder (B) | Proposal: A, B only if a daily v1 profile fails |
