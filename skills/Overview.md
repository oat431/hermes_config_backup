---
title: "Skills Overview"
tags: [hermes, skills, v2, index]
created: 2026-12-21
---

# Skills (v2)

The v2 skill library. Each skill exists once. All fleets have moved here, the main profile last (2026-12-22); only `sanctuarium` has no skills of its own yet. **None of them is installed in Hermes by being here.** Column "Built from": v1 is the old library, at commit `c840c86`.

| Folder | Holds |
|---|---|
| `hats/` | One skill per position: mission, how it decides, what it owns, what it must not do |
| `packs/` | Procedures, grouped by topic. A profile installs only the packs its routing table names (`agent-knowledge-base/<soul>/01_skill-routing.md`) |
| `shared/` | Skills every v2 soul installs |
| `bundles/<soul>/` | Slash commands that load a hat and its packs together |

Folder names are only for people; Hermes finds a skill by its `name`. The skill list shows roughly the first 60 characters of each description, so the trigger goes first.

## Operator

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-devops-engineer` | Deploys, pipelines, releases | v1 `devops` soul, R15 |
| `hat-site-reliability-engineer` | Outages, audits, backups | v1 `devops` soul (Homelab Mode), R16 |
| `hat-technical-writer` | Runbooks, logs, guides | R17, vault conventions |
| `hat-it-technician` | Own PC, phone, buying gear | New; not a kit position |
| `homelab-server-setup` | A server from bare metal | Six overlapping setup skills: three from the main profile, three archived |
| `homelab-server-recovery` | After a move, reboot or outage | Same name |
| `homelab-infra-audit` | Full audit, or readiness against a spec | Same name, plus the archived `homelab-management` |
| `homelab-microservice-deployment` | A new service | Same name; long sections moved to references |
| `docker-service-updates` | Update or remove a service | Same name |
| `keycloak-deployment` | Keycloak | `keycloak-deployment` and `keycloak-docker` |
| `hardware-ops` | Disks, heat, power, server moves, parts | New |
| `network-ops` | DNS, tunnel, Tailscale, Nginx, UFW | New, from references spread over four skills |
| `nginx-streaming-proxy` | Streams that stall | Same name (was under `ui-ux`) |
| `windows-pc-ops` | The Windows PC | `windows-pc-ops` and `windows-pc-audit` |
| `release-readiness-audit` | Judge a release or its checklist | Same name, plus the audit half of `devops-doc-authoring` |
| `devops-doc-authoring` | Write the documents | Same name, without the audit half |
| `android-phone-automation` | Phone over ADB | Same name. Pack `studio`: `artificium` will install it too |

Shared: `session-protocol` (new).

## Designer

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-business-analyst` | Requirements, stories, specs | v1 `product-owner` soul (analysis part), R03 |
| `hat-software-architect` | System shape, decisions, technology | v1 `full-stack` soul (architecture part), R04 |
| `hat-ux-designer` | Flows, screens, design system, brand | v1 `ui-ux` soul, R05 |
| `requirements-elicitation` | What to ask, in which order; provider and privacy traps | `po-requirements-elicitation`, `grill-me-requirements`, the interview half of `spec-document-elicitation` |
| `spec-authoring` | Write, change and migrate specs in the kit | `project-spec-authoring`, `software-specification`, `project-spec-docs`, the writing half of `spec-document-elicitation` |
| `spec-driven-design` | Architecture, ADRs, data, API, handoff | Same name |
| `technology-selection-trade-study` | Platform, vendor, build or buy | Same name |
| `obsidian-decision-note` | A general debate settled as a vault note | Same name |
| `ux-feature-design` | Flow, screens, states, usability check | New, from the v1 `ui-ux` soul and the kit |
| `figcraft-design-system` | Drawing in FigCraft | Same name, plus screens and the token layers from `penpot-mcp` |
| `branding-ci` | Brand rules | Same name; the state of the brand is now a fact in the knowledge base |
| `drawio-diagrams` | `.drawio` files | Same name |

Shared: `grill-me` (the interview technique, for every soul; absorbs `grill-with-docs`).

## Manager

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-product-manager` | What to build and why | v1 `product-owner` soul, R01 |
| `hat-project-manager` | Plan, risks, agreements, changes, closing | R02; v1 had no project manager |
| `product-brief` | Is it worth building? Success and kill criteria | New, from the v1 soul and the kit's `B1`; the business case came from `project-document-templates` |
| `product-prioritization` | What comes first, roadmap, saying no | New, from the v1 soul and the vault notes |
| `project-planning` | Milestones, estimates, risks, Gantt, replanning | The planning half of `requirements-to-backlog`, and the Gantt patterns from `project-document-templates` |
| `requirements-to-backlog` | Stories into GitHub issues | Same name |
| `change-and-closure` | Changed scope, agreements, outcome, closing or stopping | New, from the kit's `B3`, `B5` and `O3` |

## Auditor

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-qa-lead` | Test strategy, gates, the verdict | v1 `qa-engineer` soul, R10 |
| `hat-qa-engineer` | Cases, reviews, evidence | v1 `qa-engineer` soul, R11 |
| `hat-security-engineer` | Threats, security reviews | v1 `security-engineer` soul, R12 |
| `hat-compliance-officer` | Privacy, standards | v1 `security-engineer` soul (privacy part), R13 |
| `hat-safety-engineer` | Software that can hurt people | R14; v1 had none |
| `test-strategy` | What to test, how much, when | New, from the v1 soul and the vault notes |
| `release-verdict` | Release or not | New, from the v1 soul and the kit |
| `spec-driven-qa-authoring` | Test documents from specs | Same name |
| `spec-driven-code-review` | A PR against its spec | Same name |
| `pr-follow-up-review` | A PR after fixes | `github-pr-follow-up-review`, `github-pr-qa-followup` |
| `playwright-suite-health-review` | An inherited Playwright suite | Same name |
| `checklist-audit` | Review or write checklists | Same name, `checklist-review`, `project-launch-checklist` |
| `document-audit` | A document set against a standard | `evidence-based-document-audit` |
| `security-review-pass` | Security review of own systems | Same name |
| `threat-modeling` | What could go wrong, before building | New, from the v1 soul and a worked example |
| `privacy-regulatory-research` | Privacy law, PDPA first | Same name |
| `iso-standards-compliance-review` | Documents against ISO and IEEE | Same name (was under `educator`) |
| `tor-darkweb-exploration` | Legal reading over Tor | Same name |

## Worker

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-tech-lead` | Repositories, conventions, dependencies | v1 `full-stack` soul, R06 |
| `hat-software-engineer` | Features, bugs, tests | v1 `full-stack` soul, R07 |
| `hat-data-engineer` | Pipelines, data quality | v1 `data-engineer` soul, R08 |
| `hat-ml-engineer` | Language model features | v1 `llmops` soul, R09 |
| `issue-to-pull-request` | From an issue to an open pull request | A reference inside `full-stack-repository-bootstrap`, the GitHub notes of `go-fiber-api`, and the branch rules |
| `go-backend` | Go APIs and services | Six skills: `go-fiber-api`, `go-fiber-api-server`, `go-fiber-backend-development`, `go-backend-api`, `go-backend-service`, `go-hexagonal-api` |
| `go-background-scheduler-api-poller` | A Go job that calls another API on a timer | Same name |
| `spring-boot-service` | Spring Boot 4 | Two sets of notes inside `full-stack-repository-bootstrap` and `construction-docs` |
| `react-vite-spa` | React with Vite, tests, demo mode | Same name, plus the frontend notes of `go-fiber-api` |
| `full-stack-repository-bootstrap` | A new repository, setup only | Same name, plus the archived `full-stack-monorepo` |
| `construction-docs` | `AGENTS.md`, README, `CON-01` to `CON-04` | Same name, rewritten for the kit |
| `publish-personal-project` | Make a private project public | Same name (was under `data-engineer`) |
| `data-pipelines` | ETL, sync, data quality, backfills | New, from the v1 `data-engineer` soul and the vault notes |
| `ai-chatbot-grounded-retrieval` | A bot that answers from given facts | Same name, without the case study |
| `ai-feature-evals` | Measure an AI feature; change a prompt or model | New, from the v1 `llmops` soul, the vault notes and two references of the chatbot skill |
| `personal-ai-notes` | Notes for the personal AI series | Same name, plus a checking script |

Shared: `web-research` (was under `full-stack`; now for every soul).

## Selfhood

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-fitness-coach` | Training, food, check-ins | v1 `gym` soul |
| `hat-health-navigator` | Symptoms, clinics, coverage, health book | v1 `health-guide` soul |
| `hat-educator` | Lessons, exercises, courses, curriculum | v1 `educator` soul |
| `hat-book-summarizer` | Books and papers into notes | v1 `book-summarizer` soul |
| `hat-deck-builder` | Slides and talks | v1 `deck` soul |
| `fitness-coaching` | Programme, session, food target, return after a break | Same name, plus the thresholds of the soul |
| `weekly-training-review` | The weekly check-in | Same name |
| `thai-health-navigation` | Which door, coverage schemes, first aid, health book | Same name, plus the soul's ladder and book |
| `technical-book-summaries` | Technical and reference books | `oralita-book-sum-obs`, renamed |
| `narrative-book-summaries` | Biography, history, self-help, essays | Same name |
| `fiction-book-summaries` | Novels and series | Same name |
| `research-paper-summaries` | Papers and long reports | Same name |
| `educational-content-authoring` | One lesson, a guide, gaps, songs | Same name |
| `exercise-authoring` | Practice for existing notes | Same name |
| `self-learning-course-authoring` | A course for oneself | Same name |
| `curriculum-vault-authoring` | A school curriculum as a vault | Same name |
| `career-path-overlay-authoring` | The learning path of a role | Same name |
| `presentation-design` | Plan, design, build and check PowerPoint | Same name, `pptx-deck-series`, `presentation-from-vault` |
| `deckcraft-decks` | The same with DeckCraft | Same name, checked against version 0.20.0 |
| `slidev` | Slides in Markdown | Outside project; only the header is ours, plus three added references |
| `thai-translation-pipeline` | Many files into Thai | Same name |
| `doc-localization` | A team document in Thai | Same name (was under `qa`) |
| `bilingual-note-conversion` | Study notes change their main language | `educational-notes-bilingual`, `multilingual-note-conversion` |
| `kien-thai`, `kode-thai` | Natural Thai prose; checking it until clean | Outside project `chakrit/kien-thai`; only the header is ours |

The two outside skills `kien-thai` and `slidev` are longer than 200 lines, so the checker warns. They stay as their authors wrote them.

## Artificium

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-photo-artisan` | Editing, retouching, judging photos | v1 `photo-artisan` soul |
| `hat-audiophile` | Sound, gear, what not to buy | v1 `audiophile` soul |
| `hat-journey-writer` | Game logs, stories, critique, wishes | v1 `journey-writer` soul |
| `photo-editing` | The craft: order, retouching, people, export | New, from the v1 soul and the recipes in `lightcraft-mcp` |
| `lightcraft-mcp` | Driving LightCraft | Same name, rewritten and tested with 0.23.0 |
| `photocraft-mcp` | Driving PhotoCraft | New, tested with 0.24.6 |
| `personal-audio-guidance` | Set up, fix, EQ, buy or not | Same name, shorter, plus the buying rules of the soul |
| `android-phone-automation` | Audio settings on the phone | Shared with `operator` |
| `campaign-journal` | A game session written up | Same name, plus the interview and continuity rules of the soul |
| `wiki-lore-research` | What is canon | Same name, addresses checked again |
| `creative-writing` | Story, journal, essay, worldbuilding, translation | New, from the v1 soul and the vault's writing guides |
| `writing-practice-audit` | Honest critique | Same name |
| `wishes-snippet-library` | Ritual wishes | `wish-snippet-library` and `wishes-snippet-library`, plus a checking script |

The `language` pack is installed too.

## Praeceptor

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-career-coach` | Direction, CV, interviews, offers | v1 `career-coach` soul |
| `hat-financial-advisor` | Spending, safety fund, debt, tax | v1 `financial-advisor` soul |
| `career-coaching` | Where to, gaps, promotion, offer, stay or go | Same name, shorter, plus offer and raise |
| `career-artifact-prep` | CV, LinkedIn, cover letter, fact check, PDF | Same name, with both checklists and a tested build script |
| `interview-prep` | Preparing, rehearsing, reviewing | `interview-prep-coaching`, `interview-answer-cards`, and the interview parts of the two above |
| `job-hunting-loop-repo` | Running or changing the search loop | Same name; the repository's `AGENTS.md` leads |
| `online-profile-cards` | GitHub profile, character sheet | Same name |
| `occupation-vault-authoring` | A job described for `occupation-knowledge` | Same name, plus `career-guidance-authoring` |
| `money-roadmap` | Phases, money book, "can I afford it?" | New, from the v1 soul and the finance templates |

`money-roadmap` brings a blank spreadsheet, `templates/money-book.xlsx`. The filled copy lives outside every repository. `career-path-vault-authoring` was the same job as `career-path-overlay-authoring` (section Selfhood) and is merged into it. The `language` pack is installed too.

## Main

| Skill | Pack | Use it for | Built from (v1) |
|---|---|---|---|
| `soul-creator` | `hermes-admin` | Make, review, adapt and install a soul | `hermes-soul-maintenance`, the soul parts of `hermes-profile-setup`, plan note 11 |
| `hermes-profile-setup` | `hermes-admin` | Profiles, model, memory, retiring a profile | Same name, from 449 lines to a short text |
| `hermes-setup-replication` | `hermes-admin` | New computer; save live skills here | Same name, `skill-backup-workflow` |
| `hermes-web-backends` | `hermes-admin` | Search and page reading | Same name, checked against today's Hermes |
| `hermes-mcp-setup` | `hermes-admin` | Add a tool server, start it only when needed | `mcp-server-patterns`, `hermes-mcp-lazy-ttl-fix` |
| `hermes-mcp-diagnosis` | `hermes-admin` | A tool server is down or outdated | Same name |
| `artcraft-mcp-wiring` | `hermes-admin` | Connect the ArtCraft programs | Same name |
| `skill-library-maintenance` | `hermes-admin` | Find, write, improve and merge skills | Same name, `find-skills` |

## Vaults, templates and PDF

Used by several souls. The routing tables say which.

| Skill | Pack | Use it for | Built from (v1) |
|---|---|---|---|
| `vault-building` | `vault` | Build a vault or fill missing notes | `obsidian-vault-builder`, `obsidian-vault-filling`, `vault-completion`, `knowledge-vault-scaffolding` |
| `vault-audit` | `vault` | Links, gaps, outdated notes: look and report | `obsidian-vault-audit`, `knowledge-vault-audit`, `knowledge-vault-curation`, `obsidian-vault-maintenance` |
| `vault-reorganising` | `vault` | Rename, move, split, tag | `obsidian-vault-restructuring`, `vault-restructuring` |
| `note-authoring` | `vault` | Write a note or a README | `obsidian-note-authoring`, `vault-readme-enhance` |
| `note-cleanup` | `vault` | Odd characters, dashes, leftover markup | `note-plaintext-cleanup`, `vault-note-cleanup` |
| `mermaid-check` | `vault` | A diagram doesn't show | `mermaid-render-validation` |
| `document-templates` | `spec-and-docs` | Find, write and change document templates | `project-document-templates`, `md-project-document-templates`, `document-template-authoring`, `bok-essential-documents`, `template-library-audit-and-rebuild` |
| `pdf-authoring` | `writing` | Make and finish a PDF | Same name |

## Left out on purpose

Still in Git history, at commit `c840c86`.

| v1 item | Why |
|---|---|
| `homelab-microservice-deployment/references/penpot.md` | Penpot was removed on 2026-12-10 |
| `homelab-infra-audit/templates/realm-template.json` | Second copy of the realm template; `keycloak-deployment` keeps one |
| `homelab-infra-audit/references/ssh-audit-script.sh` | Near-identical to `scripts/ssh-audit-probe.sh` |
| `homelab-microservice-deployment/references/keycloak-pitfalls.md` | Covered by `keycloak-deployment` |
| Port table in `homelab-microservice-deployment` | A fact, not a procedure. It lives in the registry note |
| Machine profile in `windows-pc-ops` | Same reason; it is in the operator's facts |
| `penpot-mcp` | FigCraft replaced Penpot. Its proxy lessons are in `nginx-streaming-proxy`, its token layers in `figcraft-design-system` |
| `panomete-infra.md` (requirements) | A July 2026 snapshot of the server. The registry is current |
| Case studies of single projects | Their lessons are in the skills; the stories, and names of clients, viewers and channels, are not |
| Copies of the same Go, MongoDB and gRPC notes | Up to three versions existed. One is left, and its examples were compiled or run |
| Curriculum tables with Thai grade placements | The vault's own audits found wrong grades in them. The skill points to the checked maps instead |
| Full song lyrics in lesson notes | Copyright. Lessons quote a few lines and link to the rest |
| Helper code and palettes for slides, in five places | One kit is left: `presentation-design/scripts/deck_kit.py`, tested by building a deck |
| Audio references for the Xiaomi Buds and the MX1 with the D1 | The vault's setup notes cover both in more detail. The skill points there |
| Session notes in `writing-practice-audit` | A diary of one day, with a server address. Its lessons are in the skill |
| Notes about the old `F:` drive and quirks of old tool versions | No longer true |
| The branch strategy inside the implementation plan | `CON-02-Git-Workflow` owns it; the plan links there |
| Personal examples in the career skills | Employers, colleagues' work, pay, a phone number. The facts are in the private career vault |
| Salary ranges for 2024 and 2025 | No source, and old. Two dated public sources instead |
| The investing order with named funds and a share for crypto | That is product advice. The skill gives a rule: broad, cheap, speculative last and tiny |
| Five guides to single occupations, and five repair scripts | The finished notes are in `occupation-knowledge`; the scripts belonged to the old folder |
| `yuanbao` | A chat platform that left Hermes. It can be added again from its catalogue |
| `find-skills` | Somebody else's skill, still in the registry. The method is in `skill-library-maintenance` |
| `hermes-desktop-plugins` | Hermes ships its own, newer version |
| Template patterns per field (architecture, security, testing, data, UX) | The template library holds the finished templates |
| Copies of the SearXNG files | They are in `Hermes-Setup-Install.md` |
| The old main soul and `profile-registry.md` | Replaced by `souls/main/main-soul.md` and `agent-knowledge-base/main/facts/fleet-registry.md` |
| Paths into `project_spec` | That folder is gone. The kit replaces it; `spec-authoring` keeps the mapping |

Backlog and phase plans went to the manager's skills. The framework defaults from `project-launch-checklist` are a fact now: `agent-knowledge-base/designer/facts/stack-preferences.md`. Two files went to skills that will belong to other souls: the template library audits to `document-templates`, and the challenge dry-run to `interview-prep`.

Addresses are replaced by placeholders such as `<server-lan-ip>`, so the skills work for anyone's server. The real values are in `agent-knowledge-base/operator/facts/`.
