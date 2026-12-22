---
name: curriculum-vault-authoring
description: "Use when a school curriculum or knowledge framework is mapped into a vault, or its topic notes are filled, checked or realigned. Official documents decide scope and grade, never memory."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [curriculum, thai-education, body-of-knowledge, obsidian, standards]
    related_skills: [educational-content-authoring, technical-book-summaries, career-path-overlay-authoring, web-research]
---

# Curriculum Vault Authoring

Turn a curriculum or a professional framework into overviews, topic notes and trackers. The question behind most of these notes is a parent's: "what does my child learn this year?" A topic in the wrong grade answers it wrongly, however good the note is.

## The rule that matters most

**Scope and grade come from the official document.** Two audits of one vault found that most of the sampled grade tables were wrong, because they had been written from general knowledge. So:

1. Look for the vault's own standards map first. If it exists, it is the yardstick.
2. If it does not, get the official indicators and build the map before any note.
3. Each note names the indicators it covers in `standards:`.
4. A topic without an indicator is allowed as enrichment, and is labelled as that.

Where the documents are, how codes are read: `references/official-sources.md`.

## 0. Agree

Level and subjects; which document counts; who reads it (parent, student, teacher, self-study); overview only or topic notes too. For a wide question such as "what should I add?", look up the facts first and then ask in rounds, as `grill-me` does.

## 1. Look at the vault

- A spec at the vault root or in a plan folder decides the format. Read it before any note.
- Existing folders: numbering per folder or through the whole subject, names, language. **Fix the numbering before the first file**; renaming later breaks links.
- What exists is linked, not written again.

## 2. Choose the shape

| Curriculum | Structure |
|---|---|
| **Spiral:** the same ideas return, deeper each time (ป.1–ม.3; Thai and social studies through ม.6) | By concept. One note shows all grades in one table |
| **Linear:** each year has other topics (ม.4–ม.6 science and mathematics) | By subject, then in order of year |
| **Professional framework** | By knowledge area. `references/frameworks.md` |

Splitting a spiral subject by grade gives sixty overlapping files instead of twenty clear ones.

**Two places.** Overviews and maps live in `body-of-knowledge/`. The notes themselves live in the subject's content folder. Topic notes never go into `body-of-knowledge/`.

**Not a ninth subject.** กิจกรรมพัฒนาผู้เรียน (guidance, scouts and clubs, public service) stands beside the eight learning areas. What a single school does is an example, not the national rule.

## 3. Overview first

Template: `templates/overview.md`. One per subject, plus a top index. Official structure, topics with links, grades or years, prerequisites, a Mermaid map, reading paths, sources. If the header says 19 topics, 19 are listed.

Show it and get a yes before filling topics.

## 4. Topic notes

Formats by subject: `references/note-formats.md`.

| Subject | Language |
|---|---|
| ภาษาไทย | Thai throughout |
| English | English throughout |
| All others | English prose, Thai terms in brackets: "nucleus (นิวเคลียส)" |

- All subjects use the same academic format, arts and careers included. No "what you can do at home" columns.
- Many notes: a build spec with a checked link list, six to eight notes per writer, as in `educational-content-authoring`. The spec moves to `Audit/` afterwards.
- Continuing somebody else's work, or raising short notes to the standard: `references/continue-and-upgrade.md`.

## 5. Check

```bash
python scripts/check_vault_notes.py --vault "<vault>" --scan "<folder>" [--scan "<overview.md>"]
```

It finds links that do not resolve, missing frontmatter, open fences, old `graph` diagrams, doubled backslashes in formulas, foreign letters inside Thai words, the broken form of ความ, and leftovers such as "corrected below". If the subject has its own checker (science has one in its plan folder), run that too.

Then by hand:

- [ ] Every indicator sits in its own grade row
- [ ] Facts, formulas and worked examples are right, in at least one note per writer
- [ ] Notes that were renamed or moved are linked by their new name

## 6. Close all the places

A finished subject shows up in several: tracker of the content folder, subject overview (rows and status line), top index (summary and build table), and any audit that raised the gap. Update all in one go, from a count of files and not from memory.

## Mistakes seen before

- Thai prose written first and converted to English afterwards.
- A note that is long and still fails, because the spec asks for a named source.
- An inferred order of topics presented as the national order.
- Links with folder prefixes that break when folders move. The bare file name resolves, if it is unique.
- `00_overview` linked without its folder, when twenty files have that name.
- A search service that limits requests, called again and again. Two or three good searches, then the official document itself.

## Done when

- [ ] Overview, notes and trackers agree in number and names
- [ ] The script ran, and what it found is fixed or reported
- [ ] The report says what was checked against the official text, and what was not
