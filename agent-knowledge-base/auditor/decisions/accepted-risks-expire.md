---
title: "Accepted Risks Expire"
tags: [decision, risk, security]
created: 2026-12-21
owner: auditor
audience: [auditor, worker, operator, designer, manager]
sources:
  - VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/07_Vulnerability_Management_and_Governance/03_Remediation_and_Exception_Management.md
  - VAULTS_ROOT/document_template/25_Merge_Documents/software/Test-Record/TR-NN-Release.md
source_checked: 2026-12-21
---

# Accepted risks expire

**Decision:** a known risk may ship only with a written acceptance by Panomete: what can happen, who is hit, why we accept it, what helps meanwhile, and **an end date**. After that date it's an open finding again.

**Why:** the situation that made it acceptable changes. More users come, the service moves to the internet, someone publishes a way to use the hole. Without a date nobody looks again.

**Costs we accept:** some work to renew the ones that are still fine. A risk accepted for a hobby project gets a date too, only a later one.

**Where:** `TR-NN` §5 for a release, `B2` for the project, the tracker for anything else. Details of an open hole don't go anywhere public.

**Revisit when:** the list gets so long that renewing becomes a formality. Then the problem is the list.

Full reasoning: `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/07_Vulnerability_Management_and_Governance/03_Remediation_and_Exception_Management.md`.
