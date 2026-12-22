---
name: note-cleanup
description: "Use when existing notes get cleaned up without changing what they say: remove long dashes and odd characters, AI-sounding punctuation, fix links and diagrams, bring a folder to house style."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [obsidian, cleanup, punctuation, dashes, house-style]
    related_skills: [mermaid-check, vault-audit, vault-reorganising, note-authoring]
---

# Note Cleanup

Bring notes to house style. The words stay the author's.

**Core idea:** a cleanup changes punctuation, links and diagrams. If the words change, it's a rewrite, and that needs its own yes.

## When to Use

- "Clean up this note", "remove the em dash", "de-AI my notes"
- A folder that should look like the others

A new text → `note-authoring`. Moving and renaming → `vault-reorganising`.

## 1. Say the scope in one line

One note, the overviews, or every note in the folder? A folder name isn't a yes for all of it. Clean what was asked and offer the rest.

Check that there's a way back: `git log -1 -- "<path>"` shows a commit, or copy the folder to the scratch folder. The check at the end needs that copy.

## 2. Look before changing

```bash
python scripts/dash_plan.py scan "<folder>"        # dashes in text, header and code
python scripts/nonascii_scan.py "<note.md>"        # every unusual character in one note
```

**These stay:**

- Emoji, Thai, and ranges like `12–13`
- Everything in code blocks, unless the user asks
- A dash or arrow that is the subject of the sentence, or a line drawn in a table
- Wrong examples in teaching notes. They're wrong on purpose
- Headings in one consistent style, even if you'd write them differently

Tell the user what stays and why.

## 3. Characters

| Now | Then |
|---|---|
| long dash | by meaning: section 4 |
| → ← | `->` `<-` |
| … “ ” ‘ ’ | `...` and straight quotes |
| ≠ ≥ ≤ ≈ × | `!=` `>=` `<=` `~` `x`; in a formula they stay |
| § | "section" |

## 4. Long dashes

There's no single replacement. Each one is decided by reading the sentence: `references/dash-rules.md`.

```bash
python scripts/dash_plan.py list "<folder>" > plan.json         # one "?" for each dash
python scripts/dash_plan.py preview "<folder>" plan.json        # shows lines that read wrong
python scripts/dash_plan.py write "<folder>" plan.json
```

`write` changes nothing while one line doesn't fit. Under about 200 dashes, read every finished line. Above that, read all lines with two or more dashes, all with `;`, and twenty others.

## 5. Links and diagrams

- Links: `check_links.py` from `vault-audit`. Only renamed targets are repaired; planned ones stay.
- Diagrams: `mermaid-check`, as **its own pass**, never while the text of the same note is being changed.

## 6. Prove it

```bash
python scripts/verify_cleanup.py "<folder>" "<copy from before>"
```

It compares words, line counts, line endings, punctuation and diagram blocks. A failure is a finding: look at the line.

Report three things: changed, left on purpose, one open question. Commit only when asked.

Large folders, helpers, and what went wrong before: `references/bulk-pass-lessons.md`.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Every dash becomes a colon | Read the sentence |
| Saving with other line endings, so Git shows whole files as changed | `open(path, newline="")` in Python |
| `title: Foo: Bar` in the header | Quote it: `title: "Foo: Bar"` |
| Copying a whole folder back from the backup | One file at a time; it undoes other work |
| "No dashes left" without reading | Numbers don't show a sentence that stumbles |
