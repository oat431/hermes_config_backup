---
title: "Stack Preferences"
tags: [fact, stack, frameworks]
created: 2026-12-21
owner: designer
audience: [designer, worker]
sources:
  - VAULTS_ROOT/swe-knowledge/checklist/api-checklist/api.md
source_checked: 2026-12-21
---

# Stack preferences

The first suggestion when Panomete asks "which framework for this?" and has no experience with one yet. Taken over from the old launch-checklist skill. ⚠️ Panomete hasn't confirmed the list again, so offer it as a starting point.

| For | First suggestion | Reason given |
|---|---|---|
| Go API | Fiber v3 | Simple, light |
| Rust API | Axum | Fits tokio, few macros, good documentation |
| Node API | NestJS | Clear structure, TypeScript first |
| Python API | FastAPI | Common for AI work |
| Server data in a frontend | TanStack Query | Handles caching and refreshing |
| Local state in a frontend | Signals or a small store | No Redux |

- What the project already uses wins.
- Check the current version before naming one.
- Each of these APIs has a checklist in `VAULTS_ROOT/swe-knowledge/checklist/api-checklist/`.
