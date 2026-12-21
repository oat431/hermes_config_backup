---
title: "Quality Scenarios"
tags: [architecture, quality, card]
created: 2026-12-21
owner: designer
audience: [designer, worker, auditor]
sources:
  - VAULTS_ROOT/swe-knowledge/software-engineering-note/02_Software_Architecture/02_Quality_Attributes_Overview.md
source_checked: 2026-12-21
---

# Quality scenarios

Functions rarely decide an architecture; many shapes can do the same job. Quality targets decide it. "Scalable" is not a target. A scenario is.

| Part | Ask | Example |
|---|---|---|
| Source | Who or what causes it? | The video platform |
| Stimulus | What happens? | stops answering |
| Environment | In which condition? | during a live stream |
| Artifact | Which part is hit? | the points service |
| Response | What should it do? | keeps counting locally and catches up later |
| Measure | How do we know? | no points lost, caught up within 5 minutes |

**Usual tactics, and their bill**

| Target | Tactics | Cost |
|---|---|---|
| Availability | Timeout, retry with a limit, health check, a second copy | More parts, data that can disagree |
| Performance | Cache, queue, index, less work per request | Old data, harder debugging |
| Changeability | Clear modules, one reason to change each, stable interfaces | More files, a little overhead |
| Security | Fewer entrances, least rights, check at the border | Friction, slower delivery |
| Testability | Dependencies passed in, clock and network replaceable | Some indirection |

**Almost everything costs performance, and everything costs money.** Name the two or three qualities that matter most, and accept less of the others in writing.

**For a hobby project** three scenarios are enough: it breaks at night, a dependency is down, and I come back to change it after six months.

Longer: `VAULTS_ROOT/swe-knowledge/software-engineering-note/02_Software_Architecture/02_Quality_Attributes_Overview.md`.
