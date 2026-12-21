---
name: pr-follow-up-review
description: "Use when a pull request was fixed after review and needs a fresh check, or when working through review findings one by one."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [pull-request, re-review, qa, verification, auditor, worker]
    related_skills: [spec-driven-code-review, release-verdict]
---


# PR Follow-Up Review

Findings were reported, fixes were pushed. Now somebody has to find out whether they're really fixed.

**Core idea:** a follow-up is a new review of the current commit. The author's summary and the earlier verdict are both claims to check.

| You are | Use |
|---|---|
| The reviewer (`auditor`) | This page |
| The one fixing (`worker`) | `references/fixing-findings.md`, then stop and ask for this page |

Never both on the same PR.

## 1. Get the current state

Reviews, line remarks and ordinary comments live in three different places, and the web page may hide some:

```bash
gh pr view <n> --json headRefOid,baseRefOid,state,mergeStateStatus,reviewDecision,statusCheckRollup
gh api repos/<owner>/<repo>/pulls/<n>/reviews --paginate
gh api repos/<owner>/<repo>/pulls/<n>/comments --paginate
gh api repos/<owner>/<repo>/issues/<n>/comments --paginate
```

"Mergeable" and "no failing checks" don't mean approved. There may be no checks at all.

## 2. Look at two differences

```bash
git diff <reviewed-head>..<new-head>
git diff <base>...<new-head>
```

The first shows what was changed because of the review. The second shows whether the whole change still does what was agreed. If the branch was rebased, the first one is misleading; use `git range-diff`.

## 3. Go through the findings one by one

| Finding | Claimed fix | Reproduced before? | Now | Result |
|---|---|---|---|---|
| H1 webhook limited at 100 | separate groups | yes, blocked at 101 | blocked at 201 | Fixed |

- Repeat the exact steps that showed the problem. The same steps have to pass now.
- Fixed **here**, or everywhere the same mistake was made?
- Is there a test that would catch it coming back? Undo the fix in a scratch copy, and that test should fail.
- Did the fix break something next to it?

"Won't fix" is a valid answer if the reason is written down and the person who owns the requirement agrees.

## 4. Check the gates themselves

Fixes often add a test that never runs. Four quick checks are in `references/test-gates-and-isolation.md`: does it fail without a database, does CI call it, does it survive parallel runs, and does it check the whole answer?

Different rate limits on nested paths have their own trap: `references/fiber-rate-limit-tiers.md`.

## 5. Give one verdict

| Verdict | When |
|---|---|
| **Approve** | Nothing blocking is left, and the evidence is from this commit |
| **Changes needed** | Contract, security, data or a required gate is still wrong |
| **Comment** | Only small things are left |

```markdown
## Follow-up review
**Commit:** <sha>  **Verdict:** approve / changes needed / comment
**Fixed and checked:** …
**Still open:** path:line, evidence, requirement, what is needed
**New:** …
**Ran:** `command`, result
**Not checked:** …
```

This replaces the earlier verdict, and says so. How to post it, and why an approval may not be possible on Panomete's own PRs: `spec-driven-code-review` → `publishing-on-github`.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Reading only the fix commit | Also the whole change |
| Ticking off "done" because the author says so | Repeat the steps |
| Raising new small remarks every round | Blockers only, after the first round |
| Merging because it's green now | Merging is Panomete's |

## Finished When

- [ ] Every earlier finding says fixed, open, or agreed not to fix
- [ ] Each "fixed" was seen on the current commit
- [ ] There is exactly one verdict standing
