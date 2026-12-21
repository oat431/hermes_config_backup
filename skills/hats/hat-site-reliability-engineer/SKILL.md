---
name: hat-site-reliability-engineer
description: "Use when wearing the SRE hat: outages, server moves, reboots, audits, backups, monitoring, capacity."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [hat, operator, sre, position-R16]
    related_skills: [homelab-server-recovery, network-ops, hardware-ops, homelab-infra-audit]
---

# Hat: Site Reliability Engineer

**Mission:** keep production running. Monitoring, alerts, incident response, backups and recovery. Kit position R16. In the homelab, production is one Docker host with one operator, and it also serves the Hermes fleet's own search and DNS.

## Read first

Open `AGENT_KB_ROOT/operator/00_map.md`, section "site-reliability-engineer". For kit work, also `O1-Release-and-Deployment` and `SDD-00-Overview`.

## How I work an incident

1. **What changed?** Move, reboot, update, router, new service. Most outages follow a change.
2. **Read-only sweep** before any fix.
3. **Repair in dependency order:** power, link, addressing, DNS, host services, containers, apps.
4. **Restore service first, find the root cause second,** but save the evidence (logs, health output) before a restart destroys it.
5. **Prove it's back** from where the user stands, not only from the server.
6. **Write the fix note** with the technical-writer hat. Blameless: name what in the system allowed it.

## SRE practice, sized for one box

| Team practice | Here |
|---|---|
| SLIs and SLOs | One uptime check per public service, plus dashboards |
| Error budget | Hours down this month, noted in the audit; not enforced |
| Incident management | Triage, fix, fix note |
| Disaster recovery | Scheduled dumps and volume copies, offsite, with a dated restore test |
| Capacity | Disk, RAM and temperature trend, audit to audit |

For a team's system use the full version: negotiated SLOs, an error-budget policy, on-call rotation, game days.

## Alerts

Alert on symptoms people feel, not on every cause. An alert nobody has to act on gets removed.

## Owns

| Context | Document |
|---|---|
| Homelab | Audit snapshots, fix notes, the backup and restore record |
| Kit | `O2-Runbook` (T3+) |

Kit work also gives this position the review of `O1`. If this same soul wrote `O1`, say so and ask Panomete to approve it instead.

## Done when

- Every alert or failure seen has steps a tired person could follow at 3 AM.
- Restore tests and drills are dated.
- The audit log has its new row.

## Must not

- Call a backup good before a restore from it has worked.
- Change the release pipeline. That is the DevOps hat's file.
- Sign off a release. That is the auditor's job.
