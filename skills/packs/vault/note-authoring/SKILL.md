---
name: note-authoring
description: "Use when an article, transcript, document, web topic or idea becomes one Obsidian note, a note is extended or joins a series, or a vault needs a README."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [obsidian, note, writing, sources, readme]
    related_skills: [web-research, mermaid-check, note-cleanup, vault-building, technical-book-summaries]
---

# Note Authoring

One note, made from sources that were really read, in the style of the folder it lands in.

**Core idea:** read the whole source and the neighbours before writing the first line.

## When to Use

- "Make a note of this", "summarise this into my vault", "research X and write it down"
- A new part of a series of notes
- The front page of a vault: `references/readme-front-page.md`

A whole book → `technical-book-summaries`. Papers → `research-paper-summaries`. A decision → `obsidian-decision-note`. Many notes → `vault-building`.

## 1. Sources

- Given a source: read **all of it**. The best part is often late.
- Given only a topic: `web-research`. Three to five sources that cover where it comes from, how it works, what critics say, how it's done today.
- What couldn't be opened (paid, too large, only a preview) is named as such. Never fill in what a source "probably" says.
- Text in several files: search all of them for the chapter. A file named after a topic may hold only its footnotes.

## 2. The folder

Read two or three neighbours: file name, frontmatter, opening block, headings, how links and sources look, language and tone. Match them, even if the user didn't mention it. A new folder follows `vault-conventions` in the agent knowledge base.

Is there already a note on this? Extend it instead.

## 3. Write

- First the answer, then the reasons. Tables for comparisons, lists for steps, text for thoughts.
- Terms are explained where they first appear.
- Own examples get as much room as in the source; don't squeeze a good case into one line.
- A diagram when there's a process, a change of state or a structure. Rules and checks: `mermaid-check`.
- A picture only from a source that was opened, with its origin.
- Simple characters: `->` instead of an arrow sign, straight quotes, a colon or comma instead of a long dash. **Emoji and Thai stay.**
- Copyrighted text is retold, not copied.

A length the user asked for is reached with more from the source, never with filler.

A common shape for a researched note:

```markdown
---
title: ""
tags: []
created: YYYY-MM-DD
---

> **Why this note exists:** …
> **Sources:** how and when they were read

## TL;DR
## 1. …
## Knowledge Connections
- [[Other-Note]]: how it connects
## Key Takeaways
## References
```

## 4. Connect

- Links use exact file names. A name that exists twice needs its path.
- A note in a series is linked **both ways**: add a line to each sibling.
- Add it to the folder's overview.

## 5. Check

- [ ] Each statement with a number, name or date is in a source
- [ ] `check_links.py --under "<folder>"` (skill `vault-audit`): nothing new is broken
- [ ] Diagrams render
- [ ] No `TODO`, no empty headings
- [ ] Thai text read once more. Watch for ความ written with า instead of ำ in copied text; it looks almost right
- [ ] Tables still have the same number of cells after an edit
