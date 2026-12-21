---
name: checklist-audit
description: "Use when auditing, updating, writing or applying a checklist: is it current and complete, does this project meet it, which checklist fits."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [checklist, audit, gap-analysis, launch, auditor]
    related_skills: [document-audit, release-readiness-audit, test-strategy, knowledge-vault-curation]
---


# Checklist Audit

Two different jobs share the word "check". Settle which one it is before opening anything.

| Asked | Job | Go to |
|---|---|---|
| "Is this checklist still good?" | Audit **the checklist** | Part A |
| "Check this project against it", "are we ready?" | Apply it **to a project** | Part B |
| "Make one for X" | Write a new one | `references/checklist-library.md` |

A release or deployment checklist, or whether a release can go out: `operator`, with `release-readiness-audit`.

# Part A: Audit the Checklist

**Findings first, changes after a yes.** Panomete wants to see the proposal before a file is touched.

1. **Read it completely,** and the other files in its folder. They share tiers, links and wording.
2. **Take its measurements:** sections, items, last updated, links that lead nowhere, sections without a row in the tier table.
3. **Compare with the sources:** the vault's notes on that subject, then current official documentation for anything with a version. Only cite what you opened.
4. **Look for what's always missing:** personal data, data quality, upkeep after launch, secrets, sign-in and permission errors, graceful stop, routing and forms in a frontend. For databases and AI, `references/database-and-ai-gaps.md` has the list per engine.
5. **Report:**

| # | Finding | Source | Weight | Where |
|---|---|---|---|---|
| 1 | No item on object-level permission | OWASP API Top 10 (2023), first entry | 🔴 gap | §4 |

🔴 something important is missing · 🟡 there, but weak or out of date · 🟢 nice to have · ✅ strong, leave it

6. **After the yes, change it in one pass:** strengthen an existing item before adding a new one. Then renumber, update the tier table, the short check at the end, links and the date. Ask before removing an item.
7. **Check the result:** numbers without gaps, a tier row per section, links that work. Report before and after.

**An item is good when** someone can tick it without an argument: one line, one thing, checkable. An item that needs a paragraph belongs in the reference note, with a link.

**Watch for:** a list that only grows, the same item in three files, an old number treated as a fact, and advice for a size the project doesn't have.

# Part B: Apply It to a Project

1. **Read the whole checklist first,** including its tier table.
2. **Settle the tier before ticking anything.** State the project's tier, how it really runs, and which sections don't apply, with the reason. For the tier questions: `choosing-a-tier` in the knowledge base.
3. **Go through it with proof:**

| Mark | Means | Needs |
|---|---|---|
| ✅ | Done | The command, file and line, or result that shows it |
| 🟡 | Partly | What is missing |
| ⬜ | Not done | Whether it's planned |
| ➖ | Doesn't apply | The reason, every time |
| 🔒 | Waiting | The question it waits for |

"Obviously fine" is not proof.

4. **A recorded decision beats the checklist.** If the team chose differently on purpose, note it as an agreed exception with a link to the decision. Don't quietly follow the checklist instead.
5. **Report:** what blocks, what can wait, what needs an answer. Open points become issues, or numbered questions in the project's own list.
6. **Small safe fixes only if asked for,** each one checked afterwards. Anything larger goes to `worker`. If this soul fixes it, somebody else judges it.

Keep the filled-in copy with the project. The checklist in the vault stays clean.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Ticking from memory | Look, run, count |
| Every section for a prototype | Its tier decides |
| Copying an item into every file | One owner; the others have one line with a link |
| Changing a shared section in one file of a family | The parent first, then each variant, then compare |
| "Fixed" because an earlier report says so | Check it again |

## Finished When

- [ ] Every mark has its proof or its reason
- [ ] The three things that matter most are at the top
- [ ] Nothing in the vault changed without a yes
