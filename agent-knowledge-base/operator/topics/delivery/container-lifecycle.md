---
title: "Container Lifecycle"
tags: [docker, delivery, card]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/deployment/2026-12-10-penpot-removal-and-updates.md
  - VAULTS_ROOT/oralita_md/home-lab/deployment/2026-12-10-move-back-setup.md
source_checked: 2026-12-21
---

# Container lifecycle

Which command changes what:

| Command | New image | New `.env` or compose | New resolver | Data |
|---|---|---|---|---|
| `docker compose restart` | no | no | no | kept |
| `docker compose up -d` | only if already pulled | yes, recreates what changed | only for recreated containers | kept |
| `docker compose pull && up -d` | yes | yes | only for recreated containers | kept |
| `docker compose up -d --force-recreate` | only if already pulled | yes | yes | kept |
| `docker compose down` | no | no | on the next `up` | named volumes kept, **containers gone** |
| `docker compose down -v` | no | no | on the next `up` | **volumes deleted** |

- A stack that "vanished" was probably taken down on purpose. Look for its volumes before rebuilding.
- `restart: always` never pulls an image. Services stay old for months while reporting `Up`.
- State kept inside the container (Promtail's positions file, for example) is lost on recreate. Mount it.
- A failing healthcheck isn't always a failing app: `localhost` may mean IPv6, and some images have no shell to run the check.
- Update order: DNS, then apps, monitoring, own images, databases last.

Procedure: skill `docker-service-updates`.
