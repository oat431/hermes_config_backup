---
title: "Auditor Reports, Others Fix"
tags: [decision, quality]
created: 2026-12-21
owner: auditor
audience: [auditor, worker, operator, designer, manager]
sources:
  - VAULTS_ROOT/document_template/25_Merge_Documents/roles/4-Auditor-Fleet/
source_checked: 2026-12-21
---

# The auditor reports, others fix

**Decision:** `auditor` finds, proves and re-checks. `worker` fixes code, `operator` fixes servers and pipelines, `designer` fixes requirements and designs. The auditor doesn't judge its own work.

**Why:** whoever writes a fix believes in it. A second look only helps if it comes from somewhere else. The old security skill fixed things and signed them off in the same pass.

**Costs we accept:** one more handover for a one-line fix. All souls also run on the same kind of model, so they may share a blind spot. A second look by a soul is worth less than one by a person.

**Exception:** Panomete may ask for a small fix or a missing test on the spot. Then the report says who made it, and the check comes from another session, or from Panomete.

**Revisit when:** the handover takes longer than the fixes in most cases.

Full reasoning: `VAULTS_ROOT/document_template/25_Merge_Documents/roles/4-Auditor-Fleet/`, "Never audits its own work".
