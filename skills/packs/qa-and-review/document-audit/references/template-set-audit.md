# Auditing a folder of templates

## Is it a template at all?

A list of document names is a catalogue. A template has fields to fill in, an owner, a status, and says when it applies.

## Checks that a script can do

| Check | Watch for |
|---|---|
| Wikilinks | Remove code blocks first: `[[ -f x ]]` in a shell example isn't a link. `[[X]%]` in a placeholder isn't one either |
| Paths in backticks | Check them separately. All links can work while every path points to a folder that was renamed |
| Totals | Rows against the overview, against the short list, against the files on disk |
| Names | "SRS" in one list and "Requirements Specification" in the other |
| Editions | A standard cited without a year, or with an old one |
| House style | Diagram types that Panomete doesn't use, fixed dates in a Gantt chart |

## Leftover example data

An AI agent that fills in a template may take the examples for facts. Score every file instead of reading a few:

```
score = dates + amounts + 2 × IDs (US-01, RSK-003) + 3 × invented names (Acme, "Customer Portal") + min(percentages, 10)
```

15 and above is high, 6 to 14 medium. Those limits are a starting point, so adjust them to the folder and put the formula in the report.

Worst case: an example whose totals contradict its own rows. That's worse than none.

**Options for the owner:** one complete example, clearly marked as an example, or only `[placeholders]` (safest with agents). A folder that is half clean needs a repair, not a purge.

## Fixing in bulk, after a yes

1. One kind of problem per run, over the whole folder. Then the same search again, until it finds nothing. Report before and after, not "applied".
2. **Leave old audit reports alone.** They are evidence, including their old paths.
3. Search patterns for editions must not catch part numbers: `27001` and `27001-1` are different.
4. Placeholders like `[YYYY-MM-DD]` break a Mermaid Gantt chart. Shift all dates to a neutral start (2000-01-01), keep the distances, and explain it in a `%%` comment.
5. On Windows, thousands of changed lines are usually line endings: `git diff --ignore-all-space --stat` shows the real size.
6. Files that will be rewritten anyway don't need cleaning first. The scores become the order of work.
7. A decision that names a source ("the tiers from that checklist") gets checked against the source before it's written down.

## Plan for a rebuild

What there is now, counted · defects with a number and a file · the goal · **decisions needed**, with options, advice and what each one holds up · steps in order · when it's done · risks. Keep the raw tables in a second file.
