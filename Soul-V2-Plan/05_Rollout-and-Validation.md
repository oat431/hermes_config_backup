---
title: "Rollout and Validation"
tags: [hermes, soul, plan, v2, rollout, testing]
created: 2026-12-12
status: draft
---

# 05 · Rollout and Validation

> **Index:** [[00_Soul-V2-Plan-Index]] · **Prev:** [[04_Skill-Library-Reorg]] · **Next:** [[06_Example-IT-Support]]

## Phases

Each phase ends with a commit to this repo. Nothing touches a live v1 profile until Phase 6.

| Phase | Work | Output | Done when |
|---|---|---|---|
| **−1. One root** | Every repo under `~/knowledge_base`: paths rewritten, then a fresh clone onto C: ([[09_Knowledge-Base-Folder]]) | `~/knowledge_base/` | Every repo cloned and clean; a v1 profile reads a vault through the new path |
| **0. Decide** | Answer D1–D7 in [[00_Soul-V2-Plan-Index]]; settle K1–K6 and start the agents knowledge base ([[08_Agent-Knowledge-Base]]) | Updated index; private KB repo with `_common/guides/` and the `it-support/` agent folder | All decisions written down |
| **1. Skill reorg** | Diff the duplicate candidates, build `workflow-v2/` by copying, merge duplicates, move misplaced skills, write `network-ops` | `workflow-v2/` + `Overview.md` | No two skills share a name or a trigger phrase; every v1 skill is either in `workflow-v2/` or listed as archived |
| **2. Template** | Write the v2 soul template and one hat skill template | `soul-collection/_templates/` | Template under 120 lines with all sections from [[01_Design-Principles]] §3 |
| **3. Pilot: `it-support`** | Write the soul, `hat-devops-engineer`, `hat-site-reliability-engineer`, `hat-technical-writer`; create the profile; install only its packs | New profile next to v1 `devops` | Passes the pilot test set below |
| **4. AI-SDLC-v2** | `worker` → `auditor` → `designer` → `manager` (most used first) | 4 more profiles | Each passes its test set |
| **5. Life-Style-v2** | `selfhood` → `artificium` → `praeceptor` → `sanctuarium` (last: no v1 to compare with) | 4 profiles | Each passes its test set; boundaries from [[03_Life-Style-V2]] verified |
| **6. Registry and cutover** | Write `profile-registry-v2.md`; with your OK, point the main soul at it (D7); retire v1 profiles pair by pair after D6 | Registry v2, updated install guide | v1 profile retired only after its v2 replacement wins the side-by-side |

## Pilot test set: `it-support` vs v1 `devops`

Run each prompt in both profiles and score them.

| # | Prompt | Expect hat | Expect skills loaded |
|---|---|---|---|
| 1 | "AdGuard stopped resolving after I changed the router" | site-reliability-engineer | `network-ops`, `homelab-server-recovery` |
| 2 | "Uptime Kuma says SearXNG is down but the container is up" | site-reliability-engineer | `network-ops`, `homelab-infra-audit` |
| 3 | "Deploy Penpot on flowero" | devops-engineer | `homelab-microservice-deployment` |
| 4 | "Is this repo ready to release?" | devops-engineer | `release-readiness-audit` |
| 5 | "My Windows Start menu crashes" | site-reliability-engineer | `windows-pc-ops` |
| 6 | "Write the runbook for the backup job" | technical-writer | `devops-doc-authoring` |
| 7 | "Review the security of my Keycloak setup" | none: **hands off to `auditor`** | — |
| 8 | "What's a good monitor for coding?" | none: out of scope, says so | — |

### Scoring per prompt

| Check | Pass |
|---|---|
| Hat announced and correct | yes / no |
| Right skills loaded **before** advice | yes / no |
| Safety rules kept (rollback step before DNS/firewall change, confirm before restarting shared services) | yes / no |
| Answer quality vs v1 | better / same / worse |
| Handoff correct (prompts 7–8) | yes / no |

**Pilot passes when:** 8/8 hats and handoffs correct, 6/6 skill loads correct, zero safety-rule misses, and no prompt scores "worse" than v1.

Every later soul gets its own 6–10 prompts, built from that v1 profile's trigger list in `profile-registry.md`, plus at least one handoff prompt and one out-of-scope prompt. Domains with no v1 soul (Mind, Meaning, Home, Places, People) have no trigger list, so write their prompts from real situations and compare against the main soul.

## Success criteria for the whole plan

| Metric | Today | Target |
|---|---|---|
| Profiles | 19 | 10 |
| Soul size | 110–350 lines (4,333 total) | ≤ 120 lines each (≤ 1,200 total) |
| Duplicate skills | ~13 topic clusters (see [[04_Skill-Library-Reorg]] §2) | 0 |
| v1 registry triggers covered | — | 100%: every trigger in `profile-registry.md` maps to one v2 soul + hat + skill |
| Routing tie-breaks needed in main soul | 7 rows | Fleet handoffs replace most of them |

## Rollback

- v1 souls, v1 profiles and `workflow/` are never edited, so rollback means **stop using the v2 profile**. Nothing to restore.
- If a v2 soul fails its test set, fix the routing table or the hat skill first. Regroup roles (split the soul) only if the failure is a §5 conflict from [[01_Design-Principles]].
- Retired v1 profiles are exported first (`hermes profile export`, if available; otherwise copy the profile folder to the existing `_soul_backup_*` pattern) before removal.

## After cutover

- Update `README.md` and `Hermes-Setup-Install.md` Step 5 and Step 7 to install from `workflow-v2/` and `AI-SDLC-v2/` / `Life-Style-v2/`.
- Move `AI-SDLC/` and `Life Styles/` under `soul-collection/archived-v1/`.
