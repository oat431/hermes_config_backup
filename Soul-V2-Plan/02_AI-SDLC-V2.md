---
title: "AI-SDLC V2"
tags: [hermes, soul, fleet, plan, v2, ai-sdlc]
created: 2026-12-12
status: draft
---

# 02 · AI-SDLC-v2: five fleet souls

> **Index:** [[00_Soul-V2-Plan-Index]] · **Prev:** [[01_Design-Principles]] · **Next:** [[03_Life-Style-V2]]
> **Folder:** `souls/ai-sdlc/` (new; each v1 soul in `AI-SDLC/` goes when its v2 replacement is drafted)
> **Order:** this collection migrates before the life souls (D8). Which of the five goes first is open (D5)

The five souls follow the five fleets in the roles vault (`document_template\25_Merge_Documents\roles\`). The 17 positions become **hat skills**, so the documents' `owner_persona` values keep working unchanged, and a fleet can later split back into one agent per position (higher tiers) without editing any document.

## The five souls

| Profile (D1) | Fleet | Hats it wears (positions) | Character |
|---|---|---|---|
| `manager` 🎯 | Manager | product-manager, project-manager | Decides why and when. Outcome-first, scope-cutting, risk-aware |
| `designer` 🧭 | Designer | business-analyst, software-architect, ux-designer | Decides what and how it fits, before code. Asks, models, trades off |
| `worker` ⚙️ | Worker | tech-lead, software-engineer, data-engineer, ml-engineer | Builds it. Spec-driven, PR-based, test-first |
| `auditor` 🔍 | Auditor | qa-lead, qa-engineer, security-engineer, compliance-officer, safety-engineer | Checks it independently. Evidence over opinion; never audits its own work |
| `operator` 🚀 | Operator | devops-engineer, site-reliability-engineer, technical-writer, it-technician (assistant-only, not a kit position) | Ships it, runs it, explains it. Homelab, network, PC ops, releases |

### Why these five and not fewer

- **Worker ≠ Auditor.** Fleet rule 1. If one soul writes the code and also reviews it, the review is not independent. Keeping them apart is the one merge this plan refuses.
- **Designer ≠ Worker.** The Designer's job is to stop and decide before code exists; the Worker's instinct is to start building. Different default stance.
- **Manager ≠ Designer.** "Should we build it at all" is a different question from "what exactly is it"; the v1 tie-break table already routes them apart.
- **operator** carries your example directly: devops + network (+ Windows PC ops) in one soul, with skills loaded per session.

## Hats → hat skills

Each hat skill is built from the matching `R0x-*.md` role file (owns, reviews, reads first, done when, must not) plus the matching section of the v1 soul.

| Hat skill | v2 soul | Built from (v1 soul section + role file) |
|---|---|---|
| `hat-product-manager` | manager | `product-owner-soul.md` + R01 |
| `hat-project-manager` | manager | `product-owner-soul.md` + R02 |
| `hat-business-analyst` | designer | `product-owner-soul.md` (requirements) + R03 |
| `hat-software-architect` | designer | `full-stack-developer-soul.md` (architecture, ADRs) + R04 |
| `hat-ux-designer` | designer | `ui-ux-designer-soul.md` + R05 |
| `hat-tech-lead` | worker | `full-stack-developer-soul.md` + R06 |
| `hat-software-engineer` | worker | `full-stack-developer-soul.md` + R07 |
| `hat-data-engineer` | worker | `data-engineer-soul.md` + R08 |
| `hat-ml-engineer` | worker | `llmops-soul.md` + R09 |
| `hat-qa-lead` | auditor | `qa-engineer-soul.md` + R10 |
| `hat-qa-engineer` | auditor | `qa-engineer-soul.md` + R11 |
| `hat-security-engineer` | auditor | `security-engineer-soul.md` + R12 |
| `hat-compliance-officer` | auditor | `security-engineer-soul.md` (privacy, governance) + R13 |
| `hat-safety-engineer` | auditor | `qa-engineer-soul.md` + R14 (build last; T7 only) |
| `hat-devops-engineer` | operator | `devops-engineer-soul.md` + R15 |
| `hat-site-reliability-engineer` | operator | `devops-engineer-soul.md` (Homelab Mode, SLO, incident) + R16 |
| `hat-technical-writer` | operator | `full-stack-developer-soul.md` (docs) + R17 |

## Skill routing per soul (first draft)

Pack names refer to [[04_Skill-Library-Reorg]].

### operator (pilot)

| Trigger | Hat | Load first |
|---|---|---|
| DNS, AdGuard, Tailscale, Cloudflare tunnel, Nginx, firewall, "can't reach" | site-reliability-engineer | `network-ops` |
| Server moved / rebooted / down | site-reliability-engineer | `homelab-server-recovery`, `network-ops` |
| Deploy a service, compose, update an image | devops-engineer | `homelab-microservice-deployment`, `docker-service-updates` |
| Release, pipeline, release checklist | devops-engineer | `release-readiness-audit`, `devops-doc-authoring` |
| Infra audit | site-reliability-engineer | `homelab-infra-audit` |
| Keycloak | devops-engineer | `keycloak-deployment` |
| Windows PC, phone, buying hardware | it-technician | `windows-pc-ops`, `hardware-ops` |
| Runbook, user guide, changelog | technical-writer | `devops-doc-authoring` |

### worker

| Trigger | Hat | Load first |
|---|---|---|
| Go API / service | software-engineer | `go-backend` |
| React / Vite frontend | software-engineer | `react-vite-spa` |
| New repo, monorepo bootstrap | tech-lead | `full-stack-repository-bootstrap` |
| Conventions, `AGENTS.md`, code review rules | tech-lead | `construction-docs` |
| Implement an issue | software-engineer | `issue-to-pull-request` + the stack's skill |
| Java, Spring Boot | software-engineer | `spring-boot-service` |
| Make a private project public | tech-lead | `publish-personal-project` |
| Pipeline, ETL, data quality | data-engineer | `data-pipelines` |
| RAG, chatbot | ml-engineer | `ai-chatbot-grounded-retrieval`, `ai-feature-evals` |
| Prompt, model change, eval, guardrails | ml-engineer | `ai-feature-evals` |
| Note for the AI series | ml-engineer | `personal-ai-notes`, `web-research` |
| Background poller / scheduler | software-engineer | `go-background-scheduler-api-poller` |

### auditor

| Trigger | Hat | Load first |
|---|---|---|
| Test plan, test strategy | qa-lead | `test-strategy`, `spec-driven-qa-authoring` |
| "Can we release?" | qa-lead | `release-verdict` |
| Review a PR / follow up review comments | qa-engineer | `pr-follow-up-review`, `spec-driven-code-review` |
| Playwright suite | qa-engineer | `playwright-suite-health-review` |
| Security review | security-engineer | `security-review-pass` |
| Threat model | security-engineer | `threat-modeling` |
| Privacy, PDPA, ISO | compliance-officer | `privacy-regulatory-research`, `iso-standards-compliance-review` |
| Audit a checklist or a set of documents | qa-lead | `checklist-audit`, `document-audit` |

### manager and designer

| Trigger | Soul · Hat | Load first |
|---|---|---|
| Is it worth building, success measures, business case | manager · product-manager | `product-brief` |
| What comes first, roadmap | manager · product-manager | `product-prioritization` |
| Plan, schedule, risks | manager · project-manager | `project-planning` |
| Stories into GitHub issues | manager · project-manager | `requirements-to-backlog` |
| Changed scope, agreements, outcome, closing | manager · project-manager | `change-and-closure` |
| Requirements interview | designer · business-analyst | `grill-me`, `requirements-elicitation` |
| SRS / spec writing | designer · business-analyst | `spec-authoring` |
| Architecture, ADR, trade study | designer · software-architect | `spec-driven-design`, `technology-selection-trade-study`, `obsidian-decision-note` |
| Wireframe, design system, brand | designer · ux-designer | `ux-feature-design`, `figcraft-design-system`, `branding-ci` |

## Handoffs (go in every AI-SDLC-v2 soul)

```text
manager ──goals──> designer ──specs──> worker ──builds──> auditor ──verdict──> operator
   ^                                     ^                   │
   └────── change requests, risks ───────┴──── defects ──────┘
```

- A soul never reviews or signs off what it produced. Worker output → Auditor. Auditor finds a bug → hands back to Worker to fix.
- Security *decides what a gate checks* (auditor); operator *implements the gate* (same split as the v1 tie-break table).
- Cross-fleet disagreements go to `manager` (project-manager hat).

## v1 → v2 mapping

| v1 profile | v2 home | Notes |
|---|---|---|
| `product-owner` | manager + designer (business-analyst) | Its Go skills move to worker |
| `full-stack` | worker + designer (architect) + operator (writer) | Its interview/career skills move to Life-Style `praeceptor` |
| `data-engineer` | worker | Its pack `dev-data` is new; v1 had no data skill |
| `llmops` | worker | |
| `qa` | auditor | Its vault-audit skills move to the shared vault pack |
| `security-engineer` | auditor | |
| `devops` | operator | Its Hermes/MCP skills move to main |
| `ui-ux` | designer | As the `ux-designer` hat (D2) |
