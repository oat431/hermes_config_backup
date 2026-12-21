---
title: "Document Kit"
tags: [fact, spec, kit]
created: 2026-12-21
owner: designer
audience: [designer, worker, auditor, manager, operator]
sources:
  - VAULTS_ROOT/document_template/25_Merge_Documents/00_Merge-Documents-Index.md
source_checked: 2026-12-21
---

# The document kit

The set of documents Panomete's software projects use. Source: `VAULTS_ROOT/document_template/25_Merge_Documents/00_Merge-Documents-Index.md`. The index wins over this card.

| | |
|---|---|
| Finished copy to start from | `F:/projects/agents-driven-projects-template`, folder `docs/` |
| Shape | `business/`, `software/`, `ops/`, `roles/` |
| `XX-00` | Index and shared rules. `XX-NN` is one feature |
| Same number everywhere | `SRS-03`, `SDD-03`, `UX-03`, `TP-03` are the same feature |
| Size | Tiers T1 (experiment) to T7. The tier decides which files and sections exist |

**Order for a feature:** `SRS-NN`, then `SDD-NN` and `UX-NN` side by side, then `TP-NN`, then `SEC-NN`. Each starts when what it reads is at least in `Review`.

**Who writes what:** `designer` writes SRS, `SDD-00`, ADRs and UX. `worker` writes `SDD-NN`. `auditor` writes TP and SEC. One owner per file; everyone else comments.

**Older projects** use numbered files (`011_…` to `072_…`). They stay that way until Panomete asks for a move. The template folder that layout came from no longer exists.
