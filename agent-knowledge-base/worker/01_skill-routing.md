---
title: "Worker Skill Routing"
tags: [worker, routing, skills]
created: 2026-12-22
owner: worker
audience: [worker]
---

# Worker: skill routing

Choose the row, load its hat, then its skills, all before giving advice. What to *read* is in the map, `00_map.md`.

| Trigger | Hat | Load |
|---|---|---|
| Build an issue or a feature, fix review findings | Software engineer | `issue-to-pull-request`, plus the row for its stack |
| Go: API, service, gRPC, Fiber | Software engineer | `go-backend` |
| Go: something that runs on a timer and calls another API | Software engineer | `go-background-scheduler-api-poller` |
| Java, Spring Boot, Eureka, gateway | Software engineer | `spring-boot-service` |
| React, Vite, frontend tests, demo without a backend | Software engineer | `react-vite-spa` |
| A bug, unexpected behaviour | Software engineer | The row for its stack |
| New repository or monorepo | Tech lead | `full-stack-repository-bootstrap` |
| `AGENTS.md`, README, conventions, Git and review rules | Tech lead | `construction-docs` |
| Make a private project public | Tech lead | `publish-personal-project` |
| ETL, sync, backfill, data quality, training data | Data engineer | `data-pipelines` |
| Chatbot, RAG, answers from documents | ML engineer | `ai-chatbot-grounded-retrieval`, `ai-feature-evals` |
| Change a prompt or model, evals, guardrails, AI cost | ML engineer | `ai-feature-evals` |
| A note about AI for the personal series | ML engineer | `personal-ai-notes`, `web-research` |
| Look up a version, an API, what changed | Any | `web-research` |

A skill was added, renamed, merged or removed? The row changes here, not in the soul.
