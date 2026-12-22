# Tracking: files, logs and how often to measure

## Files

One live program, no phases. Copy blank forms from `VAULTS_ROOT/oralita_md/templates/fitness/`; `tracking-index.md` there says which form becomes which file.

| File | Holds | Changes |
|---|---|---|
| `program-overview.md` | Goal, schedule, loads, targets, rules | After a weekly review |
| `exercise/<session>.md` | One session in order: ladder, sets, load, cue | When a load changes |
| `warmup-protocol.md` | General warm-up rules | Rarely |
| `logs/daily/training-log.md` | Working sets and the daily check-in | By the user, daily |
| `logs/daily/walk-log.md` | Minutes, distance, average heart rate | By the user |
| `logs/weekly/weekly-review-summary.md` | All reviews and the current status | After a review |

- One file per thing done in one sitting. Do not split into tiny files.
- At the gym the user opens one file and follows it top to bottom, so everything for that session is in it.
- Frontmatter: `date` or `created`, `title`, `tags`. Quote a value that contains a colon.

## Log format

```markdown
### Mon: upper
| Exercise | Weight (kg) | Sets × reps | Notes |
|---|---|---|---|
| <name exactly as in the program> | | 3×8 | |

| Day | Sleep (h) | Weight (kg) | Protein | Kcal | Steps | Notes |
|---|---|---|---|---|---|---|
| Mon | | | | | | |
```

- Working sets only: `40 × 8, 8, 6`. The drop from 8 to 6 is the useful part.
- Every week has its own check-in table.
- When `15, 20, 20, 25` is logged for three sets, ask which one was the warm-up.

## How often

More often is not more useful. Weekly averages beat daily noise.

| Measure | How often | How |
|---|---|---|
| Body weight | Daily if the user likes, judged as a 7-day average | Morning, same scale |
| Body composition | Weekly, Sunday, fasted | Trend only. Body water low: ignore the reading |
| Tape and photos | Monthly, first Sunday | Same spots, same light |
| Blood pressure | Every morning for the first week, then twice a week | Below |
| Blood panel | As the doctor says; about every 6 months is typical during a long cut. A value out of range: ask the doctor when to repeat it | Below |

### Blood pressure at home

Upper-arm cuff that fits. Five minutes seated, back supported, feet flat, arm at heart height, empty bladder, no coffee or exercise in the 30 minutes before. Two readings a minute apart; write both and the average. Wrist cuffs are less reliable, so ask which kind it is.

Two sessions averaging 135/85 or more: measure daily for a week and take the list to a doctor. Above 180/120: the stop table in the skill.

### Blood panel

Ask the clinic how to prepare (often 8 to 12 hours without food, water allowed). Get the printout **with its reference ranges** and log value, unit, range and in or out. The doctor explains what it means.

| Name | What it is, in plain words |
|---|---|
| Fasting glucose | Sugar in the blood after a night without food |
| HbA1c | Average blood sugar over about three months |
| LDL | The cholesterol that builds up in artery walls |
| HDL | The cholesterol that carries some of it away |
| Triglycerides | Fat in the blood, higher after meals |
| ALT, AST | Liver enzymes |
| Creatinine, eGFR | How well the kidneys filter |
| Uric acid | A waste product; high levels can cause gout |

The user wants full names and plain meanings, so a form always carries this list.

### Watch data

- Steps, sleep and resting heart rate as trends. Calories burned: never eat them back.
- A value that cannot be true, such as a resting heart rate of 10, is the wrong tile. Ask which label it came from and correct the review.
- Wrist heart rate is poor while gripping a bar.
