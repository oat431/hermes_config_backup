---
name: homelab-infra-audit
description: "Use when auditing the homelab server, checking everything, or asking if it's ready for a planned deployment."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [homelab, audit, readiness, monitoring]
    related_skills: [homelab-server-recovery, hardware-ops, network-ops, homelab-microservice-deployment, devops-doc-authoring]
---

# Homelab Infra Audit

Two jobs share one method: read first, probe once, compare, report. An audit is **read-only**. Fixes come after Panomete has read the findings.

| Job | Compare the server with | Result |
|---|---|---|
| **Full audit** ("check everything") | The 9-section checklist and the previous audit | Dated snapshot, drift, ranked actions |
| **Readiness check** ("can we deploy this?") | The project's specs | Verdict: can or can't proceed, with the blockers |

## 1. Read before connecting

- **Full audit:** `AGENT_KB_ROOT/operator/facts/homelab.md`, then the newest `homelab-infra-audit-*.md` and `Homelab-Infra-Checklist.md` it points to.
- **Readiness check:** every relevant spec as well (architecture, ADRs, API spec, DDL, meeting notes). Write down what the server *should* look like.

## 2. Probe once

One batched, read-only probe, not a dozen connections:

```bash
ssh -o ConnectTimeout=10 -o StrictHostKeyChecking=accept-new <user>@<host> 'bash -s' < scripts/ssh-audit-probe.sh
```

Then a second batch for the files that hold the truth: Nginx sites, `cloudflared` config, compose files, container commands. Single checks, grouped by concern: `references/ssh-audit-commands.md`. Hardware readings: `hardware-ops`.

`sudo` over a non-interactive session hangs if it asks for a password. Use `sudo -n`, and record what you couldn't read as ❓ rather than guessing.

`docker inspect` output can contain passwords (in `Cmd` and `Env`). Use it to learn *whether* a service needs one; never copy the value into a note or a reply.

## 3. Compare

**Full audit:** go through the nine sections and mark each item ✅ fine, ⚠️ needs attention, ❌ failing, ❓ couldn't verify.

1. Hardware and base platform · 2. Networking · 3. Remote access and exposure · 4. Container management · 5. Storage and backups · 6. Monitoring · 7. Security · 8. Services running · 9. Maintenance

**Readiness check:** run the list in `references/spec-vs-reality-discrepancies.md`. The usual ones:

| The spec assumes | On this server |
|---|---|
| `host.docker.internal` | Doesn't exist on Linux Docker. Use the container name on the shared network |
| Nginx proxies to a container name | Nginx runs on the host. Use `127.0.0.1:<port>` |
| Databases have no password | They do. Check the app's config supplies it |
| "Add a DNS record" | The wildcard already covers it |

Rate each one 🔴 blocks the work or 🟡 worth fixing, with what the spec says, what the server shows, and the fix.

**Healthy is not monitored.** For "what should I be watching?", compare public hostnames with the live monitor list: `references/monitoring-coverage-audit.md`.

## 4. Report

- One table per section: item, status, note. The note carries the evidence.
- Drift since the last audit: what changed, and whether anyone meant it to.
- A ranked list of at most five actions, each with the exact fix and an owner.
- Readiness checks end with an explicit verdict.
- Write it up with the technical-writer hat. Shapes are in `AGENT_KB_ROOT/operator/guides/note-formats.md`.

## Common findings

| Finding | Why it matters | Fix |
|---|---|---|
| Container published on `0.0.0.0` | Skips Nginx, and skips UFW on IPv4 | Bind to `127.0.0.1` |
| No restart policy | Doesn't survive a reboot | `restart: unless-stopped` |
| No memory limit | One leak takes the host down | `deploy.resources.limits.memory` |
| `PasswordAuthentication` commented out | Ubuntu defaults to yes | Set `no` explicitly in `sshd_config.d/` |
| Backup job exists, restore never tested | It isn't a backup yet | Schedule a restore test |
| Notes and server disagree | The next session starts from something false | Correct the note, with the date |

## Pitfalls

- **Specs were written before the server was checked.** When they disagree, the server is right about what is and the spec about what was wanted. Ask which one should change.
- **`Up 2 months` is not a health check.** Read health, restart count and logs.
- **Don't fix during the audit.** It changes what you're measuring, and nobody has approved it.
- **`grep -r` skips the symlinks in `sites-enabled`.** Use `grep -Hn server_name /etc/nginx/sites-enabled/*`.

When a decision changed and the specs must follow, or code is reviewed against its spec: `references/spec-maintenance.md`.
