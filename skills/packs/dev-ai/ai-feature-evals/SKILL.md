---
name: ai-feature-evals
description: "Use when measuring an AI feature or changing its prompt or model: eval set, baseline, judge, gate, guardrails, cost."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [ai, llm, evals, golden-set, llm-as-judge, regression, guardrails, prompt, model-change]
    related_skills: [ai-chatbot-grounded-retrieval, test-strategy, threat-modeling, data-pipelines]
---

# Evals for AI Features

"It looks good" is not a measurement. Before an AI feature ships, and before every change of prompt, model or search, the same cases run and are compared with the last accepted result.

Checklists for the tier: `VAULTS_ROOT/swe-knowledge/checklist/ai-checklist/ai.md` and `ai-evaluation.md`. The kit's document is `AI-NN`.

## 1. First: what does wrong look like?

- **Does this need a model?** If fixed code can do it, use that.
- **What happens when the model is wrong?** Who notices, what does it cost, can it be undone? The answer decides how strict everything below is.
- Write down the ways it can fail, and choose **one measure for each**. A measure without a failure behind it only decorates.
- Set the target **before** the first result, with the manager. Afterwards everything looks good enough.

| Fear | Measure | How |
|---|---|---|
| Invented facts | Share of statements supported by the given facts | Split the answer into statements, check each |
| Wrong price, date, number | Exact match | Code |
| Answers another question | Relevance | Judge |
| Broken structure | Schema valid | Code |
| The right text wasn't found | Recall in the first k results | Code |
| Says something harmful, or leaks | Refusal cases | Code and judge |
| Too slow, too expensive | p95 time, cost for each request | Code |

**Code before judge, judge before people.** Whatever a program can check exactly shouldn't cost a model call.

## 2. The cases

- **Start with 20 to 50 good ones** from real use, without personal data. Grow to a few hundred. Invented cases fill gaps; they don't replace real ones.
- **Groups:** topic, difficulty, language. Thai, English and mixed are separate groups. An average hides a group that broke.
- **Hard ones on purpose:** empty, very long, mixed languages, outside the topic, attempts to change the rules.
- **Golden cases:** a few that may never fail, such as prices, policy and safety.
- Every failure in real use becomes a case in the same week.
- Cases, scoring rules, prompt and code are versioned together, or a score can't be explained later.
- Never use the cases as examples in the prompt or for training.

## 3. When a model is the judge

1. Another model than the one judged, at least as strong, with its version fixed.
2. One question for each criterion, with examples of good and bad. Not "rate from 1 to 10".
3. To choose between two versions: compare pairs, and swap the order. Judges prefer the first, the longer, and their own family.
4. **Check the judge first:** people score 50 cases with the same rules. Under about 80% agreement, fix the rules, not the scores. Repeat after changing the judge.

## 4. The gate

One line for each case, then:

```bash
python scripts/eval_gate.py baseline.jsonl current.jsonl --max-drop 0.02
```

```json
{"case": "price-01", "group": "thai", "golden": true, "scores": {"facts": 1, "format": 1}}
```

It fails when a golden case fails, when a case wasn't run, or when any measure in any group drops more than allowed.

- **Compare with the last accepted run,** not with a fixed number.
- **Small sets are noisy.** In a group of 10, one case is 10 points. A difference of 2 points with fewer than 200 cases proves nothing; run several times and look at the spread.
- One repeat for a doubtful result, then a person decides. Not "again until it's green".
- Changing a limit or removing a case is reviewed like code, with a reason. Never in the same change that needs it.

| When | What runs |
|---|---|
| Every pull request | Code checks and golden cases: fast and cheap |
| Before merging a change to prompt, model or search | Everything |
| Every week, and when the provider changes a model | Everything, against fresh real cases |

## 5. Changing the prompt or the model

One thing at a time, with the evals before and after.

- Prompt, even only its layout: `references/prompt-restructure-discipline.md`
- Provider or model: `references/llm-provider-migration.md`

Then read twenty answers yourself. A score can stay the same while the tone gets worse.

## 6. Guardrails and failure

`references/guardrails.md` has the checks before and after the model. The rule for all of them: **say honestly that it didn't work.** Lose the source list or the nice wording before losing correctness.

| Failure | Do |
|---|---|
| Provider down or limiting | Wait and retry once, second provider if `B4` allows it, then a fixed answer |
| Nothing found | Say so, and offer a person |
| Structure broken | One retry with the error message, then the path without the model |
| Loop or budget used up | Stop, give the partial result, and say it is partial |
| Not sure, or not safe | Decline politely |

Every fallback counts itself, so that a rising number is seen. Try them all on purpose before release.

## 7. Cost and time

A budget for each request and each day, in `AI-NN`. Then, in this order: a shorter prompt, a cache for the parts that repeat, a smaller model for easy cases if the evals hold, batch processing when nobody waits. **Look prices and model names up today.** They are never quoted from memory or from a note.

Fine-tuning comes last, after prompt, search and model choice are measured. It needs clean data, its own evals and somebody to repeat it with every new model.

## Done when

- `AI-NN` says what the model does, what happens without it, and where a person decides.
- Evals exist with an accepted baseline, and the results of this release are written down.
- Each guardrail and each fallback was triggered once, on purpose.
- Cost and time were measured, not estimated.
- Provider and data were checked against `B4`.
- Somebody else reviews it. The auditor gives the verdict.
