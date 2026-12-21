# Hiring challenge: spec first

Worked pattern from a Go + MongoDB + JWT take-home. A written source, a deadline, and a reviewer who never reads the spec: it exists to drive a great implementation.

## Frame it

1. Verdict first: can it be done, and how big is it?
2. One table: each bullet of the challenge → how I read it.
3. **The evaluation criteria are the goals.** Map them one to one.
4. **Look for synergy in the bonuses.** Interfaces around the database are a bonus, and also what makes the *required* "mock the database in tests" easy. Compose means the reviewer types one command. Sell one coherent bet, not six extras.
5. The one fork worth asking: bonus scope. Everything · all but the heaviest · the basics · minimal. It touches five documents, so settle it before writing.

## Lean set

`B1` (criteria as goals), one `SRS`, `SDD-00` with its ADRs, a test plan, and the README text. 100 to 250 lines each. No approvals, no stakeholder matrix; put the three real risks in `B1`.

## Assumptions, baked in and numbered

Kinds of things to assume instead of asking: framework or standard library, hashing cost, token type and minimum key length, whether update is partial, no paging unless asked, no roles unless asked ("noted as production hardening"), indexes created at start-up. Each with a one-line reason.

## Patterns that paid off

- **Sequence guard.** Heaviest bonus last, and a risk row: "bonus creep: required scope green first".
- **One core, several doors.** REST and gRPC as adapters over the same application layer: a senior signal, and half the work.
- **The README is a deliverable.** Write it in the spec, marked "copy to repo root", with a table: what the challenge asks → where the README answers. "Document your assumptions" can't be forgotten then.
- **A document database still needs a schema.** Collections, indexes and operations instead of tables.
- **IDs all the way:** goal → story → criterion → test → done list.

Reading order for the build: goals, architecture, API and data, criteria, tests.

## Say how it was made

If AI helped, put a short section before "Features": *produced spec-first with AI assistance, under continuous human review*. State it as a strength: every significant decision has a recorded reason. The honest frame is "AI sped up a process I directed". Link the spec and the decision trail.
