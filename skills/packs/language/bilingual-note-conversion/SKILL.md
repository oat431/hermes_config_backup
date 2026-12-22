---
name: bilingual-note-conversion
description: "Use when study notes change their main language, for example Thai prose to English with Thai terms in brackets, and formulas, tables, links and structure must stay exactly as they are."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [bilingual, thai-english, notes, conversion, curriculum]
    related_skills: [educational-content-authoring, curriculum-vault-authoring, thai-translation-pipeline]
---

# Bilingual Note Conversion

A change of language, not a rewrite. The reader should be able to lay both versions side by side. The examples are Thai to English for school subjects; other pairs work the same way.

English to Thai prose is `thai-translation-pipeline`. New notes are `educational-content-authoring`.

## 1. Take the style from a finished note

Read one or two notes of the same family that the user has already approved: title form, headings, how terms appear. **That note is the specification.** Without one, convert a single note and show it first.

Then read every source file completely.

## 2. What changes and what stays

| Stays | Changes |
|---|---|
| Frontmatter values, file names | Prose |
| Formulas, `\ce{…}`, code, diagrams | Headings, with the Thai term in brackets where it helps |
| Link targets and their order | The description beside a link |
| Table columns and rows | Prose in table cells |
| The terminology table Thai, English, symbol | Problem texts and solution steps |
| Grade and course codes: `ม.6 (ว313)` | |
| Quotes and who said them | |

- A term gets its Thai form in brackets the first time: "nucleus (นิวเคลียส)". After that English is enough.
- Three points stay three points. No shortening, no additions, no better order.
- Small remarks like `(ต่อในบทถัดไป)` are translated too.
- **A mistake in the source** is reported, not silently repaired.

Examples for headings, lists, tables and problems: `references/ipst-bilingual-style-guide.md`. A new note in this form: `templates/bilingual-educational-note.md`.

## 3. Convert

Write complete files, not patches. If the vault is under version control and clean, convert in place; otherwise keep a copy outside the vault until the check is done. From about eight notes on, several writers with six to eight files each, every one with the approved note and before-and-after examples.

## 4. Check each file against its source

| Compare | Expected |
|---|---|
| Lines | Within about 10% |
| Headings, table rows, `$$`, `\ce{`, `[[`, code fences | The same number |
| Frontmatter | Identical |
| Source language left over | Only in brackets, the terminology table, codes and quotes |

Then read one early, one middle and one late note next to the source. "No changes needed" from a writer is checked like any other claim.

## Done when

- [ ] Counts match, or the difference is explained
- [ ] The first lines of all notes have the same style
- [ ] Mistakes found in the source are listed for the user
