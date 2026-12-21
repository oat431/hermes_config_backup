# Design-only proposal

For "recommend storage, algorithm and architecture, no implementation". From a ticket-search task that landed well.

## Three files

| File | Holds |
|---|---|
| Index | Each deliverable → the section that answers it; criteria coverage; the short answer; status |
| Proposal | Problem analysis, architecture, data structures, storage choice with alternatives, algorithm, concurrency, numbers, failure modes, assumptions, open questions |
| Decisions | One ADR per choice that matters |

## What makes it convincing

- **Open with the insight about the data.** There: ten million tickets over one million possible numbers means about ten copies of each, so allocate ticket *instances*, never numbers. Reviewers look first for proof that you thought about the data.
- **Map every deliverable to a section.** Auditable in 30 seconds.
- **Answer the rejected alternative before they ask.** "Why not just PostgreSQL with `SKIP LOCKED`?" gets a fair row: strong runner-up, and exactly where it loses.
- **Estimate with numbers** (memory, p95, operations per second), and show the arithmetic.
- **The concurrency argument in one sentence.** "`SPOP` is atomic and Redis runs one command at a time, so two callers can't pop the same member."
- **End with open questions.** They invite a discussion instead of closing it.
