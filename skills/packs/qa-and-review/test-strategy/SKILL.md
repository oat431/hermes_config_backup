---
name: test-strategy
description: "Use when deciding what to test and how deep: test strategy, levels, quality gates, test design, flaky tests, coverage."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [testing, strategy, quality-gates, test-design, auditor]
    related_skills: [spec-driven-qa-authoring, release-verdict, playwright-suite-health-review]
---


# Test Strategy

Testing time is limited, so a strategy is mostly a list of choices: what gets deep testing, what gets light testing, and what gets none, with the reason.

**Core idea:** risk picks the depth, and an agreed expectation decides pass or fail. No expectation, no test: that's a gap in the requirements, and it goes back to `designer`.

## When to Use

- A new project needs `TP-00-Strategy`, or its one-page equivalent
- "What should we test?", "is this enough testing?", "do we need E2E?"
- Tests exist but nobody trusts them: slow, flaky, or green while things break

AI features need a scored set of examples besides normal tests, because the answer changes from run to run (`AI-NN`, with `designer`). Writing the cases for one feature is `spec-driven-qa-authoring`. Judging a finished release is `release-verdict`.

## Come in early

The cheapest defect is the one found in the requirements. Read the criteria and the design **before** the build, and say "this can't be tested" then: no way to replace the clock, no ID to follow in the logs, no test account. `worker` can still build those in.

## 1. Rank the risk

List what the system does, then rate each part. Ten rows is plenty.

| Ask | High when |
|---|---|
| What does a failure cost? | Money, lost data, personal data, a safety effect, no way to undo |
| How likely is it? | New code, many conditions, concurrency, an outside service, a history of defects |
| Would we notice? | It fails silently |

Two or more "high" answers get deep testing. None gets a smoke check, and that is written down as a choice.

## 2. Pick the level

Use the cheapest level that can actually show the failure.

| Level | Good at showing | Can't show |
|---|---|---|
| Unit | Rules, calculations, validation, edge cases | Wiring, real queries, configuration |
| Integration | Real database behaviour, constraints, transactions, message formats | The user's whole path |
| Contract | Two services drifting apart | Either service being right |
| End-to-end | The few journeys the product lives on | Which part broke |
| Manual, exploratory | What nobody thought of | Yesterday's behaviour still working |

- Integration tests use the real engine in a container. An in-memory stand-in has different rules.
- Uniqueness, locking and race conditions need the real database. A fake runs things one at a time, so it can never prove them.
- Mock what you don't own (payment service, clock). Don't mock your own database in an integration test.

## 3. Choose the design technique

| The behaviour depends on | Use |
|---|---|
| A range or a length | Boundaries: just below, at, just above |
| Groups that act the same | One value per group, including the invalid groups |
| Several conditions together | A decision table |
| What happened before | State transitions, including the ones that must be refused |
| A user reaching a goal | The main path, then each way it can go wrong |
| Many options combined | Pairs of options, not every combination |
| Something nobody understands yet | An exploratory session with a charter |

How to apply each, with examples: `references/test-design.md`.

## 4. Set the gates

| Gate | Blocks | Usual rule |
|---|---|---|
| Pull request | Merge | Lint, unit and integration green; coverage of changed lines not falling |
| Release | Deploy | Critical journeys and regression green; no open critical or high defect |

- Quick checks on every change, slow ones later (nightly, before a release). Keep the trace, log or screenshot of a failure.
- A gate needs a rule someone can check without an opinion.
- Tests that skip themselves when a setting is missing don't count. The gate must **fail** when its database isn't there.
- Auditor decides what a gate checks. `operator` builds it into the pipeline.
- The same goes for scans. Record tool, moment and failing threshold in `TR-00` §3.

## 5. Settle the standing rules

- **Entry and exit:** what must be true before testing starts, and what "finished" means. For a formal plan, also when testing stops and what restarts it.
- **Regression:** every fixed defect leaves a test behind. Remove tests for behaviour that no longer exists.
- **Test data:** made by factories, unique per test, never real personal data. Test accounts live in the seed files or a secret store, not in documents.
- **Environments:** list the differences from production. Each one is something the tests can't promise.
- **Failing tests:** report them with the output. Panomete debugs his own test failures unless he asks for a fix.

## Flaky tests

A test that passes and fails on the same code is a defect, in the test or in the product. Until proven otherwise, it might be the product.

1. Run it many times alone, then with its neighbours. Different results point at shared data or order.
2. Look for the usual causes: fixed waits, shared rows, real clock, real network, order dependence.
3. Can't fix today? Quarantine it with an owner and a date. A quarantine without a date is a deletion nobody admitted to.
4. Worth nothing? Delete it, on purpose.
5. Never fix it with more retries. That hides the rate instead of lowering it.

## Coverage and other numbers

- Coverage shows what was **not** run. It says nothing about what was checked. Use it to find holes, not as a goal.
- Not measured? Write "not measured". Never estimate a percentage.
- Useful numbers: defects that escaped to production, defects that came back, flaky rate, how long feedback takes. Numbers judge the system, never a person.

## Size it to the tier

| Tier | Strategy |
|---|---|
| T1–T2 | Two sentences and a smoke test |
| T3 | `TP-00` §2 and §3: levels and gates |
| T4 | Add regression policy, test data rules, one `TP-NN` per feature |
| T5+ | Add verification and validation plan, non-functional results, contract and load tests |

## Common Mistakes

| Mistake | Instead |
|---|---|
| The same depth everywhere | Rank first; say what gets less |
| Every case as an end-to-end test | Push it down to the lowest level that can fail |
| Guessing the expected result from the code | Take it from the acceptance criteria, or raise the gap |
| "We have 90% coverage" as an answer to "is it tested?" | Which risks have a test that would fail? |
| Performance, security and accessibility "later" | A target now, and the release that proves it |

## Finished When

- [ ] The top risks each have a named level and technique
- [ ] What is not tested is written down, with the reason
- [ ] Every gate has a rule a machine could check
- [ ] Regression, data and environment rules are settled
