---
title: "Note Formats"
tags: [guide, documentation]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/audit/server/Homelab-Infra-Checklist.md
  - VAULTS_ROOT/oralita_md/home-lab/audit/personal-computer/Personal-Computer-Checklist.md
source_checked: 2026-12-21
---

# Note formats

Follow the neighbours: open the newest note of the same kind and match it.

| Note | File | Goes in |
|---|---|---|
| Server audit | `homelab-infra-audit-YYYY-MM-DD.md` | `VAULTS_ROOT/oralita_md/home-lab/audit/server/` |
| Server fix | `YYYY-MM-DD-<issue>-fix.md` | `VAULTS_ROOT/oralita_md/home-lab/audit/server/` |
| Deploy, update or move log | `YYYY-MM-DD-<name>.md` | `VAULTS_ROOT/oralita_md/home-lab/deployment/` |
| Service note | `<service>.md` | Template: skill `devops-doc-authoring` |
| PC audit | `personal-computer-audit-YYYY-MM-DD.md` | `VAULTS_ROOT/oralita_md/home-lab/audit/personal-computer/` |
| PC fix | `YYYY-MM-DD-<issue>-fix.md` | `VAULTS_ROOT/oralita_md/home-lab/audit/personal-computer/` |

That vault is a **public** repo.

## Audit

1. Header: date, link to the checklist, one-line status, context.
2. System overview table.
3. The numbered sections of the matching checklist: item, status, note with evidence.
4. What changed since the last audit.
5. Open items: item, owner, note.

**Server sections:** hardware · networking · remote access and exposure · containers · storage and backups · monitoring · security · services running · maintenance.
**PC sections:** hardware · storage · memory · networking · security · software · services and startup · event log · recommendations.

Then add the row to the checklist's audit log.

## Fix note

Symptom · evidence and timeline · root cause, with how sure it is · what was tried, including what failed · fix, with exact commands · prevention.

## Deploy, update or move log

Why · starting state · steps in order (reason, command, effect) · verification copied from the terminal · rollback · open items with an owner.
