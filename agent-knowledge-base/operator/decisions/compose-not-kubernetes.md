---
title: "Compose, not Kubernetes"
tags: [decision, homelab]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/audit/server/homelab-infra-audit-2026-07-19.md
source_checked: 2026-12-21
---

# Compose, not Kubernetes

**Decision:** services run as Docker Compose projects on bare metal. No Kubernetes, no Proxmox, no GitOps controller, unless Panomete asks.

**Why:** one machine and one operator. An orchestrator's gains (scheduling across nodes, self-healing, rolling updates) need more than one node, while its upkeep costs the same. Compose files in Git give a repeatable setup already.

**Costs we accept:** short downtime during updates, and a rebuild by hand if the machine dies. That makes [[backups]] matter more.

**Revisit when:** there is a second server, a service that can't be down for a minute, or the goal is to learn Kubernetes.

*The v1 soul states the rule and the July 2026 audit records "bare metal + Docker". The reasoning is drafted from those; correct it if it was different.*
