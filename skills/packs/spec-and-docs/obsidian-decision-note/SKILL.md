---
name: obsidian-decision-note
description: "Use when settling a general tech debate as a lasting vault note: X vs Y, when not to use X."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [obsidian, decision-note, tradeoffs, writing]
    related_skills: [technology-selection-trade-study, spec-driven-design]
---

# Obsidian Decision Notes (oralita_md)

## When to Use

- Panomete asks for a verdict ("what do you think about X") and wants it kept, in `VAULTS_ROOT/oralita_md/personal/note`.
- They frame a technical argument with two camps ("some said A, some said B") and want it settled.
- Extending the series: `NOTE_06_monolith-first-decision.md`, `NOTE_07_when-not-to-use-graphql.md`, `NOTE_08_ui-library-vs-own-design-system.md`, `NOTE_09_api-aggregate-vs-client-composition.md`.

**A decision note is general** ("when is GraphQL the wrong choice?"). A decision about **one project** is an ADR in that project: `spec-driven-design`. Not for how-to notes, meeting notes or checklist items either.

## Non-negotiable house style

File name `NOTE_NN_kebab-case.md`: the next free number in the folder, then the *decision axis*, not the topic. `NOTE_09_api-aggregate-vs-client-composition.md`, never `notes-on-x.md`.

Structure, in this order:

1. YAML frontmatter, single line: `tags: [domain, decision-notes, tradeoffs, software-engineering]` — always include `decision-notes` and `tradeoffs`.
2. `# Title` stated as a decision or question, not a noun phrase. Siblings use "When NOT to Use X", "X First: When NOT to...", "A vs B".
3. Blockquote header with exactly three lines: `**Created:**` (real date from `date`, never guessed), `**Grew out of:**` (the concrete trigger — usually *the checklist gap* naming the vault checklist path it extends), `**The question:**` (the user's actual question, restated).
4. `## TL;DR` — a numbered verdict list. Lead with the recommendation, not the background.
5. Numbered `## N. Section` body — tables, concrete numbers, anti-pattern tables.
6. `## Key takeaways` — bullets, each a claim with its consequence.
7. `## Links` — vault checklist paths + `[[wikilinks]]` to adjacent decision notes.

## Two rules that make these notes good instead of generic

**Anchor to a checklist gap.** Search `VAULTS_ROOT/swe-knowledge/checklist/` for the relevant checklist first (e.g. `api-checklist/api.md`) and name the section in "Grew out of" and "Links". A checkbox can't carry the *why* — that is the note's reason to exist. Verify the gap is real by grepping the checklist for the topic; don't claim a gap that isn't there.

**Compute the numbers, never hand-wave them.** These notes are persuasive because they carry real arithmetic. Use `execute_code` for availability multiplication (0.999^n and monthly minutes on a 43,800 min month), latency models, cache-variant counts, connection-pool multipliers. Cite the modelling assumptions in-line. If the honest model *undercuts* the popular argument, say so — that reversal is the most valuable content in the note (e.g. client-parallel vs backend-aggregate latency is a tie, so latency is not the deciding axis).

## Mermaid: decision trees only, and validate before writing

The user prefers Mermaid flowcharts over tables for **decision trees / selection criteria**; keep plain tables for costs, trade-offs and anti-patterns. One `flowchart TD` after the TL;DR is the pattern.

Mermaid is silently fragile in Obsidian — validate before finishing:

- Quote **every** node label: `Q1{"Same bounded context?"}` `R1["Ship it"]`. Bare parentheses and slashes in unquoted labels break rendering.
- Use `<br/>` for line breaks inside labels; `-->|Yes|` for edge labels; reachable terminal node per branch.
- Verify with node: extract fenced `mermaid` blocks, assert 1 block, count `-->` edges, assert no bracket line lacks quotes, assert total ``` fences is even.

## Finish by linking, then offer the checklist update

Wikilinks must resolve to notes that actually exist in the same folder — list the directory before writing. After writing, offer (do not unilaterally edit) adding the missing item to the swe-knowledge checklist, since that is the durable follow-through.

## Write it in one pass

`write_file` the whole note at once — never build it incrementally with appends. Read two sibling notes first for tone; the prose is direct, declarative, opinionated, and uses "🔴/🟡" or bold for verdicts. Avoid hedging: the value of the note is that it takes a position.

## The agents' copy

A note that settles how agents should decide deserves a short decision card too. Propose one for `AGENT_KB_ROOT/designer/decisions/`: the decision, why, the cost accepted, when to revisit, and a pointer to the note.
