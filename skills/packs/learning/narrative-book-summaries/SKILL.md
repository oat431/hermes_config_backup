---
name: narrative-book-summaries
description: "Use when an argument-driven book, such as history, popular science or philosophy, becomes chapter notes. One note per chapter with the argument, the concepts, checked quotes and an overview."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [books, nonfiction, summary, obsidian, learning]
    related_skills: [technical-book-summaries, fiction-book-summaries, research-paper-summaries]
---

# Narrative Book Summaries

For books where each chapter argues something: big history, popular science, philosophy, case-based non-fiction. The notes keep the argument, not a list of facts. Extraction, manifest, delegation and moving files work as in `technical-book-summaries`; this skill holds the format and the checks that differ.

## Plan first

1. Inspect the book: page count, outline, text or scan, chapters and parts.
2. Read one to three notes in the target folder, or another narrative book in the vault.
3. Show the plan: file list, note sections, how pages are cited, whether quotes are wanted, how long. Get a yes.

## One note per chapter

Names follow the folder's habit (`NN_Title.md` or `NN-Title.md`), plus one overview.

1. **Frontmatter:** `title`, `tags` (book, part, one to three topics), `created`. If the folder leaves one out, follow the folder.
2. **Source line:** title, author, year, chapter, PDF pages, printed pages or `unknown`.
3. **`# NN: Exact Chapter Title`**
4. **Key Idea:** the thesis and why it matters. Two or three paragraphs.
5. **The Argument:** four to six points that rebuild the evidence in order, own words.
6. **Key Concepts:** three to seven, each with a definition, the book's example, and where it returns later.
7. **Memorable Quotes:** two to four short ones, exact, with a page.
8. **Connections:** real links to sibling notes, overview last: `- [[Note]]: reason`.
9. **Takeaway:** one line.

Word budgets, the shorter version and the overview: `references/narrative-note-anatomy.md`.

**Whose claim is it?** The book's argument is written as the author's ("Harari argues"), not as fact. If a claim is known to be disputed, say so in one labelled line.

## Steps

1. **Extract** per chapter with a `[PDF p. N]` line at each page. Check first and last lines of each extract.
2. **Write** directly, or in batches as in `technical-book-summaries`. Each writer gets the extract, a draft path, this format, one finished note as a model and the full link list.
3. **Check** each draft:

```bash
python scripts/check_chapter_notes.py --help
```

It tests frontmatter, source line, section order, exact quotes with pages, and links. Then trace about five claims per sampled note by hand: search the extract with line breaks flattened, and try hyphenated words joined.

4. **Move** the drafts that passed into the vault, write the overview, update the index.

## Diagrams

Only when the chapter's structure is a relation.

| Good | Skip |
|---|---|
| Loops and vicious circles, ladders, family trees, branching futures, three-way alliances | Lists, debates, collections of findings |

Place it inside the concept it explains. `stateDiagram-v2` for loops with states, `flowchart` for the rest.

## Rules

- **Quotes are exact,** punctuation included. A bulk edit of punctuation skips every quote.
- No dashes as a habit in own prose; commas, colons and full stops do the work. Page ranges keep theirs.
- Converted e-books often have no printed page numbers: cite PDF pages and write `printed pp. unknown`.
- Footnote text is often missing from the extract. Never state what a footnote says without seeing it.
- After an edit, look at the difference. A loose match can delete the sentence before it.

## Done when

- [ ] Every chapter has a note or a reason
- [ ] The script passed, and sampled claims match the text
- [ ] The overview links every note and states the limits of the source
