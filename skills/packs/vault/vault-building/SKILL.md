---
name: vault-building
description: "Use when an Obsidian vault or folder has an overview but missing or thin notes: fill the gap, complete this vault, add topics, set up folders from a body of knowledge, make a launch checklist."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [obsidian, vault, notes, knowledge-base]
    related_skills: [vault-audit, note-authoring, mermaid-check, curriculum-vault-authoring, technical-book-summaries]
---

# Vault Building

Fill a vault from its own map, in its own style, without writing the same thing twice.

**Core idea:** the overview says what should exist, the neighbours say how it should look, and the user says yes before anything is written.

## When to Use

- The overview links to notes that don't exist, or topic notes are only bullet points
- "Fill the gap", "complete this vault", "add more topics"
- A finished body of knowledge needs folders and trackers: `references/scaffold-from-baseline.md`
- A long reference checklist needs a short version to tick: `references/launch-checklists.md`

A school curriculum → `curriculum-vault-authoring`. A book → `technical-book-summaries`. A career path → `career-path-overlay-authoring`. One note → `note-authoring`. Only a review → `vault-audit`.

## 1. Look

1. Read the overview, then list the real files. Which links have no note? Which notes have no link?
2. Read two or three finished notes **from different folders**. Note the frontmatter, headings, tables, code language, where links go, how sources look.
3. Search the sibling vaults for the topic. If it's covered in depth there, write a short practical note here at most, and point to the deep one.

`references/note-formats.md` has the formats known so far. The files in the folder win over it.

## 2. Show the gap, then wait

| Topic | In the overview? | Note? | Plan |
|---|---|---|---|
| Hash tables | yes | bullets only | extend |
| Tries | no | no | new note |
| CORS | no | mentioned in REST | add to REST |

- **New note:** a topic of its own, or a broad field with several parts
- **Add to an existing note:** two or three small points
- **Leave out:** covered elsewhere, or too special for this folder. Say so
- Look for both kinds of gap: **what to know** (databases, networks) and **how to work** (Git, reviews, releases)

For a whole vault, go folder by folder and give the full table at the end. Nothing is written before the yes.

## 3. Structure

- Notes sit **flat** in their folder. Never `Topic/Topic.md`.
- Under 10 notes: no folders. Up to 25: folders with numbers. More: also an overview per folder.
- Numbers show the **reading order**: basics before what builds on them, tools and troubleshooting last.
- A topic that splits into many (twelve tenses, twenty-two patterns) becomes a folder with an overview and `05.1`, `05.2`, …
- More than eight top folders is too many.
- No `:` in file names. Windows doesn't allow it.
- The heading in the note matches its file name.

## 4. Write

- Follow `note-authoring` for each note and the neighbours for the form.
- **Finish what was agreed.** Three notes of twelve is not a filled vault.
- Sources that were really read, or none. Never an invented book, link or picture address.
- Four or more notes and the user agreed to helpers: `references/delegating-batches.md`.

## 5. Connect

- Every new note is linked **from** its overview, with one line on what it answers.
- Update the main index too. Counts come from the file system, after the last note is written.
- Another vault can't be reached with `[[ ]]`: write its path or web address.
- Replacing an old stub: move what is only there (own projects, server details) into the new note first, check it, then ask before deleting the stub.

## 6. Check

```bash
python <vault-audit>/scripts/check_links.py "<vault>" --under "<folder>"
python <mermaid-check>/scripts/mermaid_check.py "<folder>"
```

`<vault-audit>` and `<mermaid-check>` are the folders of those skills.

- [ ] Every agreed note exists and says something the overview doesn't
- [ ] No new broken links. Older ones are reported, not quietly fixed
- [ ] Diagrams render: `mermaid-check`
- [ ] `git status` shows only the planned files
- [ ] Two or three notes were read in full, whoever wrote them

## Common Mistakes

| Mistake | Instead |
|---|---|
| Writing before showing the gap | Table first |
| One general template everywhere | Copy the neighbours |
| Padding to reach a size | Length follows the content |
| Removing old text drawings before the diagram works | Diagram first, look at it, then ask |
| A picture of a memory layout turned into a flowchart | Where position carries the meaning, keep the text drawing |
