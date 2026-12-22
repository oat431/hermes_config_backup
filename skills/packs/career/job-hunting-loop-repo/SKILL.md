---
name: job-hunting-loop-repo
description: "Use when working on or running the job-hunting loop: fetching postings, screening, tailored resumes in targets, the human review list, its schedule, or a failed run."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [job-search, loop, bun, automation, resume]
    related_skills: [career-artifact-prep, career-coaching]
---

# Job Hunting Loop

The repository `job-hunting-loop` (its place is in the fact card `career-vault`) is a scheduled program that fetches postings, sorts out duplicates, screens them, tailors the resume from fixed facts, checks it for honesty, builds the PDF and **stops in front of a human**.

**Read `AGENTS.md` in the repository first.** It holds the architecture and the red lines and is right where this page differs.

## Three uses

| The user wants | Do |
|---|---|
| To see what it found | Read `loop/state/last-run.md`, `human-review.md`, then `targets/`. Give a short list: company, role, why it fits, what is open |
| Better hits | Compare rejected and accepted postings with `config.yml` and the positioning text. Propose the change, show which past postings would come out differently |
| A change to the program | A technical task: specification and tests first, usually with the `worker` soul |

## Commands

`bun run gate` (is the profile complete?), `bun run loop` (one full run, costs model calls), `bun run jd <file>` (one posting), `bun run master-pdf`, `bun test` (no network, seconds), `bun run typecheck`, `bun run seed-test` (does the honesty check find a planted lie? needs a key and costs a little).

## Lines not to cross

- **Never applies, writes or uploads.** The user does that.
- `profile/` is only read by the program. Facts are changed in the master profile, by hand.
- `loop/state/` is real data: nothing is deleted. Test entries are named to the user before they are taken out.
- The honesty check is never weakened. If it fails, no PDF is built.
- Personal profile and `.env` stay out of commits.

## When it is silent

No news is normal: it reports only a hit, a question or a failure. Doubtful? Look at the last line of `loop/state/runs.jsonl` and its date. Then: is the scheduler running, does the job find `bun` (Windows: `~/AppData/Roaming/npm/bun.cmd`), is the budget used up? Postings skipped for budget come back in the next run. The schedule itself is a Hermes cron job without a model; changing it needs the user's yes.
