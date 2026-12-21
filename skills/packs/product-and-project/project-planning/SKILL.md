---
name: project-planning
description: "Use when planning delivery: phases, milestones, schedule, Gantt, estimates, risks, dependencies, status."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [project-management, planning, schedule, risk, estimate, gantt, pmbok]
    related_skills: [requirements-to-backlog, change-and-closure, product-prioritization]
---


# Project Planning

Turn an agreed scope into a plan people can follow and check. In the kit it is `B2-Project-Plan`. Tasks and status live in the tracker; the plan holds milestones, risks and agreements about how we work.

## When to use

- The scope is agreed: "how do we get there?", "how long will it take?"
- A phase, a release or a client schedule to lay out
- An existing plan no longer matches reality
- An infrastructure proposal from `operator` that needs scope and order: `references/replanning.md`

## 0. Does it need a plan?

| Project | Plan |
|---|---|
| T1, T2, or a solo hobby | None. A brief and a short ordered list of issues |
| T3 | Only with a client |
| T4, own product or internal | Milestones, risks, links to the records (`B2` §1, §3, §7) |
| T4 with a client | Add roles, estimates, communication, quality (§1 to §7) |
| T5 and up | All of `B2` |

A plan nobody will update is worse than none, because it still looks true.

## 1. Read first

`B1` for the goal and the kill criteria, `SRS-00` for the features, `SDD-00` for what must exist before what, `B5` of the previous phase for what went wrong last time. Then check the repositories and the tracker. **What's really there beats what the documents say.**

Ask how many repositories there are and what they are called. Don't assume.

## 2. Milestones

- Each ends in something a person can **use or see**. "Backend done" isn't one; "sign in and see an empty list" is.
- Exit criteria are written before the work starts.
- The riskiest part goes in the first milestone. Finding out late is what makes projects late.
- Every feature in scope belongs to exactly one milestone. Every milestone traces to a goal.
- Operations work counts: environment, database, pipeline, monitoring, backup. Get it from `operator`.

## 3. Dependencies and order

List what each item waits for. Three kinds: our own work, another person or team, an outside provider. The last two get an owner and a date to chase.

Draw it only when there are more than about six items. A small Mermaid flowchart does it; for dates use a Gantt chart (`references/gantt-patterns.md`).

## 4. Estimates

1. The person who builds it estimates it. For our own software that's `worker`.
2. Give a **range and a confidence**, with the basis: compared with X, counted from tasks, or a guess.
3. Very unsure? Use three points: (best + 4 × likely + worst) ÷ 6. The gap between best and worst is the real message.
4. Plan in **available hours**, not calendar days. Evenings and weekends are not five-day weeks.
5. Leave a visible reserve at the end of the plan. Hidden padding inside tasks gets used up quietly.
6. When agents do the building, plan around Panomete's review time. That's the part nobody else can do.

A date that was given to us is a **constraint**, not an estimate. Compare both openly. If they don't fit, there are only four moves: less scope, more time, more people (rarely helps late), or accepting a named risk. Lower quality isn't on the list.

How wide the range should be at each stage: knowledge base card `estimates-and-ranges`.

## 5. Risks

Write each as *because of [cause], [event] may happen, which would [effect]*. "Technical risk" is not a risk, it's a heading.

| Field | Rule |
|---|---|
| Probability, impact | High, medium, low. Start with the high-high ones |
| Response | Avoid, reduce, pass on, accept |
| Owner | A person or a position, never "the team" |
| Trigger | How we'll notice it's happening |

Three to seven live risks are enough to work with. A risk that has happened becomes an issue. Security and privacy risks come from `auditor`; the decision to accept one is Panomete's, and it is written down with a date.

Usual suspects for a small project: one person knows everything, time runs out in a busy month, a provider changes or limits its service, scope grows quietly, nobody restores the backup until it's needed.

## 6. Write it

- Kit project: fill `B2`, only the sections for the tier.
- One phase that needs more than a milestone row: `templates/phase-plan.md` (what, in which order, with which decisions) or `templates/implementation-plan.md` (who builds what in which cycle). Keep it next to `B2` and link it. One plan is active at a time.
- Branches and pull requests follow `CON-02-Git-Workflow`, which the tech lead owns. It has to exist **before** the first line of code, so check, and ask `worker` if it doesn't. The same goes for `AGENTS.md`: how to run the project and where things are, across all its repositories.
- Every plan has a definition of done and what must be true before the next phase.

Then `requirements-to-backlog` turns the plan into issues.

## 7. Keep it true

- Once per cycle: what finished, what moved, new risks, next milestone. Five lines.
- Report against exit criteria, not feelings. "80% done" says nothing; "4 of 6 criteria pass" does.
- Red is a normal colour. Bad news goes out the day it's known, with options.
- Two missed milestones in a row means the plan is wrong, not the people. Replan: `references/replanning.md`.
- A change to scope, date or cost goes through `change-and-closure`.

## Checks

- [ ] Every feature in scope is in one milestone, nothing extra crept in
- [ ] Exit criteria can be checked by someone else
- [ ] Estimates have a range, a basis and an owner
- [ ] The riskiest item is early
- [ ] Each outside dependency has a name and a date
- [ ] Definition of done and next-phase criteria exist
- [ ] Totals were counted from the source, not copied

## Pitfalls

- **Planning far ahead in detail.** Detail for the next milestone, outline for the rest.
- **Copying a task list into the plan.** It's out of date by Friday.
- **Trusting a proposal's assumptions.** "It deploys automatically" may not be true. Check with `operator`.
- **A team chart for one person.** Skip the RACI until there is a second person.
- **Exact dates on guesses.** Ranges first, dates when someone depends on them.
