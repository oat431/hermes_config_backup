---
title: "Knowledge Base Folder"
tags: [hermes, plan, v2, knowledge-base, migration, vault-layout]
created: 2026-12-12
status: in progress
---

# 09 · Step zero: one root at `~/knowledge_base`

> **Index:** [[00_Soul-V2-Plan-Index]] · **Related:** [[08_Agent-Knowledge-Base]] (Paths, Setup runbook)
> **Why first:** every pointer written after this uses the new root, so doing it before the agent knowledge base and v2 avoids rewriting pointers twice.

## Decision (2026-12-14)

Every repo lives under **one root, `~/knowledge_base`**: the knowledge vaults, `hermes_config_backup` and `oralita_md` alike. `~` is the home folder, so the same path works on every machine:

| OS | `~/knowledge_base` is |
|---|---|
| Windows | `C:\Users\<you>\knowledge_base` |
| Linux / macOS | `/home/<you>/knowledge_base` · `/Users/<you>/knowledge_base` |

This replaces the earlier idea of a `knowledge_base/` subfolder inside `F:\obsidian_note` with junctions at the old paths. Files end up on C: (about 150 MB with git history; C: has 156 GB free).

```text
~/knowledge_base/                          ← VAULTS_ROOT
├── swe-knowledge/
├── occupation-knowledge/
├── general-knowledge/
├── cs-knowledge/  ai-knowledge/  document_template/  interview-preparation/
├── hermes_config_backup/                  ← config, souls, skills
│   └── agent-knowledge-base/              ← AGENT_KB_ROOT (new; inside this repo since 2026-12-21)
├── oralita_md/                            ← temporary notebook (K4: home-lab moves into the agent KB)
└── … personal and project folders
```

This fits [[08_Agent-Knowledge-Base]]: `VAULTS_ROOT` is the folder that contains this repo, which is `~/knowledge_base`.

## How to write the path

Notes, souls and skills say `~/knowledge_base/<repo>/…` with forward slashes. Some tools need a different spelling:

| Where the path is used | Write | Why |
|---|---|---|
| Notes, souls, skills (prose, tables, backticks) | `~/knowledge_base/swe-knowledge/…` | Hermes' file tools expand `~` (`tools/file_tools.py`, `file_operations_search.py`) |
| bash, **unquoted** | `~/knowledge_base/…` | bash expands `~` |
| bash, **quoted** (paths with spaces) | `"$HOME/knowledge_base/…"` | bash does **not** expand `~` inside quotes |
| Python code | `os.path.expanduser("~/knowledge_base/…")` | `open()` and `os.walk()` don't expand `~` |
| PowerShell | `~\knowledge_base\…` or `$HOME\knowledge_base\…` | Both work |
| cmd.exe | `%USERPROFILE%\knowledge_base\…` | cmd doesn't know `~` |
| YAML frontmatter, JSON for the MCP filesystem server | `~/knowledge_base/…` | Stored as text; the MCP filesystem server expands `~` |

## Status

| Phase | What | State |
|---|---|---|
| 1. Interim junction | `C:\Users\Admin\knowledge_base` → `F:\obsidian_note`, so the new path works before anything moves | ✅ 2026-12-14 |
| 2. Rewrite repo paths | 175 notes (317 paths) and 15 Python scripts across 11 folders: `F:\obsidian_note\…` → `~/knowledge_base/…` | ✅ 2026-12-14 |
| 3. Live Hermes + backup souls | 400 files: 16 live `SOUL.md`, 19 `config.yaml` (MCP filesystem root), 30 memory files, 319 live skills, 16 `soul-collection/*-soul.md` copies. Backup: `%LOCALAPPDATA%\hermes\backups\kb-paths-20261214-2232\` | ✅ 2026-12-14 (diff approved) |
| 4. Fresh clone onto C: | Replace the junction with real clones (steps below) | ⬜ Panomete, after phase 3 |

Until phase 4, both paths reach the same files: `F:\obsidian_note\swe-knowledge` and `~/knowledge_base/swe-knowledge` are one folder.

### Interim junction caveats

- **Search from `C:\Users\Admin` sees the vaults** through the junction. Everything / `everyfile` may list each note twice (F: and C:) until phase 4.
- **Backups of the home folder may follow the junction** and copy every vault. Check any OneDrive or backup job that covers `C:\Users\Admin`.
- **Keep opening the vaults in Obsidian from `F:\obsidian_note`** until phase 4.

## Before the fresh clone: what would be lost

A delete-and-clone keeps only what is on GitHub. Checked 2026-12-14:

| Folder | Git | Files | Do before phase 4 |
|---|---|---|---|
| `Sahachan_Document` | — | 50 | Make a repo, or copy by hand |
| `panomete_platform` | — | 28 | Make a repo, or copy by hand |
| `psychology_book` | — | 17 | Make a repo, or copy by hand |
| `oralita_health` | — | 8 | Make a repo (private), or copy by hand |
| `oralita_plan_overview` | — | 6 | Make a repo, or copy by hand |
| `panomete-tech` | — | 6 | Make a repo, or copy by hand |
| `sre-knowledge` | — | 2 | Copy, or merge into `swe-knowledge` |
| `algorithmic-foundations` | — | 0 | Delete (empty) |
| Every git repo | ✅ | — | `git status` clean and nothing ahead of `origin` |

**Git-ignored files are not on GitHub either.** Copy these by hand:

| Repo | Ignored on purpose | Files |
|---|---|---|
| `occupation-knowledge` | `HANDOFF.md`, `MIGRATION_PLAN.md`, `.migration/` (local-only migration notes and scripts) | 3 + scripts |
| `oralita_md` | `writing/01_audit/`, `writing/review/`, `writing/short_story/`, one image in `.trash/` | 12 |
| 10 repos | `.obsidian/` (workspace, plugins, Obsidian Git settings) | Per vault: copy `.obsidian/` over, or set the plugins up again |

To list them for any repo: `git -C <repo> ls-files --others --ignored --exclude-standard`.

Also outside the vaults:
- **Claude Code project memory** is keyed by folder path (`C:\Users\Admin\.claude\projects\F--obsidian-note-hermes-config-backup\memory\`). Sessions opened from the new path start with an empty memory: copy that `memory\` folder to the new project's folder.
- **Obsidian's vault list** points at the F: paths. Reopen each vault from its new path.

## Phase 4 steps (fresh clone)

1. **Close** Obsidian and stop the Hermes gateway.
2. **Check** every repo: `git status` clean, `git log @{u}..` empty. Copy or commit the non-git folders (table above).
3. **Remove the interim junction**, which deletes only the link, never `F:\obsidian_note`:

   ```powershell
   cmd /c rmdir C:\Users\Admin\knowledge_base
   ```

   ⚠️ Never `Remove-Item -Recurse` or `rmdir /s` on a junction: Windows PowerShell 5.1 can follow it and delete the real files.
4. **Clone** every repo:

   ```powershell
   New-Item -ItemType Directory -Path ~\knowledge_base
   Set-Location ~\knowledge_base
   git clone https://github.com/oat431/swe-knowledge.git
   ```

   Repeat `git clone` for each repo. Then copy the non-git folders in.
5. **Rename, don't delete,** the old folder: `Rename-Item F:\obsidian_note obsidian_note_old`. Any path still pointing at F: now fails loudly instead of silently reading old files.
6. **Reopen** each vault in Obsidian from `~\knowledge_base\<repo>`. Check Obsidian Git's settings in each.
7. **Smoke test:** start the gateway and ask a v1 profile something that reads a vault (e.g. a soul's `swe-knowledge` BOK table).
8. **Delete `F:\obsidian_note_old`** after a week without problems.

### Rollback

Before step 5: remove the new folder and recreate the junction (`New-Item -ItemType Junction -Path C:\Users\Admin\knowledge_base -Target F:\obsidian_note`). After step 5: rename `obsidian_note_old` back first.

## Done: `swe-knowledge/career-path/` and `general-knowledge/career/` removed (2026-12-14)

The career paths live in `occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/`, the eight career profiles under their lineages. `occupation-knowledge/MIGRATION_PLAN.md` (Phases 2b and 3) stays the authoritative checklist.

- Each old folder holds only a `README.md` that maps old → new.
- 11 inbound links in `swe-knowledge` and 17 references in `interview-preparation` and `oralita_md` now point into `occupation-knowledge`. The link check found no new broken links.
- Still open: `oralita_md/personal/work/` (Phase 3), and the v1 Hermes references (Phase 2b, option A below).

## Decisions

| # | Question | Status |
|---|---|---|
| M1 | Which folders go under the root | ✅ All of them (2026-12-14) |
| M2 | Junctions at the old paths, or rewrite now | ✅ Rewrite now; one interim junction for the root only |
| M3 | Folder name `knowledge_base` (underscore) | ✅ Your choice; repos inside keep their own names |
| M4 | Where the root lives | ✅ `~/knowledge_base` on C:, by fresh clone |
| C1 | Career-path removal: accept v1 breakage (A) or junction to the new folder (B) | ✅ A: removed; v1 references get rewritten in phase 3 |
