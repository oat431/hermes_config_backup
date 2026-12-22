---
name: interview-prep
description: "Use when an interview, live coding round, take-home task or technical challenge is coming up, when answers, stories or answer cards should be written, rehearsed or reviewed, or when one has just taken place."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [interview, star, behavioural, live-coding, take-home, answer-cards, mock]
    related_skills: [career-artifact-prep, career-coaching, grill-me, web-research]
---

# Interview Prep

Practice aloud beats reading. Every piece here exists so that Panomete can say something true, clearly, under pressure.

## 1. First, four facts

1. **Date, time, place or link.** Without a date no countdown plan.
2. **Kind of round:** talk with HR, panel, live coding, take-home and its defence, final talk. It decides everything below.
3. **What did they write?** Read the invitation line by line; it usually says what is judged.
4. **Is this an application, or an exercise?** And: still employed? Then discretion matters.

**Coding round or call:** check the tools on the real computer **today**. Compiler, editor, screen sharing, microphone. A missing tool does more harm than a missing answer.

## 2. Where things go

`career/` holds what is true about the user in every interview: profile, stories, scripts, who did what, positioning. `<company>/` holds what is about them. Structure: `references/vault-structure.md`. A fact found while preparing goes back into the master profile.

## 3. What to build

| Round | Build |
|---|---|
| Any | **Battle card,** one page: who they are, who sits there, three messages, five questions for them, logistics |
| Panel, manager | Advert line by line against evidence (have, partly, missing), stories, scripts for the awkward questions |
| Technical talk | Answer cards for the gaps, most asked first |
| Live coding | `references/live-coding-round.md`, with a practice repository |
| Take-home | Section 6 |

Little time? Build less and rehearse more.

## 4. Stories

`references/stories.md`: which ones are needed, how to draw them out, how they are told. Spoken 60 to 120 seconds, result early. **An invented story breaks at the second question.** If the dramatic version never happened, tell the principle and the real, smaller case.

Every raw answer goes through `references/risky-answers.md` before it is rehearsed.

## 5. Answer cards

One card per study note, from `templates/answer-card.md`, in the folder `note/` next to the notes, with an index.

- An answer takes **20 to 45 seconds aloud**, the conclusion first.
- A flow chart for a decision, a small table for a comparison, code only if it shows the mechanism.
- Personal experience is linked, never copied into a card.
- Ends with five to eight one-liners for the last ten minutes.
- Facts checked against the current documentation. A question without a card stands in the index as "no card yet".
- In the language of the interview.

## 6. Take-home and its defence

- Follow the README on a clean copy, with the project's own environment, as the reviewer will.
- Decisions with their reason in a short log; it becomes the thread of the talk. No extras that nobody asked for.
- **Rehearse the defence** in five rounds: walk through it, correctness under load, numbers, "why this and not the simpler way?", edge cases. Two or three questions each, then the follow-up a real interviewer would ask. Most time on the weakest point.
- What AI helped with is said openly if asked, and every line can be explained.

## 7. Review of a preparation

Read all of it, then test claims against reality: `bash scripts/audit_github_evidence.sh <user> [word]`. Do promised repositories exist, are they public, do they have what the README says? Report by urgency with minutes needed: must before the interview, should, can wait. Name one path, not five.

## 8. The last day, and after

- **Less than 24 hours:** one mock interview, one walk through the code, the battle card, sleep. No new topics.
- **Mock:** one question at a time, wait for the answer, then: what worked, what was missing, a better first sentence. No comfort instead of criticism.
- **Same evening:** questions asked, answers that slipped, promises made, how it felt. Thank-you mail within a day, sent by the user. New facts go to `career/`.

## Must not

- Write a claim the user can't defend.
- Publish employer code as a proof of skill.
- Leave meeting links, codes or phone numbers in a note that leaves the private vault.
