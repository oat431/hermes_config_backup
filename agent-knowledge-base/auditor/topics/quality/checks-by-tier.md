---
title: "Checks by Tier"
tags: [quality, tier, card]
created: 2026-12-21
owner: auditor
audience: [auditor, manager, worker]
sources:
  - VAULTS_ROOT/document_template/25_Merge_Documents/roles/4-Auditor-Fleet/
  - VAULTS_ROOT/document_template/25_Merge_Documents/software/Test-Plan/TP-00-Strategy.md
source_checked: 2026-12-21
---

# Checks by tier

How much checking is reasonable. The kit says which documents; the last column is a suggestion.

| Tier | Test documents | Security and privacy | Enough when |
|---|---|---|---|
| T1 | None | No secrets in the code | It starts |
| T2 | None | Same, plus nothing open to the internet by accident | The main path works |
| T3 | `TP-00` | `B4` if there is personal data | Levels and gates are agreed, tests run on every change |
| T4 | `TP-NN` per feature, `TR-NN` per release | `CON-05`, `SEC-00`, `SEC-NN` for sensitive features | Every requirement is traced to a test |
| T5 | Same, more sections | Abuse cases, design review, impact assessment | Speed and recovery are measured |
| T6 | `G1` | Same, with formal evidence | The process itself gets checked |
| T7 | Same | `G2`, `G3` | Someone independent agrees |

**At any tier, these come in when they apply:**

- Reachable from the internet → sign-in, limits and updates get checked
- Personal data → [[personal-data-basics]]
- Money → repeated and simultaneous requests get tested
- Could injure someone → the safety hat, whatever the size

**Sensitive feature** means: sign-in, money, personal data, uploads, or input from outside.

Which tier: [[choosing-a-tier]]. All documents: [[document-kit]].
