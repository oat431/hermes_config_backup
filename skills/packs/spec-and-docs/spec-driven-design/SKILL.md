---
name: spec-driven-design
description: "Use when designing a system from its requirements: architecture, ADRs, data model, API, design handoff."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [architecture, sdd, adr, api, data-model, design]
    related_skills: [spec-authoring, technology-selection-trade-study, requirements-elicitation, drawio-diagrams]
---

# Spec-Driven Design

From approved requirements to a design `worker` can build. In the kit: `SDD-00` and ADRs are the architect's. `SDD-NN` per feature is written by the software-engineer and reviewed here.

> **Look at what is already running before drawing anything.** In the first platform design, 10 of 11 documents were wrong: they assumed an empty server that in reality had a proxy, a tunnel, a database and a cache.

## 1. Before designing

1. **What exists?** Panomete's services: read the registry and the newest audit (`AGENT_KB_ROOT/operator/00_map.md` points at both). Someone else's: ask for an inventory.
2. **Read the requirements**, all of them, and one finished design as a model for depth.
3. **Verify where things run.** "The database exists" doesn't say which machine, which network, or whether the schema is there. Read-only checks: `references/infrastructure-verification.md`, or ask `operator` for them.
4. **Settle the open decisions** with `grill-me` (questions below).
5. **Reconcile.** Requirements that don't fit reality go back to the business-analyst hat as a list: file, text, what it should say. Design continues when they are fixed.

The server wins over the document. The document gets corrected.

### Questions, by size of project

| Round | Ask | When |
|---|---|---|
| Reality | What is running? New code or existing? Any inventory to read? | Always |
| Decisions | The open choices from the requirements, each with options and a trade-off. Confirm what is already decided; don't reopen it | Always |
| Services | Domains or paths? What owns the edge and the TLS? Off-the-shelf as it is, or wrapped? Monitoring now or later? | Several services |
| Edges | Access to internal ports? Limits of memory and CPU? What must not pass the gateway? | Complex only |

One service on one server needs the first two. Asking about a gateway strategy for a single program shows you didn't read the brief.

## 2. Decide

- **One ADR per significant decision:** hard to undo, affects more than one feature, or someone will ask "why?" later. Context, decision, consequences **both ways**, and from T5 the options with why not.
- Choosing a product or a vendor: `technology-selection-trade-study`.
- **Default to the simple one:** a modular monolith, the database already running, REST, a library before a service. A bigger choice needs a named force: a scaling difference, a team boundary, isolation. "Modern" and "someday" aren't forces.
- A service's ADRs don't repeat the platform's. Link to them.
- Upgrading a major version is a decision: read the migration guide first, then change the documents.

## 3. Write what is needed

| System | Architecture | ADR | API | Data model |
|---|---|---|---|---|
| Whole platform | yes | yes | conventions only | overview |
| Service with a database | in `SDD-00` | yes | yes | yes |
| Service without one | in `SDD-00` | yes | yes | no |
| Off-the-shelf (Keycloak) | in `SDD-00` | yes | what we use of it | how to provision it, not its tables |

Order: system view first, then per service. `SDD-00` holds context and containers, data overview, decisions, API conventions, deployment, and quality scenarios from T5.

**Data model.** For each column ask: can this be worked out, or fetched again? Then don't store it. Short-lived tokens, totals and anything needed for one request only don't belong in a table.

**API.** The contract comes first, machine-readable (OpenAPI). Say the error shape, paging, repeat-safety and versioning once, in the conventions.

**Ports and names.** Take the next free one in the right range from the registry. Never 8080 or 3000 by habit. Panomete picks the public name.

**Quality.** Write targets as scenarios: *when this happens, the system does that, within this measure*. Then name the tactic that gets there, and what it costs.

## 4. Check before handing over

- Trace one real request through the diagram, from the user to the database and back. Then the same with one part down.
- Every must-have requirement has a place in the design. Every box in the diagram has a reason in the requirements.
- What becomes easier **and what becomes harder** is written for each decision.
- Personal data, sign-in and money are flagged for `auditor` before the build.
- Requirements changed on the way? They are changed in the SRS too.

## 5. Hand over

To `worker`, with the brief in `references/design-handoff-template.md`: what was decided, what must be respected, what is still open. Nothing in it should need this conversation.

The design is right when it matches the running system. After the build, compare and correct `SDD-00`.

## Pitfalls

- **Writing before looking.** One wrong fact about where things run costs a rewrite of four or five documents.
- **Asking isn't verifying.** Answers give the intent; commands show the reality.
- **Tables for something stateless,** or a schema for a product that manages its own.
- **Leaving open decisions as "what do you want?"** Give three or four options and the trade-off.
- **Search and replace for a port.** Table cells hold the bare number.

Two worked stories, with every wrong assumption and what it cost: `references/design-lessons.md`.
