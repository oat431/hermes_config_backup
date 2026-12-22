---
title: "Simplest AI That Works"
tags: [decision, ai, architecture]
created: 2026-12-22
owner: worker
audience: [worker, designer]
sources:
  - VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/18_Applied_AI_Engineer/01_LLM_Application_Patterns/06_Pattern_Selection_and_Fallback_Design.md
source_checked: 2026-12-22
---

# Simplest AI that works

**Decision:** start at the lowest step and climb only when it fails a measurement.

1. Ordinary code, no model
2. The facts in the prompt
3. Search first, then answer (RAG)
4. The model calls tools
5. An agent loop

**Why:** each step adds cost, waiting time and new ways to fail, and makes testing harder. "Agents are modern" isn't a measurement.

**Costs we accept:** sometimes we build a step and replace it a month later. By then the eval cases exist, and they are the valuable part.

**Where:** the choice and its numbers go into an ADR, together with what happens when the model fails.

**Revisit when:** the eval set shows that a lower step misses the target, or a higher one gets as cheap and as testable.

Full reasoning: `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/18_Applied_AI_Engineer/01_LLM_Application_Patterns/06_Pattern_Selection_and_Fallback_Design.md`.
