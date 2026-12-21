---
title: "Homelab"
tags: [fact, homelab]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/audit/server/homelab-infra-audit-2026-12-10.md
  - VAULTS_ROOT/oralita_md/home-lab/home-lab-apps.md
  - VAULTS_ROOT/oralita_md/home-lab/deployment/2026-12-10-penpot-removal-and-updates.md
source_checked: 2026-12-21
---

# Homelab

A summary and a set of pointers. The home-lab notes are still in `VAULTS_ROOT/oralita_md/home-lab/` and stay the source of truth until they move here (plan decision K4). **Current state is in the newest audit**, not in this note.

| | |
|---|---|
| Host | `flowero`, one physical server, one operator |
| OS | Ubuntu 26.04 LTS, headless |
| Hardware | i7-7700HQ (4 cores), 34 GB RAM, 98 GB NVMe |
| SSH user | `flowero`, key only |
| LAN address | `192.168.1.121`, gateway `192.168.1.1` |
| Tailscale address | `100.73.143.25` |
| IPv6 address | In the newest audit. The prefix can change with the ISP |
| Public domain | `*.panomete.com`, wildcard through Cloudflare Tunnel |
| Containers | 25 running on 2026-12-10, 15 compose projects before Penpot was removed |
| Shared network | `db-network` |
| Secrets | Infisical, or the service's `.env` |

## Where to look

| Need | Note |
|---|---|
| Services, subdomains, ports | `VAULTS_ROOT/oralita_md/home-lab/home-lab-apps.md` |
| Newest full audit | `VAULTS_ROOT/oralita_md/home-lab/audit/server/homelab-infra-audit-2026-12-10.md` |
| List of all audits, and the 9 sections | `VAULTS_ROOT/oralita_md/home-lab/audit/server/Homelab-Infra-Checklist.md` |
| How it was built | `VAULTS_ROOT/oralita_md/home-lab/essential_component/` |
| Router and IPv6 DNS | `VAULTS_ROOT/oralita_md/home-lab/essential_component/router-dns-setup.md` |

## Folders on the server

| Path | Holds |
|---|---|
| `~/dns` | AdGuard |
| `~/platform` | Gateway, discovery, Keycloak, monitoring (two compose files) |
| `~/application/<name>` | Self-hosted apps |
| `~/database/<name>` | Databases |

## Depends on this server

- **The LAN's DNS** (AdGuard). If it stops, the house loses name resolution or falls back.
- **The Hermes agents' web search** (SearXNG).
- Sign-in for the platform services (Keycloak).

## Open items, as of 2026-12-10

| Item | Owner |
|---|---|
| Backup schedule and a first restore test: see [[backups]] | Operator |
| No UPS | Panomete |
| Confirm the DHCP reservation in the router page | Panomete |
| Prune old images (about 17.6 GB, kept as rollback) | Operator, after an OK |
