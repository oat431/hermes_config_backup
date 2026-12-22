---
name: deckcraft-decks
description: "Use when a deck is built, changed or rendered with DeckCraft, through its command line or MCP tools, or when such a build puts shapes on the wrong slide or stops half-way."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [deckcraft, pptx, presentation, cli, mcp]
    related_skills: [presentation-design, slidev]
---

# DeckCraft Decks

DeckCraft is a presentation program where every action is a command. `presentation-design` holds the story, the design and the checks; this skill holds the tool.

Checked against version 0.20.0. Run `deckcraft-cli --version` first. On Windows it is at `C:/Program Files/DeckCraft/deckcraft-cli.exe`. Give it paths like `C:/work/deck.pptx`, not `/c/work/…`.

## Ask the tool, do not guess

```bash
deckcraft-cli commands            # every command, one per line
deckcraft-cli describe slide.new  # one command with its parameters
deckcraft-cli help run            # how to write and save a run
```

| Need | Command |
|---|---|
| Facts about a file | `deckcraft-cli info FILE` |
| Pictures of all slides | `deckcraft-cli render FILE --all --scale 1 FOLDER` (`.pptx` works too) |
| Another format | `deckcraft-cli convert IN OUT` (`.pptx`, `.pdf`, `.md`, …) |
| Edit | `deckcraft-cli run --cmd 'slide.new={"title":"…"}' --save deck.deckcraft` |

Many commands: `--cmd-file FILE`, one command per line. It avoids quoting trouble and the limit on command length.

## Commands for building

| Need | Command |
|---|---|
| Start, colours, fonts | `file.new`, `design.colors`, `design.fonts`, `design.background` |
| Slides | `slide.new {layout, at, title, body}`, `slide.go`, `slide.notes`, `slide.inspect`, `section.add` |
| Shapes | `shape.insert {preset, rect, text}`, `shape.fill`, `shape.line` |
| Text | `insert.textBox`, `text.set`, `edit.select` then `format.size`, `format.color`, `format.bold` … |
| Tables | `insert.table`, `table.cellFill`, `table.columnWidth` |

Geometry is in **points**: 960 × 540. Slides count from **0**. Layouts: title, titleAndContent, sectionHeader, twoContent, comparison, titleOnly, blank, contentWithCaption, pictureWithCaption.

## What breaks long builds

1. **A failed command stops the run and nothing is saved.** Build in parts and save after each.
2. **Cut parts between slides,** never in the middle of one. A new run starts on slide 0.
3. **Always give `at`** with `slide.new`. Without it the slide lands after the current one.
4. **`slide.go` before shape commands.** They act on the active slide only.
5. **Shape ids change** when a file is opened again. Ask `slide.inspect` for the current ones; it lists shapes in the order they were made.
6. **`edit.select` before `format.*`.** A new shape is already selected.
7. **Each slide gets its own background** right after it is made.
8. **New shapes have an outline** in the first accent colour. `shape.line {"none": true}` removes it.
9. **Text in charts stays dark.** On a dark slide, put the chart on a light panel.

## Build in two passes

1. **Content:** file, slides with `at`, backgrounds, shapes and text, slide by slide.
2. **Ids:** `slide.inspect` for each slide.
3. **Style:** per slide `slide.go`, then one selection for all shapes that share a style, then the formats.
4. **Finish:** notes, sections, save, export.

Write the command file with a small script and `json.dumps`; braces typed by hand break.

## Brand

Colours and fonts are read from the brand files when building. Text on a filled shape follows the brand's rule for that colour; for the user's brand it is black on green, never white. Check that the fonts are installed and draw Thai and special signs once before the whole deck uses them.

## Check

- [ ] `render --all`, and every picture looked at
- [ ] The exported `.pptx` opened by another tool: the checker in `presentation-design` counts slides, notes and words
- [ ] The report says which version built it and what was not checked
