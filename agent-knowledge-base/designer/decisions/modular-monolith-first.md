---
title: "Modular Monolith First"
tags: [decision, architecture]
created: 2026-12-21
owner: designer
audience: [designer, worker]
sources:
  - VAULTS_ROOT/oralita_md/personal/note/NOTE_06_monolith-first-decision.md
source_checked: 2026-12-21
---

# Modular monolith first

**Decision:** a new system starts as one deployable with clear modules inside. A service is split off only when a force can be named.

**Forces that count:** parts that must be released at different speeds, a load that differs by a lot and is measured, or separate teams that block each other. "Cleaner", "modern" and "we may need it" don't count.

**Why:** the right borders aren't known on day one. Moving one between modules is an afternoon; moving one between services is a project.

**Costs we accept:** everything restarts together, and one bad module can take the rest down. Module borders need discipline: no reaching into another module's tables, no circular dependencies.

**Warning signs of the worst of both:** one feature touches three services, services share a schema, releases must be coordinated. Merging back is a legitimate fix.

**Revisit when:** a force appears, with a number or an example.

Full reasoning: `VAULTS_ROOT/oralita_md/personal/note/NOTE_06_monolith-first-decision.md`.
