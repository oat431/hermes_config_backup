---
title: "Skills Overview"
tags: [hermes, skills, v2, index]
created: 2026-12-21
---

# Skills (v2)

The v2 skill library. Skills **move** here from `workflow/` one fleet at a time, so each skill exists once. The operator's have moved. They are **drafts for review**: none of them is installed in Hermes yet.

| Folder | Holds |
|---|---|
| `hats/` | One skill per position: mission, how it decides, what it owns, what it must not do |
| `packs/` | Procedures, grouped by topic. A profile installs only the packs its soul names |
| `shared/` | Skills every v2 soul installs |
| `bundles/<soul>/` | Slash commands that load a hat and its packs together |

Folder names are only for people; Hermes finds a skill by its `name`. The skill list shows roughly the first 60 characters of each description, so the trigger goes first.

## Operator

| Skill | Use it for | Built from (v1) |
|---|---|---|
| `hat-devops-engineer` | Deploys, pipelines, releases | v1 `devops` soul, R15 |
| `hat-site-reliability-engineer` | Outages, audits, backups | v1 `devops` soul (Homelab Mode), R16 |
| `hat-technical-writer` | Runbooks, logs, guides | R17, vault conventions |
| `hat-it-technician` | Own PC, phone, buying gear | New; not a kit position |
| `homelab-server-setup` | A server from bare metal | Six overlapping setup skills: three from the main profile, three archived |
| `homelab-server-recovery` | After a move, reboot or outage | Same name |
| `homelab-infra-audit` | Full audit, or readiness against a spec | Same name, plus the archived `homelab-management` |
| `homelab-microservice-deployment` | A new service | Same name; long sections moved to references |
| `docker-service-updates` | Update or remove a service | Same name |
| `keycloak-deployment` | Keycloak | `keycloak-deployment` and `keycloak-docker` |
| `hardware-ops` | Disks, heat, power, server moves, parts | New |
| `network-ops` | DNS, tunnel, Tailscale, Nginx, UFW | New, from references spread over four skills |
| `nginx-streaming-proxy` | Streams that stall | Same name (was under `ui-ux`) |
| `windows-pc-ops` | The Windows PC | `windows-pc-ops` and `windows-pc-audit` |
| `release-readiness-audit` | Judge a release or its checklist | Same name, plus the audit half of `devops-doc-authoring` |
| `devops-doc-authoring` | Write the documents | Same name, without the audit half |
| `android-phone-automation` | Phone over ADB | Same name. Pack `studio`: `artificium` will install it too |

Shared: `session-protocol` (new).

## Moved, but not the operator's

They sat in the v1 `devops` folder and belong to others. Moved with small changes to the header, and still to be reviewed with their own soul.

| Skill | Pack | For |
|---|---|---|
| `artcraft-mcp-wiring` | `hermes-admin` | Main profile |
| `hermes-mcp-diagnosis` | `hermes-admin` | Main profile |
| `knowledge-vault-curation` | `vault` | To be merged with the other vault skills |

The checker warns that no soul names these three. That is right until those souls exist.

## Left out on purpose

Still in Git history, at commit `c840c86`.

| v1 item | Why |
|---|---|
| `homelab-microservice-deployment/references/penpot.md` | Penpot was removed on 2026-12-10 |
| `homelab-infra-audit/templates/realm-template.json` | Second copy of the realm template; `keycloak-deployment` keeps one |
| `homelab-infra-audit/references/ssh-audit-script.sh` | Near-identical to `scripts/ssh-audit-probe.sh` |
| `homelab-microservice-deployment/references/keycloak-pitfalls.md` | Covered by `keycloak-deployment` |
| Port table in `homelab-microservice-deployment` | A fact, not a procedure. It lives in the registry note |
| Machine profile in `windows-pc-ops` | Same reason; it is in the operator's facts |

Addresses are replaced by placeholders such as `<server-lan-ip>`, so the skills work for anyone's server. The real values are in `agent-knowledge-base/operator/facts/`.
