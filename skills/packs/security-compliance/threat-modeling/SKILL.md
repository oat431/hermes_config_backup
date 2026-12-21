---
name: threat-modeling
description: "Use when asking what could go wrong with a design before it is built: threat model, trust boundaries, STRIDE, abuse cases, security requirements."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [threat-model, stride, security, design, auditor]
    related_skills: [security-review-pass, spec-driven-qa-authoring, privacy-regulatory-research]
---


# Threat Modeling

Think like an attacker while changing the design is still cheap. A spec is enough; no code is needed.

**Core idea:** four questions. What are we building? What can go wrong? What do we do about it? Did it work? Everything below serves one of them.

## When to Use

- A feature with sign-in, money, personal data, uploads, or input from outside (`SEC-NN`)
- A new system, or a new connection to another one (`SEC-00` §1)
- The design changed: a new entrance, a new kind of data, a new outside party

Not needed for a change that adds no entrance, no data and no permission. Say so in one line and move on.

## 1. What are we building?

Read the architecture, the API contract, the data design and the decisions. Then write down:

- **What is worth protecting:** data, money, accounts, reputation, the service staying up
- **Who might want it:** a stranger, a signed-in user, a former helper, a careless owner, a compromised supplier
- **Every entrance,** with who can reach it: internet, home network, only between containers. Include admin pages, webhooks, scheduled jobs and the deployment pipeline
- **Trust boundaries:** every place where data goes from less trusted to more trusted

A Mermaid diagram with the boundaries as `subgraph` helps more than a page of text. "Only on the home network" is a boundary as well, though a weak one: one infected device is inside.

## 2. What can go wrong?

Per entrance and per boundary:

| | Question | Usual answer |
|---|---|---|
| **S**poofing | Can someone pretend to be another user or system? | Sign-in, signed webhooks |
| **T**ampering | Can data be changed on the way or at rest? | TLS, signature, constraints |
| **R**epudiation | Could someone deny having done it? | An audit log they can't edit |
| **I**nformation disclosure | Who can see more than they should? | Permission per object, less data |
| **D**enial of service | What is expensive to answer? | Limits on size, rate and time |
| **E**levation of privilege | How does a user become an admin? | Checks on the server, least privilege |

Then **abuse cases**, which STRIDE misses: using the feature exactly as built, for something it wasn't meant for. "As a prankster I register someone else's handle, so that their score shows under my name." The cure is often a business rule.

For AI features add: text from outside that tries to give orders, and a model with more rights than the user.

## 3. What do we do about it?

Rate likelihood and impact as low, medium or high. Then choose one:

| Choice | Means |
|---|---|
| **Avoid** | Leave the feature or the data out. Often the best |
| **Reduce** | A control, as early and as cheap as possible |
| **Pass on** | Someone else carries it (payment provider). The duty towards users stays |
| **Accept** | Panomete decides, with a reason and a date to look again |

Two checks on the set of controls. **Do they fail together?** Three layers that all trust the same token are one layer. **What happens when one is down?** If the sign-in service, the key store or the log can't be reached, the answer should be "refuse", decided beforehand.

Every control becomes a requirement that can be tested. In the kit that's `SEC-R-NN.n` in `SEC-NN` §3, with an ASVS reference and the test that proves it.

- Weak: "Webhooks must be secure."
- Good: "A webhook older than 5 minutes, or with a wrong signature, is refused and changes nothing."

Keep it short. Ten threats that get handled beat sixty in a table.

## 4. Did it work?

- Each requirement has a test case, or a line in the review (`security-review-pass`).
- We would notice an attempt: the important ones leave a line in the log, and someone gets told.
- What remains is written down in plain language.
- It says when to look again: new entrance, new data, new supplier, an incident, or once a year.

## Only a Spec?

Then the findings are about the spec: "no limit on the body size is mentioned", not "there is no limit". Mark as **promised** what a document claims, and as **checked** only what was seen in code or in a test. A worked example, from architecture to findings: `references/worked-example.md`.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Starting with STRIDE on a blank page | First the entrances and boundaries |
| Only the public side | Also admin, backups, pipeline, suppliers |
| Listing every attack there is | The ones that fit this system |
| A control with no test | Write it so that a test can fail |
| Written once, never opened again | Update it with the design, in the same change |
| Personal-data duties mixed in | Those belong in `B4`: `privacy-regulatory-research` |

## Finished When

- [ ] Every entrance is listed, with who can reach it
- [ ] Each serious threat has a choice and an owner
- [ ] Each control is a requirement someone can test
- [ ] It says when it gets looked at again
