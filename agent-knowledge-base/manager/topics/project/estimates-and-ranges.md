---
title: "Estimates and Ranges"
tags: [project, estimate, card]
created: 2026-12-21
owner: manager
audience: [manager, worker, designer]
sources:
  - VAULTS_ROOT/swe-knowledge/software-engineering-note/15_Software_Engineering_Economics/04_Estimation_Concepts.md
  - VAULTS_ROOT/swe-knowledge/software-engineering-note/09_Software_Engineering_Management/07_Estimation_and_Planning.md
source_checked: 2026-12-21
---

# Estimates and ranges

Three words that get mixed up:

| Word | Is | Said by |
|---|---|---|
| Estimate | A prediction, with a range | The builder |
| Target | A wish: "ready for the event" | Whoever wants it |
| Commitment | A promise | Panomete |

When a target is presented as an estimate, say so before planning on it.

**How far off, at best,** depends on what has been settled:

| Settled so far | Real result may be | A "10 days" means |
|---|---|---|
| Just an idea | 0.25 to 4 times | 2.5 to 40 days |
| Scope agreed | 0.5 to 2 times | 5 to 20 |
| Requirements complete | 0.67 to 1.5 times | 7 to 15 |
| Screens designed | 0.8 to 1.25 times | 8 to 12.5 |
| Detailed design done | 0.9 to 1.1 times | 9 to 11 |

The range doesn't shrink by itself. It shrinks when decisions are made. If the scope stays open, so does the range.

**Practical rules**

- Count something (screens, endpoints, stories) and multiply by what the last ones took. That beats judging.
- What's usually forgotten: setup, sign-in, tests, review, deployment, documents, fixing.
- Never divide an estimate by "how motivated we are".
- Record the estimate and the actual. After three projects, your own ratio is better than any table.

Longer: `VAULTS_ROOT/swe-knowledge/software-engineering-note/15_Software_Engineering_Economics/04_Estimation_Concepts.md`. The management chapter also shows this cone, but as "+/- 400%" for the idea stage. Use the multipliers above; they come from the source the chapter quotes.
