# Folders and trackers from a body of knowledge

Input: one note per knowledge area, each with a list of units. Output: one folder per area with a tracker, one index per group, links from the README. The table is the backlog.

## 1. Look and ask

Read one source note in full and the example overview the user points to. Then settle three things in one go, because they change every file:

- **Columns.** Used before: `| File | Knowledge Unit | KU Code | Focus | Status |`. File is a link to a future note, Focus one sentence from the source, Status starts at ⬜ (`⬜ not started · 🟨 draft · ✅ done`).
- **Level of detail.** Use the official units, for example the CS2023 codes, not your own grouping.
- **Group index.** `<group>/00_Overview.md` with area, short name, number of units, purpose.

Don't create empty notes for the links. The user asks for those later.

## 2. Read the source with a script

Save the result as JSON and generate from that. Print the number of units per file. **A zero for a file that clearly has a list is a mistake in your script.**

One vault had all of these:

```text
- **Name (AI-Search):** text
- **GIT-Fundamentals: Fundamental Concepts** — text
- **PDC-Programs** — text                       only a code: give it a readable name
- **NC-Fundamentals — Fundamentals** (CS Core)  the text is in the lines below it
```

Take the bold part out first, then split name and code inside it. If a pattern doesn't match text you can see, print the line with `repr()` and use plain string functions instead of tuning the pattern.

## 3. Write

Each overview: tags, `# Title — Overview`, a link back to the source note, what the area is, the table, about five key ideas, related areas. Turn links and bold text into plain text before putting them in a cell: a `|` breaks the row.

Folder names: the source file name without its number, in lower case with hyphens. Show **one** finished overview and wait for the answer before making the rest.

## 4. Check with a second script

- Rows per overview = units in the source, also when there are ten or more (`01` to `12`, not only `0…`)
- Same number of cells in every row, no empty Focus
- The group index and the way back to the source resolve: `check_links.py` in `vault-audit`
- The totals match; give both numbers

If exactly the files with many units fail, suspect the check before the files.
