---
title: "REST by Default"
tags: [decision, api]
created: 2026-12-21
owner: designer
audience: [designer, worker]
sources:
  - VAULTS_ROOT/oralita_md/personal/note/NOTE_07_when-not-to-use-graphql.md
source_checked: 2026-12-21
---

# REST by default

**Decision:** REST with an OpenAPI contract, unless a listed case applies.

| Case | Use |
|---|---|
| One backend, one web client, admin pages | REST |
| Many different clients with needs we can't predict, public API | GraphQL is worth a comparison |
| Service to service, typed, streaming or very chatty | gRPC, or REST if it's a handful of calls |
| Live updates | WebSocket or server-sent events |

**Why:** GraphQL pays off when clients are diverse *and* unpredictable. Without both it is mostly cost: caching, permission checks per field, and limiting expensive queries.

**Costs we accept:** a screen may need a purpose-built endpoint. See [[one-read-endpoint-per-screen]].

**Revisit when:** a second kind of client arrives that wants different data from the same source.

Full reasoning: `VAULTS_ROOT/oralita_md/personal/note/NOTE_07_when-not-to-use-graphql.md`.
