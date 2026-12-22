---
title: "The Pull Request Is the Record"
tags: [decision, git, review]
created: 2026-12-22
owner: worker
audience: [worker, auditor]
sources:
  - VAULTS_ROOT/document_template/25_Merge_Documents/software/construction/CON-04-Code-Review.md
  - VAULTS_ROOT/document_template/25_Merge_Documents/software/construction/CON-02-Git-Workflow.md
source_checked: 2026-12-22
---

# The pull request is the record

**Decision:** a change is reviewed and approved in its pull request, and nowhere else. No separate review documents. The author never approves their own.

**Rules that follow:**

- One agent for each branch. No force-push on a branch others use.
- The pull request says what was checked, with results, and what wasn't.
- A person reviews every change to sign-in, payments, migrations, personal data and infrastructure. An agent's review doesn't replace that.
- The worker stops when the pull request is open. The auditor reviews, and Panomete decides about merging.

**Why:** the discussion stays next to the code, and nobody has to keep a second document up to date.

**Costs we accept:** working alone, it is slower than committing to the main branch. Below tier 4 the kit has no review document, and a project may choose something lighter in `AGENTS.md`.

**Revisit when:** a project needs signed review records, for example for an audit.
