---
name: vault-reorganising
description: "Use when notes or vault folders are moved, renamed, merged, split or tagged, a folder becomes its own repository, or broken links need repair."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [obsidian, vault, rename, move, links, tags]
    related_skills: [vault-audit, vault-building, note-cleanup]
---

# Vault Reorganising

Move, rename, split and tag without breaking what points there.

**Core idea:** moving a note is easy. The work is in everything that refers to it.

## When to Use

- Folders are regrouped, renamed or merged; a folder becomes its own repository
- "Fix the broken links", links broke after a move
- One big note becomes several: `references/splitting-notes.md`
- Tags for many notes

Only a review → `vault-audit`. Wording and punctuation → `note-cleanup`.

## 1. Look first

```bash
git -C "<vault>" status --short          # did the user already start moving things?
git -C "<vault>" log -1 -- "<folder>"    # is there a commit to go back to?
python <vault-audit>/scripts/check_links.py "<vault>" --collisions > before.txt
```

`<vault-audit>` is the folder of that skill. No commit for this folder? Copy it to a dated place **outside** the vault: a copy inside doubles every name.

List what refers to the things that will change:

- links and frontmatter in **all** vaults, not only this one
- paths in scripts, `README.md`, `CLAUDE.md`, `AGENTS.md`
- Hermes: skills and the agent knowledge base. Report those. `SOUL.md` and configuration change only with a clear yes

What counts as a reference and what must stay: `references/reference-type-classification.md`.

## 2. Propose

Old path, new path, reason, number of links affected. Offer a light version too. Name folders for what they hold (guides, reference), not for a level (basic, advanced): levels keep changing.

Wait for the yes. Publishing or hiding private notes is a separate question.

## 3. Move

1. `git mv` for files Git knows, a plain move for the rest. Move first, edit second.
2. Moving alone doesn't break links by name. **Renaming does**, also links from the note to itself.
3. A note that mostly points into the old vault stays there. What it describes can move.
4. The whole order for a big job, and how to stop publishing a note but keep it: `references/reorg-playbook.md`.

## 4. Repair links

Group the broken ones by target. Sixty decisions usually fix hundreds of links.

```bash
python <vault-audit>/scripts/check_links.py "<vault>" --map map.json           # look
python <vault-audit>/scripts/check_links.py "<vault>" --map map.json --write   # do it
```

The map is `{"old target": "new target"}`. The shown text and `#headings` stay. The tool refuses to touch a link that still works.

- Choose by **content**, not by a similar name or number. Usual patterns: `references/naming-drift-playbook.md`.
- Two notes with the same name need the full path in the link.
- Links to notes that are only planned stay. **Never turn them into bold text and never write a note only to make a link work.**
- Another vault: write the path or web address.
- Moving notes **into** another vault: take out the single files first, then move the rest of the folder. Count the notes on both sides before and after. The same subject in two vaults can be on purpose, one short and one deep: ask which one leads.

## 5. Tags

```bash
python scripts/tag_notes.py "<vault>" rules.json            # look
python scripts/tag_notes.py "<vault>" rules.json --write    # do it
```

Rules go by whole folder names, so `Graph` doesn't hit `GraphQL`. One tag for the vault, one or two for the subject, `overview` for overviews. Existing tags stay unless a rule removes them. Daily and personal notes are left out unless the user names them.

## 6. Check

- [ ] `check_links.py` again: **no new** broken or ambiguous links compared with `before.txt`
- [ ] A search for the old name in all vaults; each hit is changed or on purpose
- [ ] `git status` shows renames, not deleted and new files; nothing unplanned
- [ ] Line endings unchanged (`git diff --stat` shows no whole-file changes)
- [ ] Indexes and counts updated
- [ ] Commit or push only when asked. These vaults also save themselves from time to time

## Common Mistakes

| Mistake | Instead |
|---|---|
| Replacing text in all files at once | A map of whole link targets, looked at first |
| Short name replaced before the long one that contains it | Longest first |
| "Fixing" a skill's `name:` because it contains the old folder name | That's a name, not a path |
| Editing `.obsidian/workspace.json` | Obsidian writes it again itself |
| Removing a folder Obsidian holds open | Say so; it goes after a restart |
