---
name: figcraft-design-system
description: "Use when drawing screens, components or a design system in FigCraft, or its layout comes out broken."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [figcraft, figma, design-system, components, tokens, screens]
    related_skills: [ux-feature-design, branding-ci, artcraft-mcp-wiring]
---

# FigCraft: screens and design systems

FigCraft is the design tool, and its file is the source of truth for visuals. Kit documents say "Figma"; read that as FigCraft. It replaced Penpot on 2026-12-10 and still opens `.penpot` files.

## When to use

- Drawing screens for a feature (`ux-feature-design` decides which ones).
- Creating or extending a component library, variants or tokens.
- A layout renders empty or collapsed.

## Two ways in

| Way | For |
|---|---|
| **MCP** (`figcraft-cli mcp`, or `--attach <port>` to the open app) | Screens, small edits, working next to Panomete. Setup: `artcraft-mcp-wiring` |
| **CLI** (`figcraft-cli run <script>`) | Building many variants, repeatable exports. Everything below |

The MCP opens and saves any path it is given; it has no sandbox. Name the file before saving over one. Commands change between versions: `figcraft-cli commands` lists the current ones.

`template.list` then `file.newFromTemplate` gives a start: mobile app, landing page, dashboard, wireframe kit, design system.

## Screens for a feature

- One page per feature, named like its UX document. One frame per screen **and state**: `SCR-03.1 / empty`.
- Use library components. Something missing goes into the library first, then into the screen.
- Bind colours, radii and spacing to variables. A raw hex in a screen is drift waiting to happen.
- Draw mobile and desktop where the layout changes, not at every width.
- Export frames as PNG and look at them before saying they are done.

Panomete's own library (26 sets, 165 variants), where it is and how it is named: `AGENT_KB_ROOT/designer/facts/design-tools.md`.

## Core mechanics

1. **Every `run` is a FRESH session.** Each batch MUST start with `file.open {path}` and end with `file.save`. Chain node ids ACROSS batches; within one batch ids are sequential but unknowable until results return.
2. **Variant names:** `"Size=sm, Style=primary, State=default"` — COMMA+space separates properties. Space-only = one corrupted property.
3. **Build order per set:** batch A `page.select` + heading + variant frames **pre-positioned in a grid** (combine wraps the bbox) → batches of children level-by-level (parent ids from prior batch) → binds → `component.create {ids:[...]}` per frame → `component.combineVariants {ids}` → `node.set {name}`.
4. **Text property:** `component.addProperty {id:set, name:Label, type:text, default}` then per variant text layer `component.bindProperty {layer, property:Label, field:characters}`.
5. **Tokens:** `variable.createCollection {name,modes}` → `variable.create {collection,name,type,value}`; bind via `variable.bind {ids, field:"fills/0/color"|"strokes/0/color"|"cornerRadius", variable}`. Bind preserves paint alpha.
6. **Publish:** `library.publish {description}` (increments version; save first). Export: `variable.export {format:"css", path}`. Zoom QA export: `figcraft-cli export <file> -o x.png --node <ID|name> --scale 6` — prefer IDs, name matching is ambiguous.

## Pitfalls (each cost a rebuild)

- **`hug` parent + `fill` children ⇒ width 0 collapse.** Parent frame needs `sizingH:"fixed"` with explicit width whenever children use `sizingH:"fill"` (hit: table, list, dropdown menu).
- **Component sets never re-hug after you resize variants** — fix with `node.set {ids:[set], width/height}` (bbox = 20px pad + children extents).
- **frame/rect/ellipse children drop x,y unless passed explicitly** — absolute-positioned children (dots, checks, connectors) need `x`/`y` in create params; text/vector pass them natively.
- **No `fillOpacity` key** — alpha lives in the paint: `fills:[{r,g,b,a}]` with 0-1 floats. Same-hue alpha over same-hue is invisible (a progress bar needs a dim outer track, `a≈0.3`, and a solid inner fill).
- **Hug sizing on a pill/track collapses it to content size** — fixed w/h for toggle tracks.
- **`edit.delete` (not node.delete).** Deleting a set deletes its variants. `select.byName {query, page:"all"}` matches layer-name SUBSTRINGS; text layers auto-name from content unless explicitly named.
- **`variable.export {format:"css"}` emits unitless numbers** (`--radius-field: 32;`, `--border-width: 1;`) — browsers ignore them in `border-radius`/spacing. Post-process to px/rem (and daisyUI names: `--border`, `--depth`) before calling the file "drop-in". Panomete's corrected copy is in the brand folder (`branding-ci`).
- **Props that DON'T exist:** `fillOpacity`. Valid oddities: `strokeSides [t,r,b,l]`, `dashes`, `mainAlign:"spaceBetween"`, `layout:null` for absolute children.

## QA loop (VLM alone is unreliable on small UI — it misreported correct toggles/checkboxes)

1. `render` page → vision review for layout/overlap.
2. Zoom: `export --node <id> --scale 6` → vision.
3. **Ground truth:** PIL pixel-count exact colors (fill ratios, text presence `#CAC9C9`); `inspect.properties {id}` (W/H/pos + `token:` names); `inspect.componentCode {id}` → generated HTML exposes EMPTY variants (missing children) instantly.
4. Audit sweep: inspect every variant, flag W or H < 8.

## Tokens in three layers

Raw values (`green.600`) → theme (`primary`) → meaning (`button.primary.background`). Components use only the last layer, each layer refers to the one before it, and a theme change swaps the middle. A small project can skip the first. Components carry no raw values either way.

## House conventions

daisyUI names for sets (`btn`, `alert`), variants by Size × Style × State. Flat, no shadows; disabled is 50% opacity. Radii and fonts come from the brand's token file.
