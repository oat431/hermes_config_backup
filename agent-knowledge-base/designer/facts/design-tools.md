---
title: "Design Tools"
tags: [fact, figcraft, design-system]
created: 2026-12-21
owner: designer
audience: [designer]
sources:
  - VAULTS_ROOT/oralita_md/personal/brand/COMPONENT-INVENTORY.md
  - VAULTS_ROOT/oralita_md/home-lab/deployment/2026-12-10-penpot-removal-and-updates.md
source_checked: 2026-12-21
---

# Design tools

| Tool | For | State |
|---|---|---|
| **FigCraft** | Screens, components, tokens. Source of truth for visuals | Installed, CLI 0.21.0 on 2026-12-21 |
| draw.io desktop | `.drawio` diagrams | Installed |
| Penpot | Nothing | **Retired 2026-12-10.** FigCraft opens `.penpot` files |

The kit says "Figma" and "the FigCraft MCP connection". Here that means a FigCraft file.

## Panomete's component library

| | |
|---|---|
| File | `F:/projects/design/panomete_design_system/panomete_design_system.figcraft` |
| Contents | 26 component sets, 165 variants, 31 variables, 6 text styles. Published as version 2 |
| Pages | Foundations, Actions, Forms, Navigation, Data Display, Feedback, and overlays |
| Names | daisyUI class names: `btn`, `input`, `navbar` |
| What exists | `VAULTS_ROOT/oralita_md/personal/brand/COMPONENT-INVENTORY.md` |

**Known problems**

- The library has only the dark theme. Light and chart colours exist in the brand's token file, not here.
- The `panomete.tokens.css` beside the file is a raw export with values that lack units. Use the one in the brand folder.
- `tools/build_harness.py` reads `var_ids.json` from the scratch folder of the old `ui-ux` profile, which was deleted. Before using the script, rebuild that list with `variable.list` and keep it beside the script.
