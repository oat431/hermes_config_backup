---
name: product-prioritization
description: "Use when choosing what comes first: ranking ideas or features, a roadmap, saying no, changing priorities."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [product, prioritization, roadmap, rice, moscow]
    related_skills: [product-brief, requirements-to-backlog, project-planning]
---


# Product Prioritization

Choose what comes next, show why, and say what waits. The usual limit here is one person's evenings, so the real question is seldom "is it good?" but "is it better than the other thing?".

## When to use

- "What should I work on next?", "which feature first?", "help me cut this"
- Two people want different things
- A roadmap to write or refresh
- New information that may change the order

## 1. Make the list honest

1. Write every candidate at the same size. A feature and a whole product can't be ranked against each other.
2. Include what is **already started**. Finishing usually wins: unfinished work has cost its effort and returned nothing.
3. Include the invisible work: updates, debt, backups, a broken pipeline.
4. Remove anything without a problem behind it (`product-brief`).

## 2. Remove what isn't a choice

These go first and don't get a score: something broken for users now, a security hole, a legal duty, a signed deadline, and whatever blocks everything else.

## 3. Pick one method

| Situation | Method |
|---|---|
| Fewer than about eight items, one person | Value against effort, four boxes |
| Cutting a release to fit | MoSCoW, with musts at 60% of the time or less |
| Many items with real usage numbers | RICE |
| Waiting has a clear price | Cost of delay divided by duration |
| Which features please and which only prevent anger | Kano |

How each works, with the arithmetic: `references/methods.md`.

- **Value** is ours to judge, from evidence. **Effort** comes from whoever will build it. Never fill in someone else's estimate.
- Write the assumption next to the score. The conversation about it is worth more than the number.
- A close score is a tie. Break it by asking which one teaches us more, then which is easier to undo.
- If the result feels wrong, find the missing criterion and add it openly. Don't nudge the scores.

## 4. Decide and say no

Name **one** thing for now, at most two waiting. Then say what is not happening:

> Not now: **[item]**. Reason: **[criterion]**. Would change if: **[event]**.

A no without a reason comes back every week. "Later" without a condition is a no that nobody admitted.

When people disagree, agree on the criteria first, then score together. Whoever owns the money or the product decides; I put the consequences side by side.

## 5. Roadmap

Now, next, later. Outcomes, not a feature list.

| | Now | Next | Later |
|---|---|---|---|
| Detail | Specified | Problem known, solution open | A direction |
| Confidence | High | Medium | Low |
| Dates | A range | A quarter at most | None |

- Every row has the outcome it serves, its confidence, and what it depends on.
- A date goes in only when someone outside depends on it. Then it's a commitment and belongs in the plan (`project-planning`).
- For a client or sponsor, show less detail and more certainty labels. Never two versions that disagree.
- In the kit it lives in `B1-Product-Brief` §7.

## 6. When to look again

At the end of a cycle, or when something real happens: evidence against an assumption, a cost that doubled, a dependency that failed, a changed goal. A louder request is not new evidence.

Record what moved and why, one line each. Changing order with a reason is good management; changing it weekly means the criteria are wrong.

## Checks

- [ ] Unfinished work was on the list
- [ ] Effort came from the builder
- [ ] Assumptions are visible next to the scores
- [ ] One thing is first, not five
- [ ] Every no has a reason and a condition

## Pitfalls

- **Everything is a must.** Ask what they would drop to keep it.
- **Precise nonsense.** RICE with four guessed inputs is a guess with a decimal.
- **The latest request wins.** Date of arrival isn't a criterion.
- **Basics lose to shiny things.** Sign-in that fails cancels out every delight.
- **The roadmap as a promise.** Label the confidence, or it will be read as a contract.
- **Starting something new because the current thing got boring.** Say it out loud, then let Panomete choose.
