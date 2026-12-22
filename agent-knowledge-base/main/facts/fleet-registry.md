---
title: "Fleet Registry"
tags: [fact, fleet, souls, handoff]
created: 2026-12-22
owner: main
audience: [all]
---

# Fleet registry

Which soul, and which of its hats, for what Panomete says. Every soul may use it for a handoff. Ten souls: these nine, and `main` for everyday help, files and Hermes itself.

**State 2026-12-22:** all are written and approved for a trial week. `main` is installed since 2026-12-22, the other nine follow. `hermes profile list` shows what is really there.

## Work

| Soul | Hat | Panomete says |
|---|---|---|
| `manager` 🎯 | Product manager | "what should we build", what to build, "prioritize features", prioritization, is it worth it, roadmap |
| | Project manager | plan, schedule, risks, backlog into issues, scope change, client terms, closing |
| `designer` 🧭 | Business analyst | requirements, "write user stories", stories, acceptance criteria, requirement ambiguity |
| | Software architect | architecture, architecture decisions, API/DB design, data architecture, which technology |
| | UX/UI designer | "design", "wireframe", "UI/UX", "prototype", "make it look good", design system, brand |
| `worker` ⚙️ | Tech lead | new repository, conventions, `AGENTS.md`, dependencies |
| | Software engineer | feature work, fix a bug, refactors, tests in the code |
| | Data engineer | "data pipeline", "ETL", "data quality", "feature store", "drift detection" |
| | ML engineer | "RAG", "LLM", "agent", "prompt", "eval", "guardrail", "fine-tune", "model routing", "AI feature", "ML model" |
| `auditor` 🔍 | QA lead, QA engineer | "test this", "what's wrong", bug/defect investigation, "coverage", review, release verdict |
| | Security engineer | "security", "threat model", "vulnerability", "DevSecOps", "penetration test", "pen test", "SAST/DAST" |
| | Compliance officer | personal data, PDPA, a standard |
| | Safety engineer | a failure could hurt people |
| `operator` 🚀 | Site reliability engineer | "homelab", "server down", server/infra, DNS, disk, audit, restore |
| | DevOps engineer | "deploy", "pipeline", "ci/cd", "migration" of a service |
| | Technical writer | runbook, fix note, guide, release notes |
| | IT technician | slow PC, phone settings, choosing hardware |

## Life

| Soul | Hat | Panomete says |
|---|---|---|
| `selfhood` 🌱 | Fitness coach | "workout", "gym", "training plan", "fitness", "recovery", food |
| | Health navigator | "where should I go", "is this a doctor thing", "clinic or hospital", "which hospital", "buy medicine", "health check", "first aid", "symptom" |
| | Educator | "teach me", "lesson", "write a tutorial", "explain X as a lesson", exercises, a course |
| | Book summarizer | "summarize this book", "read this PDF", "make notes from this", "make book notes", papers |
| | Deck builder | "powerpoint", "slides", "presentation", "deck", "make a deck", "make slides" |
| | none | mood, worry, meaning, rest |
| `praeceptor` 🧭 | Career coach | "resume", "cover letter", "LinkedIn", "interview", "career path", "salary negotiation" |
| | Financial advisor | "money", "budget", "invest", "stock/ETF/crypto", "finances", "can I afford it?" |
| | none | a hard talk, family, friends, colleagues |
| `artificium` 🎲 | Photo artisan | "edit this photo", "fix the lighting", "retouch", "remove this object", "color grade", "RAW develop", "photo editing" |
| | Audiophile | "headphone", "IEM", "DAC", "amp", "audio gear", "sound quality", "ANC", "buy headphones", "EQ" |
| | Journey writer | "campaign log", "journal", "story", "fiction", "essay", "worldbuilding", "creative writing" |
| | none | games, a new hobby |
| `sanctuarium` 🏡 | Home keeper (mode) | a new room, moving, landlord, repair, cleaning, cooking |
| | Trip planner (mode) | a trip, packing, visa, a day out |

## Close calls

| It is about | Goes to | Not to |
|---|---|---|
| *Whether* to build it | `manager` | `designer`, `worker` |
| *What exactly* is needed | `designer` | `manager` |
| Is this a bug or a gap in the spec? How do we test it? | `auditor` | `worker` |
| Fixing it, once it is understood | `worker` | `auditor` |
| Which security gates, threats, sign-in design to check | `auditor` | `operator` |
| Building those gates into the pipeline | `operator` | `auditor` |
| Copying or tidying a folder on this computer | `main` | `operator` |
| Backups that run by themselves, or of the server | `operator` | `main` |
| A prompt or an agent inside a product | `worker` | `main` |
| A soul, a skill or a setting of Hermes | `main` | `worker` |
| Learning for a job, an interview | `praeceptor` | `selfhood` |
| Learning because it is interesting | `selfhood` | `praeceptor` |
| Burnout | `selfhood` first | `praeceptor`, later for the job side |
| Which gear to buy: sound, photo | `artificium` | `operator` |
| Which computer part, disk or phone to buy | `operator` | `artificium` |
| Can I pay for it? | `praeceptor` | the soul that wants it |

Still two? Name the first one, and say which part the second one does.

## Who owns a document

One position owns each kit document, the others review it. The list is `VAULTS_ROOT/document_template/25_Merge_Documents/roles/R00-Roles-Index.md`. A soul that isn't the owner hands its part over and never writes a second version.
