---
title: "Skill Library Reorg"
tags: [hermes, skills, plan, v2, cleanup]
created: 2026-12-12
status: done
---

# 04 · Skill Library Reorg

> **Index:** [[00_Soul-V2-Plan-Index]] · **Prev:** [[03_Life-Style-V2]] · **Next:** [[05_Rollout-and-Validation]]

V2 souls share skills across what used to be separate profiles, so skills must be organized **by domain, not by the profile that wrote them**. This is the biggest piece of work in the plan, and it pays off for v1 too.

## 1. New layout: `skills/`

✅ **Finished 2026-12-22.** Everything below is how it was done. What came from where is in `skills/Overview.md`.

**Move, don't copy (changed 2026-12-21).** Skills moved from `workflow/` into `skills/packs/` and were changed there, one fleet at a time. The full v1 is always at commit `c840c86`.

For each fleet:

1. List its v1 skills and what refers to them.
2. `git mv` each skill to its pack, then edit it to meet the quality bar in §6. Git keeps the history of a moved file.
3. Merging several into one: move the best one, fold the others in, then `git rm` them.
4. **Before any `git rm`, compare line by line** and carry over what is unique. In the operator's cleanup this found about a dozen lessons the rewrite had dropped.
5. Remove the fleet's v1 souls once the v2 soul is drafted.
6. Fix `workflow/Overview.md`, `Hermes-Setup-Install.md` and `skills/Overview.md`, then run both checkers.

Skills in a v1 folder that belong elsewhere go straight to their final pack (§3).

```text
skills/
├── hats/                      # 17 SDLC positions + life modes (new; extracted from v1 souls)
│   ├── hat-site-reliability-engineer/
│   └── hat-fitness-coach/ ...
├── packs/
│   ├── ops-homelab/           # homelab-*, docker-service-updates, keycloak-deployment
│   ├── ops-network/           # network-ops (new), nginx-streaming-proxy
│   ├── ops-windows/           # windows-pc-ops
│   ├── ops-release/           # release-readiness-audit, devops-doc-authoring
│   ├── dev-go/                # go-backend (merged), go-background-scheduler-api-poller
│   ├── dev-java/              # spring-boot-service (new)
│   ├── dev-web/               # react-vite-spa
│   ├── dev-workflow/          # full-stack-repository-bootstrap, issue-to-pull-request, publish-personal-project
│   ├── dev-data/              # data-pipelines (new)
│   ├── dev-ai/                # ai-chatbot-grounded-retrieval, ai-feature-evals (new), personal-ai-notes
│   ├── product-and-project/   # product-brief, prioritization, planning, backlog, change and closure
│   ├── spec-and-docs/         # project specs, templates, construction-docs, ADRs
│   ├── qa-and-review/         # test strategy, code review, PR follow-up, verdict, checklists
│   ├── security-compliance/   # security review, threat model, privacy, ISO
│   ├── design/                # ux-feature-design (new), figcraft, branding-ci, drawio-diagrams
│   ├── vault/                 # all Obsidian vault build/fill/audit/maintain skills (merged)
│   ├── language/              # kien-thai, kode-thai, thai-translation-pipeline, bilingual, localization
│   ├── learning/              # book summaries, curriculum, lessons, exercises
│   ├── presentation/          # presentation-design, deckcraft-decks, pptx-deck-series, slidev
│   ├── career/                # coaching, artifacts, interview prep (merged), job-hunting-loop-repo
│   ├── wellbeing/             # fitness-coaching, weekly-training-review, thai-health-navigation
│   ├── studio/                # lightcraft-mcp, personal-audio-guidance, android-phone-automation
│   ├── writing/               # campaign-journal, wiki-lore-research, writing-practice-audit, snippets
│   ├── money/                 # money-roadmap (new, extracted from financial-advisor soul)
│   └── hermes-admin/          # profile setup, MCP, replication, soul maintenance (main soul only)
├── shared/                    # session-protocol, grill-me, web-research
└── bundles/                   # slash commands, one folder per soul
```

> Hermes indexes every `SKILL.md` under a profile's `skills\` folder; the category folder is cosmetic (`Hermes-Setup-Install.md` Step 5). So each v2 profile installs **only the packs its routing table names**. That keeps trigger collisions low.

**Life-style packs per soul.** Pack folders are named after a topic, not a soul, so they keep their names after the move to four souls:

| Soul | Installs packs |
|---|---|
| `selfhood` | `wellbeing`, `learning`, `presentation`, `language` |
| `sanctuarium` | none yet (Home and Places are new domains). Uses `shared`, and `kien-thai` from `language` |
| `praeceptor` | `career`, `money` |
| `artificium` | `studio`, `writing`, `language` |

## 2. Duplicates to merge (candidates)

Confirm each by `diff -r` in Phase 1 before merging. Keep the richer one, fold the other's unique `references/` in, remove the loser with `git rm`.

| Topic | Skills today | Target |
|---|---|---|
| Go backend | `go-fiber-api` (main), `go-fiber-api-server` (full-stack), `go-fiber-backend-development`, `go-backend-api`, `go-backend-service`, `go-hexagonal-api` (all 4 under product-owner) | ✅ `go-backend`. The hexagonal style is one of its two project shapes, not a separate skill |
| Keycloak | `keycloak-deployment`, `keycloak-docker` | `keycloak-deployment` |
| Windows PC | `windows-pc-audit`, `windows-pc-ops` (both ship `pc-audit-probe.ps1`) | `windows-pc-ops` |
| Homelab | `homelab-infra-setup`, `homelab-infrastructure`, `homelab-server-setup` (main) + 4 in `archived/` + `homelab-infra-audit`, `homelab-microservice-deployment`, `homelab-server-recovery` (devops) | Keep the three devops skills as the live set; fold anything unique from main's three into them |
| Obsidian vault | `obsidian-vault-builder` (main + shared, identical), `obsidian-vault-filling`, `vault-completion`, `obsidian-vault-maintenance` (main + shared), `obsidian-vault-audit`, `knowledge-vault-audit`, `knowledge-vault-scaffolding` (qa), `knowledge-vault-curation` (devops), `knowledge-base-maintenance` (full-stack), `knowledge-base-quality-audit`, `vault-restructuring` (product-owner), `obsidian-vault-restructuring`, `obsidian-note-authoring` (educator), `vault-note-cleanup`, `vault-readme-enhance`, `swe-knowledge-vault-refine` (journey-writer), `note-plaintext-cleanup` (llmops) | 4–5 skills: `vault-build` (build + fill + complete), `vault-audit`, `vault-maintain` (links, frontmatter, cleanup), `vault-restructure`, `note-authoring` |
| Project docs / specs | `project-document-templates`, `md-project-document-templates`, `document-template-authoring`, `software-specification` (main), `project-spec-authoring`, `spec-document-elicitation` (product-owner), `project-spec-docs` (ui-ux), `spec-driven-design` (full-stack) | `spec-authoring`, `doc-templates`, keep `spec-driven-design` |
| Requirements interview | `grill-me`, `grill-with-docs` (shared), `grill-me-requirements`, `po-requirements-elicitation` (product-owner) | `grill-me` (shared) + `requirements-elicitation` |
| PR review | `github-pr-qa-followup` (full-stack), `github-pr-follow-up-review` (qa) | `pr-follow-up-review` |
| Checklists | `checklist-review` (full-stack), `checklist-audit` (qa), `evidence-based-document-audit` (product-owner) | `checklist-audit` + `document-audit` |
| Presentations | `pptx-deck-series`, `presentation-from-vault` (main), `deckcraft-decks`, `presentation-design` (deck), `slidev` (shared) | ✅ `presentation-design`, `deckcraft-decks`, `slidev`; the two main skills are folded in |
| Interview prep | `interview-answer-cards`, `interview-prep-coaching` (full-stack), interview refs inside `career-coaching` | ✅ `interview-prep` |
| Snippets | `wish-snippet-library`, `wishes-snippet-library` (the second has `references/`) | ✅ `wishes-snippet-library` |
| Career vault | `career-path-vault-authoring`, `occupation-vault-authoring` (career-coach) vs `career-guidance-authoring`, `career-path-overlay-authoring` (educator) | ✅ Two are left: `career-path-overlay-authoring` (`learning`) for software roles, `occupation-vault-authoring` (`career`) for every other job |

## 3. Misplaced skills to move

| Skill | Sits under | Moves to |
|---|---|---|
| `go-*` (4) | product-owner | `dev-go` (worker) |
| `interview-answer-cards`, `interview-prep-coaching`, `job-hunting-loop-repo` | full-stack | `career` (praeceptor) |
| `nginx-streaming-proxy` | ui-ux | `ops-network` (operator) |
| `android-phone-automation` | devops | `studio` (artificium; its references are UAPP / audio settings) |
| `artcraft-mcp-wiring`, `hermes-mcp-diagnosis` | devops | `hermes-admin` (main) |
| `hermes-soul-maintenance` | career-coach | `hermes-admin` (main) |
| `knowledge-vault-curation` | devops | `vault` |
| `privacy-regulatory-research` | product-owner | `security-compliance` (auditor) |
| `iso-standards-compliance-review` | educator | `security-compliance` (auditor) |
| `doc-localization` | qa | `language` |
| `mermaid-render-validation` | journey-writer | `vault` (diagram checks for any note) |
| `drawio-diagrams` | full-stack | `design` |
| `project-launch-checklist` | main | Merged into `checklist-audit` (auditor) |
| `web-research` | full-stack | `shared` |
| `online-profile-cards` | journey-writer | `career` (praeceptor; GitHub profile READMEs) |
| `publish-personal-project` | data-engineer | `dev-workflow` (GitHub publishing, not data) |
| `construction-docs` | full-stack | `spec-and-docs` |
| `tor-darkweb-exploration` | security-engineer | `security-compliance` (auditor), kept |

## 4. New skills to write

| Skill | Why | Source |
|---|---|---|
| `network-ops` | The operator needs it and it didn't exist; DNS is the homelab's recurring failure mode | `homelab-server-recovery/references/dns-resolver-chain.md`, `homelab-microservice-deployment/references/adguard-dns-filtering.md` + `tailscale-cicd-bridge.md`, `archived/homelab-server-setup/references/tailscale-setup.md` + `cloudflare-tunnel-setup.md` + `nginx-proxy-patterns.md`, the DNS rules in `devops-engineer-soul.md` |
| `money-roadmap` | `financial-advisor` has no skills; roadmap, client profile and Excel formulas sit in the soul | `financial-advisor-soul.md` |
| 17 SDLC hat skills | See [[02_AI-SDLC-V2]] | v1 souls + `R0x-*.md` |
| Life mode skills (`hat-fitness-coach`, `hat-health-navigator`, `hat-educator`, `hat-book-summarizer`, `hat-deck-builder`, `hat-photo-artisan`, `hat-audiophile`, `hat-journey-writer`, `hat-career-coach`, `hat-financial-advisor`) | Carry the v1 soul knowledge for grouped souls | v1 life souls |
| Hats for Mind, Meaning, Home, Places, People | No v1 soul covers these domains | To design; see [[03_Life-Style-V2]], L5 |

## 5. Built so far (2026-12-22)

### Operator

Drafts for review; the full list with sources is in `skills/Overview.md`. Three things differ from the plan above:

- **`homelab-server-setup` is its own skill.** Section 2 said to fold the main profile's three setup skills into the three devops ones. Building a server from nothing is a separate job with its own order, and none of the three covers it.
- **`hardware-ops` is in `ops-homelab`** and serves both the server and the PC. It is new.
- **`penpot.md` wasn't copied.** Penpot was removed on 2026-12-10.

### Designer

- **The specs follow the kit, not `project_spec`.** Every v1 spec skill pointed at templates in `F:/projects/project_spec`, which no longer exists. `spec-authoring` has a table from the old document numbers to the kit.
- **`penpot-mcp` is dropped,** not moved: FigCraft replaced Penpot.
- **`ux-feature-design` is new.** The v1 `ui-ux` soul held that knowledge itself; no skill did.
- **`grill-me` had no content in this repo.** The v1 copies only called a skill that wasn't here. The new one holds the technique.
- **`technology-selection-trade-study`, `obsidian-decision-note` and `spec-driven-design`** went to the `spec-and-docs` pack, because the architect uses them with the specs.

### Manager

- **Four of the five skills are new.** v1 had one manager skill, `requirements-to-backlog`. The rest was in the `product-owner` soul, or nowhere: v1 never had a project manager.
- **`requirements-to-backlog` was split.** Phase and sprint planning is now `project-planning`.
- **`project-launch-checklist` went to the auditor.** This plan gave it to the manager, but it is about writing and auditing production checklists, so it is now part of `checklist-audit`.
- **Two references came from `project-document-templates`:** the Gantt patterns and the business case structure. The rest of that skill waits for the template merge in §2.
- **One v1 instruction was wrong.** It used `gh milestone create`, which doesn't exist. Milestones go through `gh api`.

### Auditor

- **Three skills are new:** `test-strategy`, `release-verdict` and `threat-modeling`. In v1 that knowledge sat in the two souls or nowhere.
- **Compliance officer and safety engineer are new hats.** v1 had neither as a role.
- **Some v1 advice was wrong and is corrected:** two of the Spring Gateway pitfalls (key refresh and default headers) and outdated editions of standards.
- **Project stories became general lessons.** Client and product names are gone.
- **The vault audit skills and `doc-localization`** went to the `vault` and `language` packs later.

### Worker

- **Six Go skills became one.** They repeated each other and disagreed in places. The Go examples were compiled or run against real versions, apart from the migration tool, which was checked in its source.
- **Four skills are new:** `issue-to-pull-request` and `spring-boot-service` (their text was hidden in references of other skills), `data-pipelines` and `ai-feature-evals` (their knowledge sat in two souls).
- **Some v1 advice was wrong and is corrected:** the Tailwind 4 setup had no Vite plugin, Fiber v3 does answer 405 by itself, the Spring test class moved instead of disappearing, and the YouTube list shows subscribers with public subscriptions, not the most recent ones.
- **`construction-docs` follows the kit** and starts with `AGENTS.md`. The old numbers are in `spec-authoring`.
- **The interview skills** went to `praeceptor` on 2026-12-22.

### Selfhood

- **No hat for Mind and Meaning.** The plan says to write one only where something keeps slipping, and that table is still empty. The soul has a short rule for both, and the knowledge base two cards.
- **The curriculum data was dropped, not moved.** The vault's own audits found wrong grade placements in it. The skill now points to the checked maps for science and mathematics.
- **`oralita-book-sum-obs` is now `technical-book-summaries`.** The name says when to use it, next to its three siblings.
- **Two pairs were merged:** the note conversion skills, and the two PowerPoint skills of the main profile into `presentation-design`.
- **One slide kit instead of five sets of helper code.** It was tested by building, checking and rendering a deck.
- **Blood pressure at home: see a doctor from 135/85** on average, instead of 140/90, which is the value for measurements in a clinic.
- **The two note skills** went to the `vault` pack later. `career-guidance-authoring` went to `praeceptor`.

### Artificium

- **The three v1 souls became three hats, and two gaps got a skill.** Photo editing and creative writing had all their knowledge in the souls: now `photo-editing` and `creative-writing`.
- **`photocraft-mcp` is new.** v1 named PhotoCraft as the second tool but never said how to drive it.
- **LightCraft and PhotoCraft were tried** on a made-up picture. The old LightCraft skill was 17 versions behind: export has its own tool now, white balance needs no extra setting, and an export without a size is cut to 3000 pixels.
- **Stricter about people in photos.** v1 would deliver heavy changes and say so. v2 doesn't reshape bodies or faces, and puts nobody in a scene that did not happen.
- **No hat for play.** Games and hobbies get a few lines in the soul and one card.
- **The campaign vault is private and in another folder than v1 said.** A fact card has the place; no player's name is in this repo.
- **Four skills** went to the `vault` pack later. `online-profile-cards` went to `praeceptor`.

### Praeceptor

- **The money soul had no skill.** Now there is `money-roadmap`, with a blank spreadsheet and a script that creates a copy only if none exists and refuses a Git repository.
- **The text templates had formula mistakes:** the first day of the next month was counted twice, and income and target were written into formulas. The spreadsheet has neither, and was calculated in Excel with made-up figures.
- **Debt comes into the order.** v1 went from tracking straight to three months of savings. Now: one month saved, expensive debt, then the rest.
- **No products.** v1 named funds and a share for crypto.
- **Four authoring skills became two,** and three interview sources became one.
- **The CV build script stops when the template has changed.** The old one skipped the repair and dropped unknown sections without a word.
- **Personal stories are out of the skills.** They are in the private career vault.
- **Command names were compared with Hermes.** `/resume` is taken, so it is `/cv`. Selfhood's `/learn` was taken too and is now `/study`.
- **`hermes-soul-maintenance`** became part of `soul-creator` later.

### Main, vaults and templates

- **`soul-creator` is new** and has five modes: new, review, adapt, install, moved paths. It uses the interview of `grill-me` and the checker.
- **Seventeen vault skills became six.** One per job: build, audit, reorganise, write, clean, check diagrams. Their scripts only look, unless told to write.
- **Two old claims about Hermes were out of date.** Reading web pages works without a key now with some providers, and a function that a repair script needed is gone.
- **The repair for tool servers that all start at once** was wiped by a Hermes update. The new script finds the right file, shows what it would do, and writes only with `--apply`.
- **Retiring a profile** needs its name, and an export that is newer than anything in the profile. The old script accepted any archive with the same name.
- **Five template skills became one.** The library itself holds the templates; the skill says how to find, write and change them.
- **Dropped:** `yuanbao`, `find-skills`, `hermes-desktop-plugins`. Reasons in `skills/Overview.md`.

## 6. Skill quality bar (every v2 skill)

`souls/scripts/check_fleet.py` checks the parts of this list a script can judge.

- `description:` starts with **"Use when …"** and names concrete triggers; no two skills in one profile share a trigger phrase.
- `metadata.hermes.related_skills` lists siblings in the same pack.
- One skill per folder; long material goes to `references/`, runnable code to `scripts/`.
- `skills/Overview.md` has a row for it.
