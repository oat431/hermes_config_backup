# Note formats seen in the vaults

Read the neighbours first: the folder always wins over this page.

## Practical notes (programming, computing foundations)

- Frontmatter with a list of `tags`; one short opening on why a working engineer cares; `---` between sections
- Java first; Python, TypeScript, Rust or Go second. `yaml` for configuration, `bash` for commands
- Tables for comparisons, ❌ and ✅ for bad and good, 🔴 🟡 🟢 for priority
- `## Sources` at the end: book and chapter, RFC, manual page
- In numbered chapters the prefix is chapter plus order: `011`, `012` in chapter `01`, `000` for the overview. Some folders still use `01 Name` or `01_Name`; offer to align them, don't do it on the side

Length follows the folder. Cheat-sheet folders (networks, operating systems) have about 100 to 200 lines a note, the computer organisation folder 250 to 660.

## Body-of-knowledge chapters

`NN_Title_With_Underscores.md`, in this order:

1. `> **Purpose:**` one paragraph
2. `## Knowledge Areas` with `### 1. Topic` and bold terms, two to four sentences each
3. `## Essential Concepts`: the ten to fifteen that matter most
4. `## Tools & Techniques Mentioned`, grouped
5. `## Related … Chapters`: links with a few words on how they connect

No sources section here: these notes condense one book, and the overview names it.

## Teaching notes

- `# Topic N: Title`, short explanation, tables, ❌/✅ pairs
- "⚠️ Thai Speaker Traps" where Thai learners typically go wrong, with Thai examples
- A quick test of about five questions with answers
- Ask who the learner is before choosing the level

## Priority tables

Sort by priority, 🔴 then 🟡 then 🟢, so a reader can stop early. Usual columns: document, description, priority, reference.

## Pointing to another vault

```markdown
## Deep Dives

| Topic | Where |
|---|---|
| Builder | `swe-knowledge/software-engineering-note/…/builder.md` |
```

Say what each is for: quick reference here, full treatment there.
