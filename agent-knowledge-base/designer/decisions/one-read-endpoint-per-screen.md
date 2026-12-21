---
title: "One Read Endpoint per Screen"
tags: [decision, api]
created: 2026-12-21
owner: designer
audience: [designer, worker]
sources:
  - VAULTS_ROOT/oralita_md/personal/note/NOTE_09_api-aggregate-vs-client-composition.md
source_checked: 2026-12-21
---

# One read endpoint per screen

**Decision:** thin resources always exist (`/orders/{id}`). A screen that needs several of them together gets **one** read-only endpoint, named after its use: `/checkout/summary`, never `/orders-full`.

| The data | Then |
|---|---|
| Same module and database | Join in the backend. It is a query, not an architecture question |
| Different modules or services | A read model, or a backend for that client. Not inside one of the domain services |
| Independent, may be slightly old, two or three calls | The page may fetch them itself, in parallel |
| Combined, and slow or used a lot | Prepare it when data is written, not when it is read |

**Why:** speed isn't the argument; parallel calls and one combined call take about the same time. What decides is whether the screen needs one consistent picture.

**Rules that follow**

- The page combines for display, never for correctness. Totals and money come from the backend.
- A combined endpoint must survive one missing part: each section says how fresh it is, or that it failed.

**Costs we accept:** more endpoints, tied to screens. They go when the screen goes.

**Revisit when:** three or more screens ask for nearly the same combination.

Full reasoning: `VAULTS_ROOT/oralita_md/personal/note/NOTE_09_api-aggregate-vs-client-composition.md`.
