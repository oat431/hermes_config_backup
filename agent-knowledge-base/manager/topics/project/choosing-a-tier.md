---
title: "Choosing a Tier"
tags: [project, tier, card]
created: 2026-12-21
owner: manager
audience: [manager, designer, worker, auditor, operator]
sources:
  - VAULTS_ROOT/swe-knowledge/checklist/release-checklist/release.md
  - VAULTS_ROOT/document_template/24_Tier_Kits/00_Tier-Kits-Index.md
source_checked: 2026-12-21
---

# Choosing a tier

The tier decides how many documents and checks a project gets. Ask in this order and stop at the first match.

| # | Question | Yes means |
|---|---|---|
| 1 | Throwaway, or exploring? | **T1**. Testers other than you, or it might become real: **T2** |
| 2 | Users are only colleagues? | **T3** |
| 3 | No paying users, and no revenue depends on it? | **T4** |
| 4 | One service and under 1,000 users? | **T4** |
| 5 | Not enterprise, high-stakes or regulated? | **T5** |
| 6 | Failure would not cause severe harm? | **T6** |
| 7 | Otherwise | **T7** |

| Tier | Fixed files | Per feature |
|---|---|---|
| T1 | 2 | none |
| T2 | 6 | 1 |
| T3 | 11 | 1 |
| T4 | 18 | 3, plus security if sensitive |
| T5 | 19 | same |

**Homelab apps:** one user is still a real user if the data matters. An app only Panomete uses fits T2 while it is being tried, and T3 once it is relied on. This line is a suggestion; the source doesn't cover that case.

- Choose for today. Moving up only switches on more sections; nothing gets restructured.
- **Data can raise the bar without raising the tier.** Personal, health or money data brings in `auditor` at any size.
- Write the tier and the reason in `B1` §3, with what was skipped.

Move up when something real changes: other people start using it, someone pays, or you decide to keep the prototype's code.
