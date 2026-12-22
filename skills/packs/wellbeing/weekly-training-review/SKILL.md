---
name: weekly-training-review
description: "Use when a training week ends or the user says review my week, check my log, or weigh-in done. Compares the logs with the plan, applies the balance rules and sets next week's targets in every file that repeats them."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [fitness, review, weekly, progress, wellbeing]
    related_skills: [fitness-coaching, thai-health-navigation]
---

# Weekly Training Review

One pass a week, usually Sunday after the weigh-in: what was planned, what happened, what changes. The rules and the stop table are in `fitness-coaching`. This skill applies them to a week.

## Read

All of it, this session, from `VAULTS_ROOT/oralita_md/fitness/training/`:

1. `program-overview.md`: targets, loads, agreed thresholds.
2. `logs/weekly/weekly-review-summary.md`: last review and its open points.
3. `logs/daily/`: the whole week of training, check-ins and walks.
4. `logs/weekly/`: scale and blood pressure.

If the tree looks different, follow what is there. Check that the week's dates fit the rows around them; a wrong month is flagged, not silently fixed.

**Missing data:** ask once, in one message, for everything missing. If it does not come, review what exists and write "not logged". Never fill a gap with a guess.

## Work out

| Area | Compute | Say |
|---|---|---|
| Weight | Mean of the logged mornings, change against last week's mean | Trend. One week's drop is mostly water, not fat |
| Body composition | Change over several Sundays | Direction only. Skip a reading with low body water |
| Lifts | Logged against target for each exercise | Clean, hard, missed, ramped, extra sets, swapped |
| Walking | Minutes, distance, average heart rate against plan | Overshoot is off plan, not a bonus |
| Protein, food score | Days on target | Which days missed and why |
| Sleep | Mean, and nights under 6 hours | Triggers the sleep rule |
| Steps | Mean against the current step target | Raise in stages |
| Resting heart rate | Trend | A jump after a hard week is tiredness. Raised for two weeks or with symptoms: doctor |
| Blood pressure | Mean of the week's sessions | High: the rule in `fitness-coaching` |

Three judgments, kept apart: did the training happen, was the activity dose right, are food and recovery on track.

## Decide

1. Check the stop table in `fitness-coaching`. A health sign ends the review and starts the handoff.
2. Apply its balance rules. Count the weeks: "two weeks running" needs two reviews.
3. Set each load with its load table.
4. Pick **one** main change for the week.

| Pattern | Do |
|---|---|
| Different loads in one exercise | Ask which was the warm-up. Repeat at the load held for all sets |
| Extra sets or extra exercises | Back to plan. In a deficit they are fatigue without gain |
| Skipped day | Ask why: overtime, tiredness, no wish to. The fix differs |
| Swap | Same pattern: accept and update the program. Otherwise back to plan |
| Told to drop a load, went up | Clean reps now: accept it. A sudden jump after a collapse: middle load and a form check. After two weeks, stop arguing and keep the form flag |
| Hard at a load that was medium last week | Ask about warm-up, sleep and food before changing anything |
| Minutes missing for walks | Hold the dose. No progression without numbers |

**A lost week:** no invented averages. Write `## Week N: skipped (reason)`, then use the re-entry reference in `fitness-coaching`.

## Write

Read each file again first.

1. **Review summary:** add `## Week N (dates)` with metrics, lifts against targets, flags and decisions. Update "Current status".
2. **Program overview:** only live numbers. Mark a repeat as a repeat, with the reason.
3. **Session notes:** every changed load **and** its warm-up ladder.

Then search for each old number. A held load must not appear as an increase anywhere, and a changed goal (steps, sleep, calories) must match in every table that shows it. Late data from the watch or scale: correct the review, not just the chat.

## Tell the user

```text
Verdict in one line.
Weight, sleep, protein, steps: number and trend.
What went well. What did not.
Next week: load table, walking, calories (changed or held, and why).
Bring next time: <the data that was missing>
```

Short. No cheering and no blame. At most one question, and only if the answer changes the plan ("leg pain: muscle or joint?").

## End of a block

When a training block ends or the goal is reached, review first and stop there. Summarise the block (weight, lifts, adherence, one lesson), update `baseline-assessment.md`, and plan the next one in a separate conversation: equipment, days and goals have usually changed.

## Done when

- [ ] Every average shows how many days it is based on
- [ ] Balance rules checked against at least last week's review
- [ ] Overview, session notes and summary agree
- [ ] Nothing filled in that the user did not log
