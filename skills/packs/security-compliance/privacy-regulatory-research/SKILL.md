---
name: privacy-regulatory-research
description: "Use when a product stores, shows, matches or shares data about people: PDPA, lawful basis, consent, notice, retention, deletion, data breach."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [privacy, pdpa, data-protection, compliance, auditor]
    related_skills: [threat-modeling, security-review-pass, document-audit]
---


# Privacy and Regulatory Research

Find out which duties come with the data, and turn them into decisions the product can build. Default law: Thailand's PDPA.

**Core idea:** start with what happens to which data, for what purpose. The law comes second; without the facts it only produces general advice.

**This is product guidance, not legal advice.** Say so in every result. Sensitive data, children, health, employment, finance, large-scale tracking or a dispute: name it, and send Panomete to a lawyer. Never write "PDPA compliant".

## When to Use

- A feature collects, matches, displays or passes on anything about a person
- `B4-Privacy-and-Compliance` has to be written or checked
- Personal data may have leaked: read **Breach** first, because a clock is running

## 1. Write down the facts

Who decides, where the people are, where it's hosted, and for every field: where it comes from, what for, who sees it, how long. Include what gets **derived** (scores, ranks), and logs, exports, caches and backups.

## 2. Is it personal data?

Yes, if it leads to a living person directly or in combination. When in doubt, treat it as yes.

- Public isn't free. A visible username is still personal data, and showing it somewhere new is a new use.
- Lowercasing, hashing or replacing a name doesn't make it anonymous if we can still link it back.
- A score, a rank or a payment becomes personal the moment it's tied to a name.
- Messages and payments can reveal health, religion, politics or sexuality. That's sensitive data, with stricter rules.

## 3. One lawful basis per purpose

Never one for the whole system. Registration, internal matching, **public display**, security logs, billing and analytics are separate rows.

| Basis | Fits | Check |
|---|---|---|
| Contract | What the user asked for can't be done without it | Really necessary, or just handy? |
| Consent | It's optional | Asked beforehand, separately, in plain words, with a record; as easy to withdraw as to give |
| Legal duty | Tax and accounting records | Which law, how long? |
| Legitimate interest | Preventing abuse, security logs | Written down: purpose, necessity, and why it doesn't outweigh the person |

- Typing a command isn't consent to everything that follows.
- Consent that's a condition for the service isn't free. Keep public display as its own choice, off by default.

## 4. Build it in

- **Less:** leave out every field nobody can explain.
- **Notice:** who, what for, on what basis, which data, where from, who gets it, where it's hosted, how long, which rights, how to reach us. Data from another source has its own deadline.
- **Rights:** a way to see, correct, hide, withdraw and delete, also for someone who can no longer sign in. Don't ask for more identity than needed.
- **Retention:** a period per field, and something that really deletes. "As long as necessary" isn't a period.
- **Deletion reaches everywhere:** public page, cache, logs, exports, backups.
- **Matching:** a stable ID beats a name. Names collide and get borrowed, so ambiguous matches wait for a person, and there's a way to correct them.

Anything shown publicly: `references/public-display.md`.

## 5. Who is responsible?

Whoever decides **why and how** is the controller. Whoever only follows instructions is the processor. Facts decide, not the contract: a developer who reuses the data is a controller too. Between the two there's a written agreement: instructions, security, sub-processors, location, help with requests, breach reporting, deletion at the end, no use of their own.

## 6. Look it up

1. The law, the gazette, the regulator
2. The regulator's guidance and translations
3. Law firms and articles, to find the right question
4. A supplier's privacy page: facts about their data flow, never our basis

Give section, link and date. The Thai text is what counts; the English ones are unofficial. Couldn't open a page? Say so, don't fill the gap. Known sections and links: `references/thai-pdpa.md`.

## Breach

1. **Write down the time** we became aware. Everything counts from there.
2. Stop it and keep the evidence, with `operator`.
3. Assess: what data, how many people, what could happen to them?
4. **Risk for people:** tell the PDPC without delay, within 72 hours where possible.
5. **High risk:** also tell the people themselves, with what they can do.
6. No risk: write down why, with proof. That's needed too.

Processors report to their controller within 72 hours at the latest; agree on something faster. Panomete does the reporting, with a lawyer where needed. This soul prepares the text.

## 7. Result

The bottom line in three to five sentences, then: data table, purposes with their basis and how certain that is, what to build (must, should), retention, open legal questions, sources with date, "not legal advice". In the kit: `B4` §1 to §3 from T3 and T4, with the breach procedure linked from `O2`.

Mark the certainty: "the law says", "careful choice", "depends on", "ask a lawyer".

Security measures belong to the security hat. This page says **what** needs protecting and why, not how.

## Common Mistakes

| Mistake | Instead |
|---|---|
| "It's public, so it's allowed" | A new use needs its own basis |
| Relying on the platform's privacy notice | It covers them, not us |
| "Small businesses are exempt" | Only from some record keeping; look up exactly what |
| Deleting the row and forgetting the export | List every copy |
| Real data in tests, issues or screenshots | Made-up data |

## Finished When

- [ ] Every field has a purpose, a basis, a period and a reader
- [ ] Public display is its own choice
- [ ] Deletion was followed through every copy
- [ ] Each legal statement has a section and a date
- [ ] What needs a lawyer is named
