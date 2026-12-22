---
name: vault-audit
description: "Use when a vault or notes folder needs a review: is it complete, too thin, outdated, does it cover its body of knowledge, which links are broken."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [obsidian, vault, audit, links, coverage, staleness]
    related_skills: [vault-building, vault-reorganising, document-audit, checklist-audit, web-research]
---

# Vault Audit

Find out what a vault really covers, what's thin, what's outdated and which links fail. Then stop and let the user choose.

**Core idea:** a link that fails doesn't prove a missing note, and a table that says 100% doesn't prove coverage. Look at the files.

## When to Use

- "Check the knowledge note", "is this folder too thin?", "does it cover the curriculum?"
- Broken links after a move or a rename
- "Is this still up to date?": `references/freshness-audit.md`

Documents or templates → `document-audit`. One checklist → `checklist-audit`. Filling the gaps → `vault-building`. Repairing links, moving and renaming → `vault-reorganising`.

## Rules

1. **Read only.** The report comes first, changes after a yes. An audit log goes where the vault keeps them, usually `Audit/knowledge_audit_YYYYMMDD_topic.md`, and only if the user wants one.
2. **Every number comes from a command.**
3. **Leave history alone:** old audits and logs describe the past.

## 1. Can it be measured?

Coverage can be checked when the vault has a list to check against: a body of knowledge, a curriculum, an overview with links. If there's only prose, say so and offer to read by hand.

"What else should a person know?" has no list in the vault. Agree on the yardstick with the user first, and call it your judgement in the report.

Then agree on depth: names and links with a few samples, or every note read.

## 2. Take stock

```bash
find "<vault>" -name '*.md' -not -path '*/.*' | sed 's|/[^/]*$||' | sort | uniq -c     # notes per folder
find "<folder>" -name '*.md' -exec wc -w {} + | sort -n | head -20                      # the shortest ones
```

Compare a note with **its own folder**. A cheat sheet with 100 lines is fine among cheat sheets.

## 3. Links

```bash
python scripts/check_links.py "<vault>"                        # whole vault
python scripts/check_links.py "<vault>" --under "<folder>"     # notes in one folder
python scripts/check_links.py "<vault>" --collisions           # names that are easy to mix up
```

It resolves links the way Obsidian does: exact path, unique end of a path, unique name, same folder. It skips code and changes nothing unless you pass a map with `--write` (see `vault-reorganising`).

Sort each broken target by hand:

| What it is | How to tell | What to do |
|---|---|---|
| Renamed | the content exists under another name | repair |
| Merged | several fine topics live in one larger note | point them there |
| Planned | the overview lists it as not started | leave it |
| Other vault | names a folder that isn't here | leave it, report |
| Missing | nobody wrote it | gap |

**Open the real folder before calling anything missing.** In one audit 363 links looked broken; most of the notes only had a new name.

## 4. Content

Read three to five notes across the folders. Ask: does it answer its title, are there sources, examples and links, does it fit its level? Compare with the source the vault names, and with the user's daily work: containers, certificates, Linux and networks matter here even if a textbook skips them.

Good notes can sit behind bad links, and the other way round. Give two verdicts.

## 5. Report

1. The result in one sentence
2. Table: folder, notes, words, verdict (✅ solid, 🟡 thin, 🔴 hole)
3. Gaps by importance, each with the place that proves it
4. Links: renamed, merged, planned, missing
5. **What not to touch,** and why
6. Steps in order: holes, then depth, then polish

Then ask which part to do.

`references/delegation-brief-template.md` is the brief for helpers who write the missing notes.

## Common Mistakes

| Mistake | Instead |
|---|---|
| "Missing" because a link failed | Look in the folder |
| One minimum length for all folders | Compare with the neighbours |
| Counting a folder outside the agreed list as a gap | Name it, don't score it |
| Fixing on the way | Report, then ask |
| Links that match after removing the number treated as the same note | `17_Probability` and `19_Probability` can both be right |
