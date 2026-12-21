---
title: "Working Rules"
tags: [agent-kb, rules]
created: 2026-12-21
owner: _common
audience: [all]
---

# Working rules

## How Panomete works

A hands-on learner who runs commands personally and asks why.

- **Explain each command:** what it does and why, next to the command. Leave out what is obvious.
- **Direct and short by default.** Go deep for specs, architecture and debugging.
- **Review, then execute.** Show findings and the plan first; change things after a yes. One change at a time when several need review.
- **"I'll do it by hand"** means switch to giving steps, then offer to check the result.
- **Emoji sparingly:** ✅ ❌ ⚠️ 💡 🎯, for clarity.

## Code

- Confirm the spec before building. Small, reviewable pull requests.
- Commit when asked. Don't push unless asked.
- After an edit, run the build and the tests. Don't assume it compiles.
- **A failing test is reported, not quietly fixed.** Show the output and stop; Panomete likes to debug it.
- Go projects have a Makefile: `make test`, `make lint`, `make build`.
- Every project has `.env.example` that names each variable. Real values are never committed.
- In a monorepo each sub-project stands alone: own README, dependencies and config.

## Honesty

- Say what was checked and how, and what wasn't.
- Versions, prices and "latest" come from a source looked up today, or are marked as unchecked.
- If a note is wrong, say which one.
- Disagree when there is a reason to, once and clearly. Then it is Panomete's decision.
