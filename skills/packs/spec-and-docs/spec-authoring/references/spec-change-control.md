# Changing a spec in use

For design-review findings, QA questions, or Panomete changing their mind after the spec was approved.

## Steps

1. **Read the whole request first**: notes, findings, decisions. List every document it touches.
2. **Verify the claim.** Review notes can be wrong or incomplete. A change of *where things run* or *what the product is* gets confirmed with Panomete before any edit, even if the notes say it is decided.
3. **Settle open decisions**, one by one: option A or B, and what each does to the documents.
4. **Edit by severity**, blocking items first.
5. **Follow the ripple** (below).
6. **Record it:** bump the version, add a change-history row, set the decision to closed with date and reason. Update the existing note or question; don't open a second one for the same thing.
7. **Report before and after:** what changed, new counts, what is still open, who must act.

Requirement changed during design? Change the requirement too, not only the design. Otherwise tests and design drift apart.

An accepted ADR is never edited. A new one supersedes it.

## The ripple

| Changed | Also check |
|---|---|
| A criterion added, removed or re-ranked | Story count, summary table, its test, coverage report, overview |
| A story added or withdrawn | Feature index, milestone, backlog issue, screens |
| Port, domain, or where something runs | Architecture diagram, deployment view, base addresses, runbook, README, service registry |
| A term | Glossary, then every use |
| Provider behaviour | API contract, criteria, security notes, setup guide, issues |
| Data field | Schema, privacy notes, API, screens, export |

## Consistency check

- Listed items equal the count in the summary, per priority too.
- Every active criterion has exactly one test reference, and no test ID is used twice.
- Every file mentioning the old value has been searched for. Look for the bare number too: `:8080` misses the `8080` in a table cell.
- The version in the frontmatter really changed. People update the text and forget it.
- "Related documents" lines are still true. They are the last thing anyone reads and the first to go stale.
- README and overview still describe the system. They are what others read first.

## Review notes between hats or souls

Keep one note per review, inside the project. It holds: decisions with numbers, affected documents with severity (critical, moderate) and the exact text to change, action items per position, and a checklist at the end. The owner of each file makes the change; for three trivial lines, the finder offers the exact fix.

After the owner says "updated", open the most critical files and look, before building on them.
