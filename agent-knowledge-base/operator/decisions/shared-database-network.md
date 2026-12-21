---
title: "Shared database network"
tags: [decision, homelab]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/miscellaneous/db-network-integration-guide.md
  - VAULTS_ROOT/oralita_md/home-lab/audit/server/2026-07-27-db-network-migration-and-fixes.md
source_checked: 2026-12-21
---

# Shared database network

**Decision:** one PostgreSQL, one Valkey and one MongoDB for all apps, on the Docker network `db-network`. An app that ships its own database is moved onto the shared one.

**Why:** less memory on a small machine, one place to back up, one version to update.

**Costs we accept**

- A database restart touches every app, so it needs an OK and comes last in an update.
- Any container on the network can reach every database. **Each app gets its own database user and password**, never the shared admin one.
- A major version upgrade has to suit every app at once.

**Exception:** apps that only support SQLite keep their own file.

**Revisit when:** an app needs an incompatible version, or one app's load slows the rest.

*The first two reasons are the ones in the v1 deployment skill ("reduces resource usage and centralizes data management"). The per-app user rule is a recommendation added on 2026-12-21; it is not confirmed to be in place everywhere.*
