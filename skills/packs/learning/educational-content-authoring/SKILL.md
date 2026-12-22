---
name: educational-content-authoring
description: "Use when lessons or study notes are written or extended, or someone asks what a set of notes still lacks. One idea per note, something to build, at the learner's level, linked to what exists."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [education, lessons, study-notes, gap-analysis, obsidian]
    related_skills: [exercise-authoring, self-learning-course-authoring, curriculum-vault-authoring, bilingual-note-conversion]
---

# Educational Content Authoring

Write lessons people learn from by doing, and find out what a set of notes is missing. Look first, agree on the gap, then write.

## Which route

| Request | Route |
|---|---|
| "Teach me X", "write a lesson on X" | A lesson, below |
| "Is this enough for X?", "what is missing?" | Coverage table: `references/gap-analysis.md` |
| "Compare my notes with this standard" | `references/gap-analysis.md` |
| A song or a musical as language material | `references/song-lessons.md` |
| A programming topic for beginners | `references/programming-lessons.md` |
| Cheat sheets or digests from existing notes | `references/derived-series.md` |
| School curriculum, or a whole new knowledge area | `curriculum-vault-authoring` |
| A personal course with a schedule | `self-learning-course-authoring` |
| Practice problems for notes that exist | `exercise-authoring` |

## 1. Look first

1. List the notes in the area and read the index. Then read three to five notes: format, depth, language, numbering.
2. A rules file in the vault (`CLAUDE.md`, `AGENTS.md`, an authoring spec) decides the format. My templates are for folders without one.
3. Do not trust a status column. Open the folder and compare.

## 2. Agree

- **Level.** Ask what the learner knows already. Do not guess it from the topic.
- **Purpose.** Understanding, an exam, teaching somebody else, or a reference.
- **The list of notes,** when there is more than one. A table with title, one-line focus and what it builds. Get a yes before writing many files.

If the user asked for a checklist, a checklist is the result. No surprise notes.

## 3. Write

**A lesson** uses `templates/lesson.md`. Sections: objectives, prerequisites, the concept, a picture, something to build, connections, takeaways.

- **One idea per lesson.** Two ideas are two lessons with a link.
- **Something real comes out:** a program, a page, a plan, a recording. Steps can be followed without asking me.
- **No quizzes and no grades,** unless the user wants exam practice.
- Concrete before abstract. Show the wrong way next to the right way.
- Tables for comparison, prose for reasoning, Mermaid for relations.
- Prerequisites are links. If one does not exist, name it as missing.
- Depth goes after the practical part.
- For learners with another first language: a short section on the mistakes that language causes. For Thai speakers of English, for example, tense, articles, plural endings.
- Facts that change, and anything a learner would repeat to others, get a source.

**A reference note** in an existing collection follows that collection, not the lesson template.

## Many notes at once

1. Write one build spec outside the content folder: the exact template, formatting rules, and a **list of link targets checked on disk**.
2. Give each writer six to eight notes, full paths, one or two sentences per topic, the spec, and one finished note as a model. No more writers at once than `hermes config get delegation.max_concurrent_children`.
3. Writers never touch indexes or trackers. I update those at the end.
4. Wait until all writers are finished, then check. A file on disk may still be a draft.

## 4. Check

- [ ] File count and names match the plan
- [ ] Opened and read: first, middle, last note of each writer
- [ ] Every link resolves; every fence is closed; no foreign letters inside Thai words; no leftovers such as "corrected below"
- [ ] Sums, code and dates are right. Code was run
- [ ] The hands-on part works when followed literally

`curriculum-vault-authoring` has a script that covers the mechanical part.

## 5. Finish the set

Update the index: link and one line per note, reading order, counts. Then every other place that shows the same status. A tracker that says "pending" beside a finished note is a bug.

## Style

- Colons rather than dashes in prose. Dashes in citations, code comments and link descriptions are fine.
- `flowchart`, not `graph`. Labels with brackets are quoted.
- Hyphens or underscores in file names as the folder does it. Numbering continues.
- Write final sentences only. A correction rewrites the sentence and leaves no trace.

## Mistakes seen before

- Twenty notes written before anyone agreed that they were needed.
- A book recommended that the vault already summarises.
- Every topic forced into the same headings.
- "Covered" given to a topic that is mentioned once.
