# Is it still up to date?

For notes and checklists that name versions, standards, products or prices. Your memory is older than you think: **no claim is approved or changed without a source from today.** Where to look: `live-source-checks.md`.

## 1. Find what can go out of date

```bash
rg -o -N --no-filename '\b[A-Za-z][A-Za-z0-9+.#/]{1,25}\s+v?[0-9]+(\.[0-9]+){1,3}\b' -g '*.md' "<folder>" | sort | uniq -c | sort -rn
```

Numbers are the easy part. Also search for what carries no number: names of standards, products that were renamed or closed, drafts quoted as final, functions that were removed.

## 2. Check

Most-repeated claims first. For each finding: file and line, what it says, what's wrong, the new text, how bad, the source.

| | Meaning |
|---|---|
| **Must fix** | wrong or misleading today |
| **Should fix** | an older version or edition that still works |
| **Nice to have** | wording, version of an example |

No source, no finding. Put it under "couldn't check".

With helpers (only if the user agreed): one folder each, "don't edit", today's date in the brief, a limit on searches. Check the two or three findings that change the most files yourself.

## 3. Report and one question

Counts for each level, the main themes, every "must fix" with its new text, the rest in one line each, then what couldn't be checked. Ask once: everything, must and should, must only, or leave it.

No answer isn't a yes. The report waits.

## 4. Change

- Small edits at the exact place, in the style of the file. Keep heading numbers that others refer to.
- A product with a new name keeps the old one once: "(formerly X)".
- Read the whole paragraph again after each edit, so an earlier fix isn't undone.
- Counts and totals come last.

## 5. Check again

Search for every old name and number. What's left must be on purpose. The same old claim often sits in a folder nobody looked at. Report done, changed differently, and skipped with the reason.
