---
name: product-brief
description: "Use when deciding whether to build something: problem, evidence, success measure, kill criteria, scope, value."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [product, discovery, brief, strategy, metrics, business-case]
    related_skills: [grill-me, product-prioritization, requirements-elicitation]
---


# Product Brief

Decide **whether** something deserves building, and write the answer on one page. In the kit that page is `B1-Product-Brief`. What it must do in detail comes later, from the designer's `requirements-elicitation`.

## When to use

- "I have an idea", "should I build this?", "is it worth continuing?"
- A project has code but nobody can say what success looks like.
- A bigger bet needs a business case or a comparison of options.

**Not for:** choosing between ideas that already have a brief (`product-prioritization`), or detailed requirements.

## 1. Look before asking

1. Is there a brief, a README, or an older project that already does this? Check the service registry and the project folder.
2. Keep Panomete's own first words. They are the record of the intent, and they get lost in polishing.
3. Mark every gap `[?]`. A gap is a question for the interview, not a blank to fill with something plausible.

## 2. Settle these, in this order

Use the technique in `grill-me`: small rounds, with choices.

| # | Question | A good answer | A warning sign |
|---|---|---|---|
| 1 | What is the problem? | Describes a pain without naming a feature | "They need a dashboard" |
| 2 | Who has it? | A group you could name three people from | "Everyone" |
| 3 | What do they do today? | A workaround that costs time, money or nerves, and how often | "Nothing", which often means it doesn't hurt |
| 4 | Why now? | A deadline, a change, a limit reached | "It would be cool". Fine for a hobby, if it says so |
| 5 | What changes if it works? | One measure, a target and a date | "People like it" |
| 6 | What would make us stop? | A result, agreed before starting | "We'll see" |
| 7 | What are we not doing? | At least two real things | An empty list |
| 8 | Why ours, when others exist? | One difference that matters to the people in row 2 | "Ours will be better" |
| 9 | Who keeps it running afterwards? | A name, and hours per month | Silence |

Also ask what happens if nothing is done. If the honest answer is "not much", say so.

**Learning is a legitimate reason.** For a hobby or practice project, write the goal as what Panomete wants to be able to do afterwards. Don't invent customers for it.

A feature request hides a problem. Ask "what would you do with it?" until the answer stops being a feature.

## 3. Check the evidence

Say which kind each claim is. They look the same in a finished document.

| Strength | Kind |
|---|---|
| Strong | What people did: usage, workarounds, money spent, support questions |
| Medium | What several people described from their own past |
| Weak | What people say they would do. What a sponsor says users want |
| None yet | Our assumption. Allowed, if labelled |

- Ask about the last time it happened, not whether they would use it.
- Spend on research in proportion to the risk. A weekend project needs one honest conversation, not a study.
- Find the assumption that would sink the idea if it were wrong, and test that one first, in the cheapest way.

## 4. Define success

One **outcome** measure, its value today, the target, the date. Add one **guardrail**: the thing that must not get worse. Traps and examples: `references/success-measures.md`.

Then the kill criteria. Agree them now; they can't be chosen fairly after the work is done.

## 5. Cut the scope

- **In:** the smallest version that can prove or disprove the hypothesis.
- **Out:** said aloud, with a reason.
- **Later:** ideas that came up, parked without a promise.

Ask `designer` whether it is feasible and what the expensive part is **before** promising anything. Ask `auditor` early if personal data, health, money or children are involved.

## 6. Settle the tier

T1 to T7. It decides how many documents exist, so it is the cheapest place to save work. The decision flow is in the knowledge base card `choosing-a-tier`. Choose for what the project **is**, not what it may become; moving up later only adds sections.

## 7. Write it

- Copy the kit's `B1`, keep only the sections for the tier. T1 needs problem, hypothesis and tailoring; that is half a page.
- T4 and up: value and rough cost. T5 and up: options, always including "do nothing". Full structure for a real investment: `references/business-case.md`.
- A section that passes a page moves to its own template.

Finish by playing it back in four sentences: problem, who, how we'll know, when we stop. Get a yes. Then it goes to `designer`.

## Checks before handing over

- [ ] The problem contains no feature
- [ ] Every claim is marked as evidence or assumption
- [ ] The measure has a value today, a target and a date
- [ ] Kill criteria and "not doing" are filled in
- [ ] Tier has a reason
- [ ] Open questions have an owner

## Pitfalls

- **Writing the brief for a decision already made.** If the answer can't be no, it's an announcement.
- **Five success measures.** Then any result can be called success.
- **Growing the brief.** It is the shortest document in the project. Detail belongs to the spec.
- **Enterprise paperwork for a hobby.** No payback calculation for a to-do app.
- **Treating a no as a failure.** Stopping an idea in an hour is the best return this skill has.
