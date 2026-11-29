---
name: branding-ci
description: Use when auditing, amending or applying a brand CI doc set.
version: 1.0
author: UX (Hermes ui-ux profile)
license: MIT
metadata:
  hermes:
    tags: [branding, ci, style-guide, color, typography, deck, infographic, wcag, thai]
    related_skills: [design-md, figcraft-design-system, daisyui, obsidian, claude-design, powerpoint]
---

# Brand CI docs — audit, amend, apply

For brand/CI folders that an AI reads before making decks, infographics, dashboards. The user's own system is Panomete (`F:\obsidian_note\oralita_md\personal\brand\`) — current state, open items and file map in `references/panomete-brand.md`.

## When to Use
- User asks "can we improve / add to my brand / CI / style guide".
- User asks to fix, amend or extend a locked brand doc set.
- Before producing a Panomete deck/infographic/dashboard (read the rules, apply them).

## Procedure

### 1. Read everything first
List the folder, read every `.md` + token/CSS file + preview HTML. Note the doc that claims authority (Panomete: `03_style-guide.md` wins; `04` holds the quick-reference card AIs often read alone).

### 2. Audit with numbers, not opinions
Run `scripts/color_audit.py` (stdlib only) on the palette:
```
python scripts/color_audit.py --bg "#1B1717" "#1FB854" "#1EB88E" "#1FB8AB"
python scripts/color_audit.py --pair "#1FB854:#FFFFFF" --pair "#CAC9C9:#1B1717"
```
Check, in this order:
- **Data-series distinguishability** — pairwise contrast + ΔE (normal and simulated deuteranopia) of whatever the doc assigns as chart series. Brand tiers built from one theme often share lightness (≈1.0:1) → useless as series. Any "works in grayscale" gate must be re-verified, not trusted.
- **Brand vs status collision** — brand green vs `success`, brand red vs `error`.
- **Light-background variant** — brand color on white for text/logo (needs 4.5:1 text, 3:1 large/graphics). Dark-first brands usually lack this.
- **Surface-specific type scale** — UI px sizes copied into deck specs is the common bug. Decks need body ≥ 24 pt.
- **Script-specific typography** — Thai: line-height ≥ 1.6–1.8 body / ~1.5 headings, no negative tracking, emphasis by weight not italic.
- **Cross-file contradictions** — grep theme names, ratios, series colors, logo colors across ALL files incl. quick-reference cards and preview HTML.
- **Token files usable as-is** — unitless CSS values (`--radius: 16;`) are silently ignored by browsers.
- **Personality vs usage ratio** — "Understated/Quiet" + "30% brand color" is a contradiction; brand accent ≤ 10% of area.

### 3. Report as a prioritized table
🔴 fix (errors/contradictions, each with the measured number) → 🟡 add (decks, infographics, data-viz, AI entry file) → 🟢 optional. End with a recommended order and ask which to do. Don't write files during the review turn.

### 4. Amend (when told "fix it")
- **Fixes ≠ additions.** "Fix it first" = only the 🔴 list; new docs (README/DESIGN.md, data-viz, deck/infographic) wait for a go-ahead.
- **Additive amendment of a locked doc:** never change a locked brand value; add tokens/rules and correct false statements in place. Bump frontmatter `version` (1.0→1.1) + add `updated:` date, update status line, append a Versioning/changelog block in the authority doc and a row in the decision log.
- **Edit via a Python exact-match script** (`str.count(old)==1` assert per replacement, write UTF-8 with `newline="\n"`) — many edits across files, fails loudly instead of half-applying. Check line endings first (`file *.md`).
- **Propagate every new rule to the quick-reference card** — agents often read only the card.
- New derived colors must be computed and verified (contrast vs bg, CVD ΔE) before writing; state limits honestly (e.g. "dark backgrounds only").

### 5. Verify
Re-grep for the old wrong strings, check markdown table column counts per block, recompute every number written into the docs, `git -C <vault> diff --stat -- <folder>` (vault is git-tracked → changes revertible). Report residual hits that are intentional.

## Spec rules worth reusing
- **Deck canvas:** PowerPoint Widescreen = 13.333 × 7.5 in = 960 × 540 pt; HTML/image slides 1920 × 1080 → **1 pt = 2 px**. Give both columns. Floor: body 24 pt (48 px); labels 18 pt; footer/source 12 pt non-essential only.
- **Chart palette from a mono-hue brand:** keep brand color as series 1, add hue-separated colors at similar lightness, all ≥ 4.5:1 on bg, maximize min deuteranopia ΔE (`--search` mode of the script); default "highlight one, rest gray"; ≤ 6 series; direct labels; status colors never as series.
- **Light-mode brand ink:** darken the brand hue until ≥ 4.5:1 on white (green → `#15803D` 5.02:1).

## Pitfalls
- Golden samples must obey the spec they illustrate — re-check every size against the minimum tables (deck: 1 pt = 2 px at 1920×1080).
- When deriving light-mode chart colors by darkening, re-run the CVD check: light pastels (pink) collapse into gray under deuteranopia once darkened.
- CSS grid with `grid-template-rows:auto 1fr` and three children puts the 1fr on the 2nd child — list every row explicitly.
- Don't trust the doc's own WCAG/grayscale checkmarks — they're often computed only for text-on-bg, not between tiers.
- Wikilinks like `[[00_brand-roadmap]]` may resolve elsewhere in the vault (`templates/brand/`); search before calling them broken.
- A token file copied in two places (vault + project export) diverges; fixing one, say so about the other.
- If the brand applies is unclear (non-Panomete work), ask before applying Panomete CI.
