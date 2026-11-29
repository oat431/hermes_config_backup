# Panomete brand CI — state and file map

Folder: `F:\obsidian_note\oralita_md\personal\brand\` (vault is git-tracked, Obsidian Git auto-commits). Template origin: `oralita_md\templates\brand\00_brand-roadmap.md`. Current version **1.2 (2026-11-23)**.

| File | Role |
| --- | --- |
| `00_README.md` | **AI entry point**: read order per surface, precedence, 14 hard rules, anti-pattern table, golden samples, self-check |
| `01_brand-strategy.md` | positioning, personality, voice, **decision log** |
| `02_visual-identity.md` | palette (HEX/RGB/CMYK/OKLCH) incl. light surfaces + chart palette, UI type scale (Latin/Thai LH), logo |
| `03_style-guide.md` | **authority for token values**: CSS block, light surfaces, Thai/bilingual copy rules §5, deck scale §9, **Versioning changelog** |
| `04_design-process.md` | checklist + **quick-reference card** (agents often read only this) |
| `05_data-viz.md` | palette-by-data-type, dark + light categorical, sequential green ramp, diverging sky↔gray↔amber, chart anatomy, Mermaid init theme |
| `06_deck-infographic.md` | Part A decks (canvas, 12-col grid, footer, 9 slide types, light deck) · Part B infographics (canvases, type scale, structure, modules) |
| `DESIGN.md` | derived Google DESIGN.md export — lint clean (34 colors, 30 components). Lint: `npx -y -p @google/design.md designmd lint DESIGN.md` |
| `panomete.tokens.css` | `:root, [data-theme="panomete"]` + `[data-theme="panomete-light"]`, values with units |
| `assets/samples/` | golden samples: `deck-chart-slide.html/.png` (1920×1080), `infographic-social.html/.png` (1080×1350, Thai) |
| `panomete-palette-preview.html` | live preview (uses CDN `forest` deliberately) |
| `COMPONENT-INVENTORY.md` | FigCraft component library inventory |

**Sync rule:** a value change in 03 must update tokens.css, DESIGN.md and the 04 card in the same pass.

## Key values
- Dark charts `chart-1..6`: #1FB854 #5AA9E6 #E0A23B #8B7CF6 #F4A6C6 #8C8F8E (min deut ΔE ≈19).
- Light charts `chart-light-1..6`: #15803D #3B8BC6 #B37B03 #8576EF #66305E #858786 (all ≥3.49:1 on #FDFBFB; min deut ΔE ≈20). Pink was replaced by plum: light pink collided with gray under deuteranopia (ΔE 2.3).
- Light surfaces: #FDFBFB / #F5F3F3 / #E7E3E3, text #1B1717, light-neutral #DBECE6. primary-ink #15803D ≥4.54:1 on all.
- Sequential dark: #25462B #286737 #248E44 #20B854 #78DF8D · light: #D2F2D6 #90D89D #20B854 #228740 #1D552B.
- Diverging dark: #91CBFB #4FA0DD #555555 #D39837 #FAC77C · light: #025A8D #5696C8 #D1D1D1 #D39837 #936404.
- Dates default CE/ISO (decision 2026-11-23; BE only for Thai formal audiences, labelled พ.ศ.).

## Rendering golden samples
Headless Edge works (no Chrome installed): `msedge.exe --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=8000 --window-size=W,H --screenshot=<abs>.png file:///<abs>.html`. Google Fonts load fine. Always vision-QA the PNG and **check the sample against the spec's own minimums** — first draft used pt values as px (body 28px instead of 48px).

## Open items
Tracked in the vault: `personal/brand/99_further-decisions.md` (A1–A8 decisions with current default + recommendation, B backlog checklist). Update that file — not new notes — when items are decided/done. Summary:
- PowerPoint `.potx` theme from 03 §9 + 06 Part A.
- More golden samples (cover, big-number, light/print A4) and "bad" counter-examples.
- Project copy `F:\projects\design\panomete_design_system\panomete.tokens.css` still unitless (FigCraft export) — no light theme there.
- Animal submark SVGs still emoji placeholders.
