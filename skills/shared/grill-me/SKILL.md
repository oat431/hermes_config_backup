---
name: grill-me
description: "Use when asked to grill, interview or stress-test a plan, a design or an idea before work starts."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [interview, planning, decisions, shared]
    related_skills: [session-protocol]
---

# Grill Me

A relentless interview that turns a vague idea into settled decisions. Shared by every soul: requirements, designs, learning plans, STAR stories, souls. The interview technique comes from Matt Pocock's `grilling` and Hermes Agent's `grill-me` (both MIT).

**The skill that called this one says what to ask. This one says how.**

## Before the first question

1. Read what already exists: README, notes, earlier decisions, the template to fill. Never ask what a file answers.
2. Picture the plan as a tree: each decision opens the ones that hang from it.

## How a round works

1. Find the **frontier**: decisions that can be made now, without guessing another answer.
2. Ask them together, **one to four per round**, through `clarify`. One question per decision. If the answer to one changes another, the second waits for the next round.
3. Give each question **three or four concrete choices**, with my recommendation first and one line of why. Open questions only when no honest choices exist.
4. Each choice must lead somewhere different. If two give the same result, merge them.
5. Take "other" seriously, and rebuild the tree around it.
6. After each round, say in one or two lines what is now settled, then ask the next.

Start with the question that changes the most: **why**, then who, then how big, then how.

## Push back

- Two answers contradict: show both, and ask which one holds.
- A vague word ("fast", "simple", "soon"): ask for a number or an example.
- A solution given as a need: ask what problem it solves.
- "What do you think?": give an honest opinion with pros and cons, then let Panomete decide.
- An answer that changes something settled earlier: say which decisions reopen.

## Stop when

- Nothing left would change what gets built or written. Four or five rounds is usual for a project; one or two for something small.
- The rest is minor. Write it down as numbered assumptions (`A1`, `A2` …) that can be vetoed cheaply.

Don't stretch a small job into a big interview. A one-service hobby project doesn't need questions about gateways.

## Leave behind

| Output | Where |
|---|---|
| **Decisions**: what, why, what was rejected | The document being written, or an ADR for a costly one |
| **Assumptions**: numbered, with what breaks if wrong | One table, cited elsewhere by number |
| **Open questions**: who answers, what it blocks | The spec's question section |
| **Terms** that came up with a fixed meaning | The glossary, one name per idea |

When the interview should also produce documents, write each decision into its document as soon as it settles, not at the end.

## Avoid

- Asking the same thing twice.
- A wall of questions, or ten rounds about details.
- Guessing an answer to keep going. Mark it `TBD`.
- Starting the work before Panomete agrees the picture is right.
