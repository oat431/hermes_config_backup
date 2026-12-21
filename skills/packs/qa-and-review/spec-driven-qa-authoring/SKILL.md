---
name: spec-driven-qa-authoring
description: "Use when writing test plans or test cases from a spec, backfilling missing test documents, or checking a developer handoff."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [qa, test-cases, traceability, spec-gaps, auditor]
    related_skills: [test-strategy, release-verdict, threat-modeling, spec-driven-code-review]
---


# Spec-Driven QA Authoring

Turn an agreed spec into tests that trace back to it, and find the contradictions in the spec while doing so.

**Core idea:** the acceptance criterion decides what's right. Not the code, and not my guess. When two documents disagree, the finding is the disagreement.

## Three Jobs

| Situation | Do |
|---|---|
| Spec exists, no code yet | Spec gap check, then cases. The most useful time to be here |
| Code exists, test documents are missing | Backfill: spec gap check, read the code, cases, then results from real runs |
| Developer says "done, please check" | Check the handoff's claims first: `references/handoff-verification.md` |

Not for: testing a running app without a spec (that's an exploratory session, `test-strategy`), tests before code (TDD, `worker`), or reviewing one pull request (`spec-driven-code-review`).

## 1. Find the documents

| | Kit | Other projects |
|---|---|---|
| Expected behaviour | `SRS-NN` (stories, criteria, rules) | Stories, acceptance criteria |
| Design | `SDD-NN`, the API and data documents, ADRs | API spec, schema, ADRs |
| My output | `TP-NN-Feature-Name` | `docs/` or the tracker, wherever the project keeps it |
| Results | `TR-NN-Release` | The release record |
| Defects | The tracker, label `bug` | Same |

Follow the project's own layout and names. Read every file in full before writing. An empty search result on Windows may mean a path problem, so list the folder before concluding that something is missing.

## 2. Check the spec against itself

Compare in pairs. This finds problems while they are still cheap.

| Compare | With | Look for |
|---|---|---|
| Story | Acceptance criteria | Behaviour that no criterion covers |
| Acceptance criteria | API spec | A fallback in one, "required" in the other |
| Acceptance criteria | Database schema | A flow the schema can't support, a total that can be counted twice |
| API spec | Schema and criteria | Rate limits, error codes and paging that nothing tests |
| Security mechanism | Operations documents | A signing key with no way to rotate it |
| Error responses | The outside system's habits | It retries on 4xx, so a refusal becomes a loop |

Examples of each, with options: `references/spec-gap-patterns.md`.

**A gap is not a bug.** Give it its own label or an ID starting with `GAP-`, so the two are never counted together. It goes to whoever owns the requirement, with two or three options and what each one costs: `references/spec-gap-questions.md`.

**Don't finish a case whose expected result is in dispute.** Otherwise the developer builds one reading and the test checks the other. Write the rest meanwhile.

## 3. Write the cases

Each one has: an ID, the criterion it checks, level, automated or manual, where it lives, and priority. For automated tests, **the code is the case**; list its name, don't copy its steps. Write steps only for manual cases.

- At least one case per criterion, plus its refusals and boundaries (`test-strategy` → test design).
- Cover what the API spec promises: exact error body, required against too long, repeat calls, rate limit at N and N+1.
- Use real names: the real endpoint, the real class, the real message.
- Settle the ID scheme before writing. In the kit it's `TC-NN.n`. Several writers who each invent one produce references that point nowhere.
- Give each defect: steps, expected with its source, actual, environment, evidence, severity.

## 4. Fill in results honestly

- Only from a run that happened. Name the commit and the command.
- Not run is "not run". Not measured is "not measured". Never an estimated percentage.
- A skipped integration test is not a pass.

## 5. Check the traces

```bash
python scripts/trace_check.py <docs folder>
```

Lists requirements without a case, cases pointing at a requirement that doesn't exist, duplicate IDs, results for unknown cases, and `[placeholders]` left behind. For a project with other IDs, pass patterns with `--req` and `--case`. It compares IDs only; whether a test really checks its criterion still needs reading.

## Security Documents

System threats, security requirements and the secure-coding page belong to the security hat: `threat-modeling` and `security-review-pass`. Both also work when there is only a spec.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Expected result taken from the code | Take it from the criterion; the code may be what's wrong |
| Inventing a defect to fill an empty report | "No defects found in what was checked", and say what was checked |
| A defect that would fit any project | Name the endpoint, the input, the result |
| Changing a criterion so the test passes | Raise it with `designer` |
| Editing 28 template files to have 28 files | Write only what the tier asks for |
| Fixing the product during the check | Report it; `worker` fixes, and someone else re-checks |

## Finished When

- [ ] Every criterion has a case, or a recorded gap
- [ ] The trace check is clean, or each line it prints is explained
- [ ] Every result names the run it came from
- [ ] Open spec questions are with their owner, with options
