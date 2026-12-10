---
name: hermes-soul-maintenance
description: Use when editing SOUL.md or relocating paths souls cite.
version: 1.0.0
author: Panomete / Mentor (career-coach profile)
license: Unlicense
metadata:
  hermes:
    tags: [soul, profile, config, migration, references]
    related_skills: [career-coaching, obsidian, hermes-desktop-plugins]
---

# Hermes SOUL & Profile Reference Maintenance

Two recurring jobs belong here: (a) editing `SOUL.md` / profile configs safely, and (b) relocating the vault paths that souls and skills cite when a knowledge base moves. Both are identity-bearing, approval-gated work.

## When to Use

- The user asks to edit a `SOUL.md`, `config.yaml`, or `profile.yaml`, or asks what such an edit would affect.
- A knowledge vault moved or was reorganized and souls, skills, or memories still cite the old location.
- You are asked to review, diff, or approve changes to soul-collection files.

## Hard gates (every edit, no exceptions)

- Never modify a `SOUL.md` or a Hermes profile config (`config.yaml`, `profile.yaml`) without first showing exact file-level diffs and receiving explicit approval. "Show me the diffs" or "adjust them first" is a request for review, not approval — hold the change until the user names the edit or says apply.
- Present SOUL diffs file by file. The same edit usually applies to two copies — the live profile SOUL and the soul-collection backup — and the two often differ only in line endings (CRLF vs LF); say so, show the hunks once, and preserve each file's own endings on write.
- Skill reference files under a profile's `skills/` may be patched without approval UNLESS the user has placed a hold on that specific edit. A pending, user-frozen diff is not superseded by a later general instruction to update skills.

## Relocation workflow (a vault moved; agent references must follow)

1. Verify current state before reporting it: read the migration plan/handoff, then check `git log` / `git status` in the vault. Plan docs go stale and can describe work that is already committed; report the verified state, not the document's.
2. Inventory references with the `search_files` tool (content mode, one call per root) for the old path tokens across the soul collection (`F:\obsidian_note\hermes_config_backup\soul-collection`), the live profile home (`%LOCALAPPDATA%\hermes\profiles\<profile>`), and shared skills (`%LOCALAPPDATA%\hermes\skills`). Classify each hit: SOUL files → approval-gated; skill references → `skill_manage` patch; caches and logs → ignore.
3. Scope scans of the hermes home to live config only: `SOUL.md`, `config.yaml`, `profile.yaml`, `profiles/`, `skills/`, `memories/`, `shared/`, `cron/`, `hooks/`. Skip `sessions/`, `logs/`, `checkpoints/`, `backups/`, `cache*/`, `state*`, `*.db` — a broad grep matches caches and backups and inflates counts with files nothing reads.
4. Verify the destination before writing any path: run the vault's own checks (its migration tooling) and confirm the documented broken-link baseline still holds. Never write into a soul a path you have not seen resolve on disk.
5. Draft the change as an old→new path table plus unified hunks, show it, and wait for approval (hard gates above).
6. After applying: run the soul path verifier (`hermes-profile-setup` skill, `scripts/verify_soul_refs.py`) and update memory entries that carry old paths.

## Impact of a SOUL edit

See `references/soul-edit-impact.md` for the verified semantics. Short version: continuing sessions replay their stored system prompt verbatim, so an edit reaches only new sessions (or the next turn after `hermes sessions refresh-prompts`); edits are profile-scoped; Hermes never overwrites an existing `SOUL.md` and the curator never touches it.

## Pitfalls

- Treat "what does this edit affect?" as an analysis request only — a question about impact is not approval to proceed with a pending edit. Answer, then stop.
- Ground impact answers in the installed source at `%LOCALAPPDATA%\hermes\hermes-agent` (`agent/prompt_refresh.py`, `prompt_builder.py`'s `load_soul_md`, `agent/curator.py`), not in docs or memory — prompt caching and loading behavior is exactly what changes between releases.
- Never normalize, re-case, or "repair" path literals when drafting diffs — a rewritten token that no longer matches disk is a silent broken reference.
- When the same edit lands on both the live SOUL and the soul-collection copy, diff the two first: if they differ only in line endings, the content edit is identical and only the write tool's line-ending handling differs.
