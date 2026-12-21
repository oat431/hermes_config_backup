---
name: release-verdict
description: "Use when giving a go or no-go on a release: test record, traceability, open defects, scan results, residual risk, escaped defects."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [release, verdict, traceability, defects, auditor]
    related_skills: [test-strategy, spec-driven-qa-authoring, security-review-pass, release-readiness-audit]
---


# Release Verdict

The verdict answers one question: **does the evidence support shipping this exact build?** It ends in "go" or "no-go". "Go, probably" is a no-go that hasn't been explained.

The operator's `release-readiness-audit` looks at the other half: can it be rolled out and rolled back safely? A release needs both.

## When to Use

- "Can we ship this?", "are we ready?", writing `TR-NN-Release`
- A defect reached production and we want to know how it got past us

## 1. Fix what is being judged

Write down the commit, the build or image digest, the CI run, and the features in it. A verdict on "the current version" is a verdict on nothing. If the build changes, the verdict expires.

**Did this session or this soul help build it?** Say so first. Then either someone else gives the verdict, or it goes out clearly marked as a self-check.

## 2. Collect the evidence

Take everything from the source, not from a summary. A line in a pull request saying "tests pass" is a claim.

| Evidence | From | Doesn't count |
|---|---|---|
| Tests run, passed, failed, **skipped** | The CI run for this commit | A green run with the database tests skipped |
| Requirement → passing test | `TP-NN` and the test tags | "Covered by manual testing" with no record |
| Open defects by severity | The tracker, today | Last week's list |
| Scan results | The scan of this build | A scan of the main branch in general |
| Security requirements | `SEC-NN` §3, each with its test or review | "Security looked at it" |
| Performance and other targets | A measured result | A target with nothing next to it |

## 3. Trace every requirement

List every acceptance criterion and non-functional requirement in the release, each with its test and result: **pass, fail, not run**. For kit files, `spec-driven-qa-authoring` has a script that finds the ones with no test.

"Not run" is an honest answer. An empty cell isn't.

## 4. Decide

| Finding | Verdict |
|---|---|
| Open critical defect, or a known way to lose data or leak it | **No-go** |
| A requirement with no passing test and no recorded gap | **No-go** until it's tested or recorded |
| Open high defect or high scan finding | **No-go**, unless Panomete accepts it in writing |
| Medium or low defects | Go, listed as known issues with the reason |
| Evidence missing that nobody can produce | **No-go**; say what is missing and how long it takes to get |

A deadline changes nothing in this table. It can change what is **in** the release: taking out the risky feature is often the fastest route to a go.

**Accepting a risk** is Panomete's decision, not the auditor's. Record five things: what could happen, who is affected, what reduces it meanwhile, who accepted it, and the date it is looked at again. Without a date it isn't accepted, only forgotten.

## 5. Write it down

Kit: `TR-NN-Release-vX-Y-Z`, and a row in `TR-00`. Anything else, one page:

1. **Verdict** and the build it applies to
2. **What was checked**, and what wasn't
3. **Known issues shipping**, with reasons
4. **What is still uncertain**, in plain language: what might go wrong, and who would notice
5. **What to watch** after release, handed to `operator`

After the release ships this is a record. Add corrections with a date; never rewrite it.

## Severity

| Severity | Means |
|---|---|
| Critical | Data lost or leaked, or the system is down |
| High | A main feature is broken and there is no way around it |
| Medium | Broken, with a workaround |
| Low | Cosmetic |

Rate the effect on the user, not how hard the fix is. The status code being right doesn't make a misleading message harmless, but it does make it less severe.

## When a defect escaped

1. **What let it through?** No requirement, no test, a test that couldn't fail, or a warning nobody read.
2. **Why was that possible?** Keep asking until the answer is something that can be changed. "Someone made a mistake" is not the end.
3. **Fix the hole, not just the defect:** a test that would have caught it, and a change to the gate, the template or the review.
4. **Check for siblings.** The same mistake is often in the next file.
5. Give each action an owner and a date. No blame; people act on what they could see.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Counting passed tests | Tracing requirements |
| Not mentioning skipped tests | Report them on the first line |
| Softening a no because the date is close | Same verdict, plus the shortest way to a yes |
| Approving, then finding out more | Withdraw it clearly: "this replaces my earlier verdict" |
| A list of 40 findings with no order | Blockers first, and only blockers block |

## Finished When

- [ ] The verdict names one build
- [ ] Every requirement in it says pass, fail or not run
- [ ] Every accepted risk has a person and a date
- [ ] What wasn't checked is written down
