---
name: thai-translation-pipeline
description: "Use when English text of more than a paragraph becomes Thai, or existing Thai notes need refining across files. Fixes tone and terms first, tries one file, then does the rest and audits."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [thai, translation, audit, obsidian]
    related_skills: [kien-thai, kode-thai, doc-localization, bilingual-note-conversion]
---

# Thai Translation Pipeline

Thai that reads as if a Thai writer wrote it, across many files. `kien-thai` holds the rules of style, `kode-thai` the loop of checking and fixing. This skill holds the work around them: size, decisions, trial, consistency. Both come from another author and are updated there: **never change their files** to make a text pass. Local rules live here.

Not for single words, interface labels, chat, or Thai to English.

| Job | Route |
|---|---|
| Translate a book note, a document, a set of notes | Below |
| Improve Thai that exists | "Refining", further down |
| A team document in two languages | `doc-localization` |
| Thai notes to English with Thai terms | `bilingual-note-conversion` |

## 1. Size

`kien-thai` with its eight references is large, around 43,000 tokens when last measured, and each check loads it again. So the unit is **two or three files per pass**, not the whole set. Tell the user the number of files and passes before starting.

## 2. Five decisions before drafting

Ask in one go, with these defaults:

| Decision | Default |
|---|---|
| Tone | Academic for books and essays, explainer for documents and lessons. No ครับ/ค่ะ in the text |
| Quotes | English kept, Thai meaning below it |
| Place | A sister folder `<Source>_TH/`, same file names, links with the full path and a Thai label |
| Terms | Two groups: the author's own coinages stay English, settled words are Thai. `references/term-policy.md` |
| Start | One file, the user reads it, then the rest |

Never touched: frontmatter tags, source lines, page numbers, code, diagrams, formulas.

## 3. One file first

Draft it, run `kode-thai` until a full pass finds nothing, and show the file with the decisions the user may want to change. **The rest waits for a yes.**

## 4. The rest

Two or three files per writer, as many at once as `hermes config get delegation.max_concurrent_children` allows. Each gets full paths, all five decisions, the term table, and the instruction to load `kien-thai` completely. Writers cannot ask questions, so an open decision is wrong in every file.

Links with a path start at the vault root, the folder that holds `.obsidian`. Test one before writing hundreds.

## 5. Audit

```bash
python scripts/audit_thai_prose.py --vault "<vault>" "<file>" ["<file>" …]
```

It marks suspicious places; it does not judge. Look at each hit in its sentence. Usual false alarms: `ถูก` in `ถูกต้อง`, `ไม่ถูก` or "cheap"; a semicolon in the source line; `การที่` inside `สมการที่`; `มัน` inside `น้ำมัน`.

Then `kode-thai` on each file, and read it from start to end.

## 6. Across all files

- **Terms:** count each term per file and in both languages. Two renderings in one text are a fault. Headings and link labels may keep the fixed Thai form. Leave code blocks out of the count, as whole blocks. Do not search with word boundaries: they do not work between Thai and Latin letters.
- Number of files equals the source; links resolve; tags and diagrams are unchanged.
- Measure on disk. A writer's report describes intentions, and other files as they were earlier.

## Refining Thai that exists

Removing faults, not rewriting.

- Stays exactly: facts, numbers, definitions, verse, language examples, tables, order, links, file names. Deliberate repetition too.
- Group files by subject, so that terms stay the same.
- Repair links first, in one separate pass. Diagrams also separately.
- One note first, then the user's yes.

## House style

No dashes in Thai prose: comma, colon or brackets. A confident author stays confident: no added อาจจะ. When rules and examples in `kien-thai` disagree, the rules win.

## Done when

- [ ] The five decisions are written down and the first file was approved
- [ ] Every hit was looked at, every file was read
- [ ] One rendering per term; the originals are untouched
- [ ] The report says "passes the rules", not "sounds native". Only a Thai reader can say that
