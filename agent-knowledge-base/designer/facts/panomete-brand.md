---
title: "Panomete Brand"
tags: [fact, brand, tokens]
created: 2026-12-21
owner: designer
audience: [designer, worker, selfhood, artificium]
sources:
  - VAULTS_ROOT/oralita_md/personal/brand/00_README.md
  - VAULTS_ROOT/oralita_md/personal/brand/99_further-decisions.md
source_checked: 2026-12-21
---

# Panomete's brand

**Start at `VAULTS_ROOT/oralita_md/personal/brand/00_README.md`.** It gives the reading order for each kind of work, which file wins, and the hard rules. Version 1.2, 2026-11-23.

| File | Holds |
|---|---|
| `01_brand-strategy` | Positioning, voice, the log of decisions |
| `02_visual-identity` | Palette, type scale, logo |
| `03_style-guide` | **Authority for token values**, Thai and bilingual text rules, deck scale, version log |
| `04_design-process` | Checklist and quick card |
| `05_data-viz` | Chart palettes for dark and light, chart anatomy, Mermaid theme |
| `06_deck-infographic` | Canvases, grids, slide types, infographic modules |
| `DESIGN.md`, `panomete.tokens.css` | Derived from 03. Never edit them alone |
| `assets/samples/` | Finished examples to compare with |

**When a value in 03 changes,** the token file, `DESIGN.md` and the card in 04 change in the same pass. Check `DESIGN.md` with `npx -y -p @google/design.md designmd lint DESIGN.md`.

## Easy to get wrong

- Dark is the default. The base colour is `#1B1717`, not pure black.
- The bright green `#1FB854` is for dark backgrounds. On light, text and lines use `#15803D`.
- Light charts have their own six colours. The dark ones don't carry over: pink turned into grey for colour-blind readers, so light uses plum.
- Dates are CE in ISO form. พ.ศ. only for formal Thai readers, and labelled.
- Sizes in the deck spec are for a 1920 × 1080 canvas. Points used as pixels come out far too small.

## Still open

Decisions A1 to A8 and the backlog (PowerPoint theme, more samples, animal marks as SVG) are in `VAULTS_ROOT/oralita_md/personal/brand/99_further-decisions.md`. Update that file when one is settled, not a new note.
