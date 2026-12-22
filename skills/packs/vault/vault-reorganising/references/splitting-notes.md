# One big note becomes several

1. **Find the borders:** the headings that start a topic. Write a table: old part, new file, folder.
2. **Hand out what sits at the end.** Exercises, assignments and sources belong to a topic. Decide each one before writing, and count them.
3. **Write each part** with its own frontmatter, title, content, its own exercises and the source.
4. **Rewrite the overview:** links to all parts, the diagram, the "what to read when" list.
5. **Compare.** Every paragraph, table row and exercise of the old note is in exactly one new note. Count words before and after.
6. Then ask before removing the old note, and repair the links to it.

Do it with a script when there are more than a few parts, and look at the result of the first one before running the rest.

## Traps

- Read and write with the same line endings as before. In Python: `open(path, newline="")`.
- The old heading stays in the text under the new title. Take one out.
- Two `---` lines in a row where parts were cut.
- A `##` inside a code block isn't a heading.
- Rows that match no topic get lost silently. Print what's left over.

## Guides and reference

Two notes on one subject can both be right: a short one that helps to choose, a long one that explains the whole model. Link them both ways and give them different names (`Writing-Types`, `Writing-Types-Reference`).

## When it will grow

```text
00-Reference.md            links down to each part
tier-1-modes/
  modes-overview.md        table of notes, what's written and what isn't
  Leaf-A.md
```

Give each overview its own name. Several files called `overview.md` make `[[overview]]` a guess. Links to notes that don't exist yet are the plan, so no second to-do list is needed.
