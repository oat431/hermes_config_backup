---
title: "Accessibility Baseline"
tags: [ux, accessibility, wcag, card]
created: 2026-12-21
owner: designer
audience: [designer, worker, auditor]
sources:
  - VAULTS_ROOT/swe-knowledge/software-engineering-note/03_Software_Design/Human Computer Interaction/04 UX Principles/28 Accessibility.md
source_checked: 2026-12-21
---

# Accessibility baseline: WCAG 2.2 AA

The minimum for every screen. Checked in the wireframe, again in the frames, again in the build.

**See it**

- Text contrast 4.5:1. Large text (24 px, or 18.7 px bold), icons and field borders 3:1.
- Never by colour alone: add a word, an icon or a shape.
- Works at 200% text size, and at 320 px width without sideways scrolling.
- Pictures that say something have a description. Decoration has an empty one.

**Use it**

- Everything works with the keyboard, in a sensible order, with no traps.
- Focus is visible and isn't hidden behind a sticky header.
- Targets are at least 24 × 24 px (the standard). We aim for 48 px on touch.
- Anything that needs dragging also works with a click.
- Motion can be turned off, and nothing flashes.

**Understand it**

- Each field has a label that stays visible. Placeholder text isn't a label.
- An error says which field, what is wrong and how to fix it, in text.
- Don't ask twice for the same thing in one process.
- Signing in needs no puzzle or memory test: pasting and password managers work.
- Help sits in the same place on every page.

**Built right**

- Real buttons, links and headings, in order. ARIA only where HTML has nothing.
- Messages that appear are announced.
- The page language is set, and Thai passages inside English are marked.

**How to check:** contrast with a script, the keyboard by hand, a screen reader for the main path. Automatic tools find only part of the problems, so "no errors" is not "accessible".

*The numbers follow WCAG 2.2. The vault note is shorter and uses 44 px for touch. Longer: `VAULTS_ROOT/swe-knowledge/software-engineering-note/03_Software_Design/Human Computer Interaction/04 UX Principles/28 Accessibility.md`.*
