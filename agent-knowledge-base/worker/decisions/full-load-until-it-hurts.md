---
title: "Full Load Until It Hurts"
tags: [decision, data, pipeline]
created: 2026-12-22
owner: worker
audience: [worker]
sources:
  - VAULTS_ROOT/swe-knowledge/checklist/data-checklist/data.md
source_checked: 2026-12-22
---

# Full load until it hurts

**Decision:** a small dataset, up to about a million rows, is loaded completely each time. Loading only the changes starts when a full load is measurably too slow or too expensive.

**Why:** a full load is simple, repeats safely and can't miss a deleted row. Loading by "changed since" misses deletions and late rows unless extra work is done.

**Costs we accept:** more reading from the source than needed, so it runs when the source is quiet.

**Revisit when:** the load no longer fits into its time slot, the source suffers, or the data must be fresher than one load takes.
