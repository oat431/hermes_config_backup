---
title: "Records Live in the Tracker"
tags: [decision, project-management]
created: 2026-12-21
owner: manager
audience: [manager, designer, worker, auditor, operator]
sources:
  - VAULTS_ROOT/document_template/24_Tier_Kits/00_Tier-Kits-Index.md
source_checked: 2026-12-21
---

# Records live in the tracker

**Decision:** tasks, issues, defects, change requests, meeting notes and work data stay in the tracker, usually GitHub Issues and Projects. Documents say where they are and hold milestone summaries only.

**Why:** these records change daily. A document that copies them is wrong by the end of the week, and two places to look means neither is trusted.

**Costs we accept:** the history depends on the tracker staying available. A client without access needs a summary. Meeting notes in issues are harder to browse than a folder.

**Doesn't cover:** decisions about the design (an ADR), approved scope (the spec), signed agreements, and the result at the end (`B5`). Those are documents.

**Revisit when:** a client's contract asks for the records as files, or a project has no tracker. The kit then offers a template for each.

Full reasoning: `VAULTS_ROOT/document_template/24_Tier_Kits/00_Tier-Kits-Index.md`, Principles. That page is still marked as a draft.
