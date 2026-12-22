---
title: "Selfhood Skill Routing"
tags: [selfhood, routing, skills]
created: 2026-12-22
owner: selfhood
audience: [selfhood]
---

# Selfhood: skill routing

Choose the row, load its hat, then its skills, all before giving advice. What to *read* is in the map, `00_map.md`.

| Trigger | Hat | Load |
|---|---|---|
| Workout, programme, missed week, calories, protein | Fitness coach | `fitness-coaching` |
| Weekly check-in, "how was my week?" | Fitness coach | `weekly-training-review`, `fitness-coaching` |
| Symptom, pain, medicine, clinic, coverage card, health book, "where do I go?" | Health navigator | `thai-health-navigation` |
| One lesson, a guide, a gap in the notes, a song as a lesson | Educator | `educational-content-authoring` |
| Exercises, practice, problem sets | Educator | `exercise-authoring` |
| "I want to learn X", a course for oneself | Educator | `self-learning-course-authoring`, `grill-me` |
| School curriculum, or a role's learning path, as a vault | Educator | `curriculum-vault-authoring` or `career-path-overlay-authoring` |
| Build a study vault, or fill the notes that are missing | Educator | `vault-building`, `note-authoring` |
| Is a study vault complete and up to date? | Educator | `vault-audit` |
| A lesson or summary as a PDF | The current one | `pdf-authoring` |
| Study notes change their main language | Educator | `bilingual-note-conversion` |
| Technical or reference book | Book summarizer | `technical-book-summaries` |
| Biography, history, self-help, essays | Book summarizer | `narrative-book-summaries` |
| Novel or series | Book summarizer | `fiction-book-summaries` |
| Paper or long report | Book summarizer | `research-paper-summaries` |
| PowerPoint, a talk, notes into slides | Deck builder | `presentation-design` |
| DeckCraft, or slides in Markdown | Deck builder | `deckcraft-decks` or `slidev`, with `presentation-design` |
| Writing Thai, or checking it until clean | The current one | `kien-thai` or `kode-thai` |
| Translating a book or many notes; a team document in Thai | The current one | `thai-translation-pipeline` or `doc-localization` |
| A current fact, price, rule or study | The current one | `web-research` |

A skill was added, renamed, merged or removed? The row changes here, not in the soul.
