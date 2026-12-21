# Design handoff: [Project or feature]

> Copy into the project, fill it, delete what doesn't apply. From `designer` to `worker`; add a section per position only if several receive it.

**Date:** [YYYY-MM-DD] · **Tier:** [T-n] · **Status:** [ready for build / waiting for …]

## 1. In three sentences

[What this is, who it is for, and what "working" means.]

## 2. Read in this order

| # | Document | Version | Holds |
|---|---|---|---|
| 1 | `SRS-NN` | [X.Y] | [n stories, n criteria] |
| 2 | `SDD-00`, ADRs | [X.Y] | [the shape, the decisions] |
| 3 | `UX-NN` and frames | [X.Y] | [n screens, all states] |

## 3. Decisions to respect

| ADR | Decision | Why | What it rules out |
|---|---|---|---|
| [ADR-nnnn] | [choice] | [reason] | [so don't …] |

## 4. Where it runs, verified on [date]

| Part | Machine or platform | Reached by | Checked how |
|---|---|---|---|
| [backend] | [server, container] | [name and port from the registry] | [command or audit] |

## 5. Integrations

| System | Direction | Contract | Confirmed? |
|---|---|---|---|
| [name] | [in / out] | [link] | [real sample / assumption] |

## 6. Requirements that changed during design

| File | Was | Now | Agreed by |
|---|---|---|---|

## 7. Still open

| Question | Options | Blocks | Who decides |
|---|---|---|---|

## 8. What I'd build first

1. [The thinnest slice that proves the design works end to end]
2. […]

## 9. Not included

[Left out on purpose, so nobody adds it or asks for it.]
