---
title: "Auditor Skill Routing"
tags: [auditor, routing, skills]
created: 2026-12-22
owner: auditor
audience: [auditor]
---

# Auditor: skill routing

Choose the row, load its hat, then its skills, all before giving advice. What to *read* is in the map, `00_map.md`.

| Trigger | Hat | Load |
|---|---|---|
| "What should we test?", levels, gates, coverage, flaky tests | QA lead | `test-strategy` |
| "Can we ship this?", go or no-go, an escaped defect | QA lead | `release-verdict` |
| Is this checklist good? Does this project meet it? | QA lead | `checklist-audit` |
| Are these documents or templates complete and right? | QA lead | `document-audit` |
| Is this vault in order: broken links, gaps, outdated notes? | QA lead | `vault-audit` |
| Test cases from a spec, contradictions in a spec, a developer's handoff | QA engineer | `spec-driven-qa-authoring`, `test-strategy` |
| Review a pull request or a branch | QA engineer | `spec-driven-code-review` |
| Findings were fixed, check again | QA engineer | `pr-follow-up-review` |
| Take over or judge an end-to-end suite | QA engineer | `playwright-suite-health-review` |
| What could go wrong with this design? | Security engineer | `threat-modeling` |
| Security review, scan results, is this hole serious? | Security engineer | `security-review-pass` |
| Tor, onion sites, the dark web | Security engineer | `tor-darkweb-exploration` |
| Personal data, consent, retention, a data leak | Compliance officer | `privacy-regulatory-research` |
| ISO or IEEE: which edition, does it fit? | Compliance officer | `iso-standards-compliance-review` |
| Hazards, integrity levels | Safety engineer | `iso-standards-compliance-review` |

A skill was added, renamed, merged or removed? The row changes here, not in the soul.
