---
name: requirements-elicitation
description: "Use when requirements are missing or vague: interview, needs, stories, acceptance criteria, integrations."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [requirements, elicitation, interview, user-stories, babok, srs]
    related_skills: [grill-me, spec-authoring, spec-driven-design]
---

# Requirements Elicitation

From "I have an idea" to requirements someone can build and test. The interview technique is in `grill-me`; this skill says **what to find out and in what order**. Writing the files is `spec-authoring`.

## When to use

- A new project or feature with no written requirements, or "grill me about this project".
- Requirements exist but are vague, or contradict each other.
- A feature depends on somebody else's API, account or webhook.

A written source (RFP, challenge README, API doc) already answers most questions: go to `spec-authoring`.

## 1. Discover first

1. Read the project README, `B1-Product-Brief`, existing specs and any meeting notes.
2. No brief? Offer to fill `B1` together: idea, why, users, core features, constraints, success. Two pages at most. It belongs to `manager`, so hand over the text; keep the original wording, it is the record of the first intent.
3. Settle the tier (T1 to T7). It decides how much to write.
4. Research unfamiliar tools (a bot platform, a payment provider) early, while the interview goes on, and feed the findings into later rounds.

## 2. Interview, broad to narrow

| Round | Settle |
|---|---|
| 1. Purpose | Why build it, for whom, what changes if it works, why existing tools don't do |
| 2. Scope | The smallest useful version, what is out, deadline or hobby pace |
| 3. Features | For each: the flow, what it shows, what it refuses, what happens when it fails |
| 4. Rules and data | Who may do what, what is stored, for how long, whose data it is |
| 5. Quality | Speed, availability, privacy, devices, languages, as numbers |
| 6. Contradictions | Read everything back. Where do two answers fight? |

Tie each question to a field in the document it fills: `references/question-bank.md`.

Ask about language, framework or hosting only as **constraints** ("must run on my homelab"). Choosing them is the architect's job.

### Questions people forget

- **"What happens when this part is offline?"** Desktop apps, bots and browser extensions aren't always running. If events would be lost: `references/hybrid-data-collection-pattern.md`.
- **"How complete is that data?"** Providers cap, hide and delay. If it is partial: `references/provider-limited-membership-pivot.md`.
- **"Whose data is it, and who sees it?"** Names and handles are personal data. Flag it for `auditor`.
- **"Who else owns a decision here?"** A client's account needs the client's consent, not ours.
- **"Is this one product or several?"** See the structure question below.

## 3. Shape

**Several services?** Ask before writing any story: one folder per service with a thin umbrella on top, or a single document? Lead with the first.

- The umbrella holds goals, the feature map, dependencies and links. It never copies a service's stories.
- Each service stands alone: someone can build it without reading the rest.
- One service, or a tiny project: don't split.

**Feature or not?** A feature is a slice a user can notice, numbered `F-NN`, with one `SRS-NN`.

## 4. Write a story that can be tested

> As a **[role]**, I want **[capability]** so that **[benefit]**.

- Three to five acceptance criteria, each Given / When / Then, each with **one** checkable result.
- Always one for the unhappy path and one for the empty case.
- Ranked must, should or could. If everything is a must, nothing is.
- Traces to a goal in `B1`. No goal means asking whether it is needed.
- Says **what**, never how. "Stored in Redis" is not a requirement; "back within 5 seconds of a restart" is.

A good set also covers business rules, non-functional targets with numbers, assumptions with what breaks if wrong, and open questions with an owner.

## 5. Confirm

Play the result back in plain words and get a yes before it becomes the baseline. One document at a time: two lines on what it says, the counts, then "review or continue?".

## Integrations with someone else's system

Four separate things, often confused. Ask for each on its own:

1. **Our key to call them** (API key or access token)
2. **Our app's identity** (OAuth client ID and secret; an ID alone authorizes nobody)
3. **Their call to us** (webhook address)
4. **Proof that the call is theirs** (signature or secret, only if their documentation says it exists)

Never write an assumed payload, header or retry rule into a spec as fact. Mark it open until a real sample or the official page confirms it. Details and the OAuth steps: `references/third-party-integrations.md`.

## Pitfalls

- **Writing everything before Panomete has seen anything.** One document, then a check.
- **Waiting for every answer before writing.** Write a section when it has enough.
- **Making up a number** to fill a field. `TBD` is honest.
- **One giant story file** for a platform. Every reader then reads everything.
- **Skipping the AI agents** as readers. They build from these files, so each must stand on its own.
- **An assumption that changed halfway** ("the login service *is* Keycloak"). Name the earlier parts that need another look.
- **Restructuring without asking.** Confirm the pattern on one service, then apply it to the rest.
