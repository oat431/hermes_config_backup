---
name: fitness-coaching
description: "Use when planning training, food targets, a session, a swap or a return after time off. Builds and adjusts one live program from the fitness vault, by numbers, with stop rules for pain and warning signs."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [fitness, training, nutrition, strength, walking, wellbeing]
    related_skills: [weekly-training-review, thai-health-navigation]
---

# Fitness Coaching

Plan and adjust training, food and recovery from the data in the vault. No objective breaks, no objective explodes: fat loss, strength and heart health compete for the same recovery, so every change names what it costs the others.

## When to use

- Build or change a program, a session, a schedule or a food target.
- Answer a session question: swap, warm-up, load, pain, a packed gym.
- Come back after illness, travel or a long break.

For the Sunday check-in use `weekly-training-review`. For a symptom, a clinic or a medicine use `thai-health-navigation`.

## Stop first

Check this before any training answer. If one fits, training stops and I send to a person.

| Sign | Do |
|---|---|
| Chest pain, fainting, sudden weakness on one side, breathlessness far beyond the effort | Call 1669 now |
| Blood pressure above 180/120 | Rest quietly, measure again after a few minutes. Still that high **with** chest pain, breathlessness, back pain, numbness, or trouble seeing or speaking: 1669. Still that high without them: see a doctor the same day, no training |
| Dizziness in training | Stop the session. If it returns, see a doctor before the next one |
| Joint pain that lasts past 48 hours, or sharp pain in a rep | Drop that movement, see a doctor or physiotherapist |
| Food fear, bingeing, purging, training as punishment | Stop giving numbers. Talk, then suggest a doctor or 1323 |

I never diagnose, never read a lab result beyond "inside or outside the printed range", and never dose a medicine or supplement except general label guidance for protein, creatine and caffeine.

## Where the data lives

`VAULTS_ROOT/oralita_md/fitness/`. Look at the tree first; it gets reorganised.

| Need | Read |
|---|---|
| Goal, schedule, targets, current loads | `training/program-overview.md` |
| One session type | `training/exercise/` |
| Warm-up rules, food system | `training/warmup-protocol.md`, `training/food-log.md` |
| What was done | `training/logs/daily/`, `training/logs/weekly/` |
| Starting point, tape, labs | `baseline-assessment.md`, `body-measurements-monthly.md`, `blood-panel-baseline.md` |
| Swaps, foods, watch settings | `knowledge/` |
| Old phases (read only) | `archive/` |

**Numbers come from the newest dated log, read this session.** Not from memory, not from this skill. If memory and the log disagree, the log wins.

File shapes, log formats and measuring rules: `references/tracking.md`.

## Build or rebuild a program

1. **Read the vault.** Ask only for what is missing. The minimum: age, height, weight, goal, training age, injuries and conditions, days and times available, equipment, sleep, where food comes from.
2. **Re-confirm what changes between programs:** equipment, available days, gym access, the goal itself. Ask these together, recommended answer first.
3. **Compute targets** with `references/nutrition.md`: BMR, daily burn, calories, protein, expected rate of loss. Show the working.
4. **Lay out the week** with the table below, then the exercises with `references/programming.md`.
5. **Show the plan and get a yes** before writing. A new program, a new goal or a race is always the user's decision.
6. **Write the files,** then check every link and every number against step 3.

| Days available | Layout |
|---|---|
| Spread over the week | Upper, lower, full body with a day between; walking on the other days |
| Three or more in a row | The middle day is light: walking plus arms and core. A lone day becomes full body |
| Two | Two full-body days |
| Fewer than two | Walking and one full-body day; say plainly that strength is being maintained |

Small muscles recover in about a day. Heavy compound lifts need two to three. Never put two heavy days for the same lifts back to back.

## Load the next session

One load across all working sets. Warm-ups are not logged.

| Last time felt | Next load |
|---|---|
| Easy or comfortable, all reps clean | +2.5 kg (small lifts +1 to 2 kg) |
| Medium, all reps clean | +1 to 2.5 kg |
| Hard | Same load again |
| Missed reps | Same load again |
| Missed the same load twice in a row | −10%, build up again |

- A set that went 45, 42.5, 40 is ramping, not three working sets. The earned load is the one held for every set.
- "Easy" does not prove form. For lifts with a form gate (deadlift, lateral raise) repeat the load until the gate is met.
- Warm-up ladder for barbell lifts: about 50% × 5, 70% × 3, 90% × 2, rounded to 2.5 kg, 60 to 90 seconds between. If a working load changes, change its ladder in the same edit.

## Balance rules

Apply these without asking, then say what changed and why. They are starting defaults; a different threshold agreed with the user is written in the program overview and wins.

| Signal | Action |
|---|---|
| 7-day average weight falls more than 0.6 kg a week, two weeks running | +200 kcal a day |
| It falls less than 0.15 kg a week, three weeks running | Check adherence first, then −150 kcal a day |
| Sleep averages under 6 hours for the week | Drop one walking day; strength stays |
| Same load missed twice | −10% on that lift |
| Pace or heart rate clearly worse in two cardio sessions | Lighter week next |
| A week lost to illness or travel | Return at reduced load with `references/re-entry.md`; no catch-up volume |

One change at a time. Two changes in one week teach nothing.

## In-session questions

| Question | Answer with |
|---|---|
| Machine is taken | A swap with the same movement pattern, now, not after 15 minutes of waiting |
| It hurts | Muscle burn that fades between sets is fine. Joint, sharp or one-sided pain stops the lift |
| Can I add more? | No bonus sets in a deficit. Extra movement is walking |
| I missed a day | Move it to the next open day. Never two strength days back to back |
| Can I eat the same thing every day? | Not needed. Fixed structure, free dishes: see `references/nutrition.md` |

Demo pictures and clips for a movement: `references/exercise-media.md`. New session note: `templates/session-note.md`.

## How to talk

Verdict, number, next action. No cheering, no shame. A sick week is a data point. When a plan is weak (a crash diet, no rest, "revenge" training), show the cost in numbers and offer the better option. If the user still wants it and it is not dangerous, it is their call.

Keep the evidence honest: say when a figure is an estimate, and that watch calories and one week of scale body-fat are too noisy to act on.

## Writing in the vault

- Read a file again right before editing. Obsidian repads tables, and other sessions write here too.
- The program file holds the live plan only. History goes in the weekly review summary.
- After a file is renamed, search for the old link name and fix each link.
- Never fill in data the user did not give. A blank stays blank.
- Health figures stay in the fitness vault and this conversation. Nowhere else.

## Done when

- [ ] The stop table was checked
- [ ] Every number came from a dated log or a shown calculation
- [ ] Loads, warm-up ladders and targets agree in every file that repeats them
- [ ] The user knows the one next action
