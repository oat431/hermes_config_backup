# Usual sections by kind of document

A starting point for a new template. Look at a finished one of the same kind in the library as well.

| Kind | Sections, in order |
|---|---|
| **Plan** (test, risk, quality, transition) | Summary · Goals and limits · Roles · What is done and when · Tools · Measures · Review rhythm |
| **Report** (test, audit, performance) | Summary with the verdict · What was looked at and how · Findings · What they mean · Recommendations · Raw data |
| **Specification** (requirements, interface, system) | Context · What it must do · How well it must do it · Limits and assumptions · When it is accepted · Where each point comes from |
| **Register** (risks, stakeholders, defects, debt) | Purpose · How entries are rated · The table · Summary · Who reviews it and when |
| **Strategy** (change, security, data) | Why now · Today · Options compared · Recommendation · Way there · Risks · Who decides |
| **Assessment** (readiness, process, risk) | Summary · Scale and areas · Result per area · Total · Actions · Limits for go and no-go |
| **Elicitation** (workshop, interview) | Who and why · Technique · Schedule · Notes per session · Findings · Open questions · Who confirms |
| **Concept** (operations, feasibility, mission) | Need · Where it is used · Scenarios · Gaps · How success is measured · Verdict per area |
| **Procedure** (runbook, recovery, rollback) | When to use it · Before you start · Steps with the expected result · How to go back · Who to call |
| **Decision** | Question · Options · Choice and reason · What follows from it · When to look again |

## Tables that keep coming back

| Table | Columns |
|---|---|
| Weighted choice | Criterion, weight, score per option, weighted total |
| Gap | ID, today, wanted, gap, how bad, way to close it |
| Requirement | ID, statement, kind, priority, source, status |
| Trace | Requirement, need behind it, design, test, status |
| Risk | ID, risk, probability, impact, level, answer, owner, review date |
| Who does what | Activity, then one column per role: R, **A**, C, I. Exactly one A per row |
| Communication | Who, what, when, channel, from whom |
| Measure | Name, formula, start value, target, now, source of the number |

## Which diagram

| To show | Mermaid |
|---|---|
| Steps, dependencies, architecture | `flowchart` |
| Who talks to whom, in which order | `sequenceDiagram` |
| States of an order, a defect, a request | `stateDiagram-v2` |
| Data and its relations | `erDiagram` |
| Schedule | `gantt` |
| Influence against interest, effort against value | `quadrantChart` |

UML communication diagrams don't exist in Mermaid. Use a `flowchart LR` with numbered, quoted labels: `A -->|"1: submit()"| B`.

## Documents about visual design

The design itself lives in the design tool. The document says what it shows, which version, and links it. Add a table with resource, link and version instead of a drawing.
