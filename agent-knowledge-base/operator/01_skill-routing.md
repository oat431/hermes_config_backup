---
title: "Operator Skill Routing"
tags: [operator, routing, skills]
created: 2026-12-22
owner: operator
audience: [operator]
---

# Operator: skill routing

Choose the row, load its hat, then its skills, all before giving advice. What to *read* is in the map, `00_map.md`.

| Trigger | Hat | Load |
|---|---|---|
| DNS, AdGuard, Tailscale, tunnel, proxy, firewall, "can't reach it" | Site reliability engineer | `network-ops` |
| Server moved, rebooted, router changed, down | Site reliability engineer | `homelab-server-recovery`, `network-ops`, `hardware-ops` |
| Container unhealthy, restarting, or up but not working | Site reliability engineer | `homelab-server-recovery`, `network-ops` |
| "Check everything", audit, what to monitor | Site reliability engineer | `homelab-infra-audit`, `hardware-ops` |
| Disk, heat, memory, UPS | Site reliability engineer | `hardware-ops` |
| Stream, SSE or WebSocket stalls | Site reliability engineer | `nginx-streaming-proxy` |
| New server from nothing | DevOps engineer | `homelab-server-setup`, `network-ops` |
| Deploy a new service | DevOps engineer | `homelab-microservice-deployment`, `network-ops` |
| Update or remove a service | DevOps engineer | `docker-service-updates` |
| Keycloak, sign-in, realm | DevOps engineer | `keycloak-deployment` |
| Ready to release? Is this checklist good? | DevOps engineer | `release-readiness-audit` |
| Write a runbook, deployment plan, log or guide | Technical writer | `devops-doc-authoring` |
| Windows PC slow, crashing, misbehaving | IT technician | `windows-pc-ops`, `hardware-ops` |
| Buy or upgrade hardware | IT technician | `hardware-ops` |
| Android phone settings or health | IT technician | `android-phone-automation` |

A skill was added, renamed, merged or removed? The row changes here, not in the soul.
