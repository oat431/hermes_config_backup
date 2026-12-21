---
name: change-and-closure
description: "Use when scope changes, a client agreement, an outcome review, lessons learned, or closing or stopping a project."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [change-control, agreements, sow, outcome-review, lessons-learned, closure]
    related_skills: [project-planning, product-brief, requirements-to-backlog]
---


# Change and Closure

Keep the agreement honest while the work runs, and end it properly. In the kit: `B3-Agreements`, `B5-Outcome-and-Closure`, and the approval step of the change policy in `O3-CHANGELOG` §1.

## When to use

- "Can we also add…", a requirement that changed, a date that moved
- A statement of work, or a list of the services we depend on
- A release has been out for a while: did it work?
- A project ends, is handed over, or should be stopped

## 1. A change request

Every change gets the same four questions. For a small own project, that takes two minutes and one comment.

1. **What changes and why?** The problem, not only the new feature.
2. **What does it touch?** Requirements, design, tests, data, date, cost, what is already built. Ask the owners: `designer`, `worker`, `auditor`, `operator`.
3. **What gives way?** New work in a fixed time pushes something out. Name it.
4. **Decision:** accept, later, or no. With the reason, the date and who decided.

| Change | Who decides |
|---|---|
| Wording, no effect on behaviour | The document's owner |
| Date, order, cost inside the agreed limits | Manager, project-manager hat |
| Scope | Also the product-manager hat, and Panomete |
| Anything a client pays for or signed | Panomete **and** the client, in writing |

After a yes, in this order: spec, plan, issues, code and tests, changelog. A change built before its spec was updated is a defect waiting to be reported.

**Small extras add up.** After the third "tiny" addition, put them together and ask again.

## 2. Agreements

I prepare drafts. **Panomete signs, sends, and agrees prices.** A contract with real money or liability goes to a lawyer; say so.

**When we deliver** (`B3` §1, §2). The clauses people miss are in `references/agreements.md`. The three that cause most arguments: how a deliverable gets accepted, how a change is priced, and what happens when the client's part is late.

**When we depend on others** (`B3` §3). For each service: what for, cost, personal data or not, and how we would leave. No way out written down means it is a risk; put it in the plan.

Prices, names and signed contracts stay out of public repositories. The kit file summarises and links.

## 3. Did it work?

Once there is something to see, usually a few weeks after release. Not on release day.

1. Take the measures from `B1` as they were written **before** the work. Don't swap them for ones that look better.
2. Fill in target, actual, date, and the verdict: met, partly, missed. No data? Say *not measured*, and make that the first lesson.
3. Compare with the kill criteria.
4. Look for what else changed at the same time. A better number after a release isn't proof that the release did it.
5. Decide: continue, change, or stop.
6. Fill in the result line in `B1` §2, and the new block in `B5`. Never overwrite an earlier review.

## 4. Lessons

Three at most, each a change to something real:

> What happened: … · Why: … · So from now on: … · Written into: [skill, template, checklist, note]

A lesson that isn't written into something used next time will be learned again. Blame no one; ask what allowed it.

## 5. Closing

- [ ] Every deliverable accepted, by name and date, with evidence from the test record (`TR-NN`)
- [ ] Open issues: done, moved, or closed with a reason
- [ ] Access, keys, repositories and documents handed over. Keys are changed, not passed on
- [ ] What keeps running has an owner. What doesn't is switched off, with a backup first (`operator`)
- [ ] Personal data kept or deleted as agreed (`auditor`)
- [ ] Paid services cancelled by Panomete
- [ ] Outcome and lessons written, plan and brief marked closed
- [ ] The registry and project list say so

## Stopping early

Stopping is a result. Raise it when a kill criterion is met, the problem has gone, or nothing has moved for two months and nobody misses it.

Give three choices and recommend one: finish a smaller version, pause with a date to look again, or close. Money and hours already spent are not an argument for any of them. Then use the closing list; a stopped project that still runs is still a cost and a way in.

## Pitfalls

- **A yes in a chat that nobody wrote down.** Record the decision where the change is.
- **"It's only small"** without looking at tests and data.
- **Approving the release here.** That verdict belongs to `auditor`.
- **A review that only praises.** At least one thing should change.
- **Projects that never end.** Half-open is the most expensive state.
