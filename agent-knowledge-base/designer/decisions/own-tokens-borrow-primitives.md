---
title: "Own the Tokens, Borrow the Primitives"
tags: [decision, ui, design-system]
created: 2026-12-21
owner: designer
audience: [designer, worker]
sources:
  - VAULTS_ROOT/oralita_md/personal/note/NOTE_08_ui-library-vs-own-design-system.md
source_checked: 2026-12-21
---

# Own the tokens, borrow the primitives

**Decision:** colour, type, spacing and motion are ours. Behaviour such as focus traps, dialogs and keyboard handling comes from a library. The component kit in between is chosen per project.

| Layer | Examples | Build it? |
|---|---|---|
| Primitives: behaviour and accessibility | Radix, React Aria, Headless UI | Never |
| Styling engine | Tailwind, StyleX | Rarely; it's a workflow choice |
| Component kit | daisyUI, shadcn/ui, MUI | Take one and give it our tokens |
| Tokens | the brand's token file | **Always ours** |

**Picking the kit:** ship fast → a themed kit (daisyUI is what Panomete uses). Learn how it works → copied-in components like shadcn/ui. A distinct look → own styling on primitives.

**Why:** a product looks generic because the *default tokens* were left in, not because a library was used. And a correct dialog takes years of edge cases.

**Costs we accept:** the kit's upgrades and habits. Theme values must be checked after each major version.

**Revisit when:** we fight the kit on most components, not on one.

Full reasoning: `VAULTS_ROOT/oralita_md/personal/note/NOTE_08_ui-library-vs-own-design-system.md`.
