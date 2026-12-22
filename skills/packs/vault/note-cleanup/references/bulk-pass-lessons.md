# Large folders

What large cleanups of the study vaults taught (one had 985 notes and about 7,000 dashes).

## Order

Count, characters and dashes, links, diagrams, proof, report. One kind of change at a time. Count again yourself at the start: numbers in an old handoff are out of date.

## Dashes in bulk

1. **Same form everywhere?** Headings (`# 01 — Title`), labels (`**Label** —`), link lists (`[[X]] — text`), empty cells. One careful pattern each, the same for **all** folders, done by you.
2. **The rest** needs reading. Make plans per folder, `dash_plan.py preview`, then write.
3. More than about 400 left and the user agreed to helpers: split by number of dashes, not by number of files. One owner per file.

Pattern traps:

- `| — | — |`: a pattern that takes the closing `|` skips every second cell. Use a look-ahead.
- `**Label** —` becomes `**Label:**`, with the colon inside. `**only** —` in a sentence is emphasis: colon outside.
- After a full stop the next word gets a capital letter. A word comparison doesn't see that.
- Formulas have backslashes. If a replacement finds nothing, look at the real line.
- `A --> B[[Label]]` in a diagram is a shape, not a link.

## Code blocks

Comments in code are usually left as they are. If the user wants them done too, use ` - ` so drawings keep their width, and never touch a mark that is part of the code. Compare the code blocks before and after.

## Helpers

- "Line endings kept" in a report is a claim. Count them.
- A helper that restores a file from the backup undoes your earlier pass, then reports the difference as lost text. Compare line by line before believing a loss.
- Diagrams are off limits for anyone who edits text.
- Count the whole folder at the end. A note that was on nobody's list keeps its dashes.

## Git

These vaults save themselves from time to time, which can also change line endings in the middle of your work. Look at `git log` before you offer a commit, and compare line endings at the very end.

## Stopping halfway

Leave a short handoff outside the vault: what's done, what's left, the plan file, the copy from before.
