---
name: mermaid-check
description: "Use when mermaid diagrams in notes are broken, changed by a script, need the brand colours, or must be proven to render; also for text drawings that become diagrams."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [mermaid, diagram, obsidian, render, brand]
    related_skills: [note-cleanup, note-authoring, drawio-diagrams, branding-ci]
---

# Mermaid Check

Make diagrams in notes render, and prove it.

**Core idea:** only a render proves a diagram. Text checks find known traps, and a diagram that renders can still be ugly, so look at the picture.

## When to Use

- "Some diagrams are broken", or a script has just changed many notes
- Diagrams should wear the brand colours: `references/brand-theme.md`
- A text drawing should become a diagram

An editable picture → `drawio-diagrams`.

## 1. Find the known traps

```bash
python scripts/mermaid_check.py "<note or folder>"
```

| Trap | Fix |
|---|---|
| Round brackets in a label: `A[Test (Pact)]` | Quotes: `A["Test (Pact)"]` |
| Label like a list: `"1. Plan"` shows an error text | `"1 Plan"` or `"Step 1"` |
| `&#40;` shows as `&(` | `#40;` |
| Group name with spaces used in an arrow | `subgraph L1["Level 1"]`, then `L1 --> L2` |
| Several words as a target: `--> Editor Support` | `--> ES["Editor Support"]` |
| `\n` in a label | `<br/>` |
| Brackets or colons in a quadrant chart | Quotes around the label |
| Colour glued to colour: `#1FB854#000000` | `fill:#1FB854,color:#000000` |

Class diagrams: `references/class-diagram-syntax.md`.

## 2. Render

Once per working folder. It downloads two packages, so **ask first**. It uses the installed Edge instead of a second browser.

```bash
export PUPPETEER_SKIP_DOWNLOAD=true
bun add @mermaid-js/mermaid-cli puppeteer
```

`puppeteer.json` beside it:

```json
{"executablePath": "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
 "args": ["--no-sandbox", "--disable-gpu"]}
```

```bash
python scripts/render_mermaid_blocks.py --root "<note or folder>" --mmdc ./node_modules/.bin/mmdc.exe
```

- The last line must say `fails: 0`. About 2.5 seconds each: run a large folder in the background.
- **Render before changing anything too.** Otherwise old faults look like yours.
- Without Edge, `scripts/mermaid_parse_check.mjs` checks the grammar only (needs `mermaid` and `jsdom`).
- If every diagram fails at once, the tool is missing or the path is wrong. Use `C:/…`, not `/c/…`.
- The useful line of an error is the **first**, not the last.
- Size with `-s 2`. There's no `-w`.

## 3. Repair

Only what fails, one block at a time, from the bottom of the note to the top so line numbers stay right.

A closing line that's missing shifts every block after it: `references/fence-repair.md`. Read it before touching any code-block marks. A script that guessed where they belong once broke 69 good diagrams.

Then render **all** blocks again, not only the repaired ones, until none fails.

## 4. Look

Open a few pictures on the real background (`-b "#1B1717"`):

- Thai letters complete, nothing cut off
- No arrow through a group title. Fix the layout (no group around a single box, `direction LR`), not the colour
- At most nine boxes. More is worth splitting; say so rather than doing it on the side

## Text drawing or diagram?

Flow, order, states → mermaid (`flowchart`, `sequenceDiagram`, `stateDiagram-v2`). Where position carries the meaning (memory layout, bits in a header) the drawing stays. Never delete a drawing before its diagram has rendered.

## Finished When

- [ ] Every block rendered, `fails: 0`
- [ ] Number of diagrams as before
- [ ] `git diff` shows changes only inside the diagrams that were meant
- [ ] A few pictures were really looked at
