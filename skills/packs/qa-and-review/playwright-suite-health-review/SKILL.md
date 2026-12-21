---
name: playwright-suite-health-review
description: "Use when taking over or judging a Playwright end-to-end suite: does it run, what does it cover, why are tests skipped, what to fix first."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [playwright, e2e, test-automation, review, auditor]
    related_skills: [test-strategy, spec-driven-qa-authoring]
---


# Playwright Suite Health Review

Find out what an existing suite is worth before anyone improves it. The result is a review with numbers that can be repeated, and a list of questions. No tests get rewritten.

**Core idea:** first see whether a fresh clone can run it at all. Coverage of a suite that nobody can start is zero.

## When to Use

- An inherited suite: "review the whole project first, then improve it"
- Someone wants coverage numbers, blockers or a plan before paying for the work

## 1. Look around

Read `package.json`, `playwright.config.ts`, the `tests/` tree, `docs/`, `.gitignore`, and the last 25 commits. Note every file, workbook and environment variable that the code expects, and whether it exists.

## 2. Try it like a newcomer

Before reading the tests one by one, and without a `.env`:

```bash
pnpm install --frozen-lockfile      # or: npm ci
pnpm exec playwright test --list    # finds tests, runs nothing
```

| Usual blocker | Sign |
|---|---|
| Missing `.env` | Even `--list` fails, because a file throws an error while loading. The check belongs inside the test |
| Missing workbook or fixture | It was ignored by Git, so it exists on one computer |
| Browser | `channel: "chrome"` needs Chrome installed on the system (also look in `%LOCALAPPDATA%\Google\Chrome`). Bundled browsers: compare with `playwright install --dry-run` |
| No instructions | No README, or `.gitignore` hides `*.md` |

Copy the exact error text. To get further, make a `.env` with **placeholder** values. Real ones are filled in by Panomete. Write down every local change you make.

**Listing is safe. Running is not:** a suite may write to a shared test environment. Ask before the first real run, and never point it at production.

## 3. Count, with a command

```bash
pnpm exec playwright test --list --reporter=json > testlist.json
```

Count from `suites[].specs[].tests[]` (suites can be nested; PowerShell may put an invisible BOM in front of the file), with `projectName` and `annotations[].type` (`fixme`, `skip`). Report per project and per file: listed, active, blocked. For example "826 listed, 156 active, 670 fixme".

- Never count by eye. The same case in two projects counts once.
- These are facts about the **code**. They don't say that anything passes.

## 4. Compare with the source of the cases

If the cases live in a workbook or the tracker, match IDs both ways: in code and active, in code but blocked, **not in code at all**, and in code but no longer in the source. The newest cases are usually the missing ones.

Does the suite write results back into the workbook by row number? Check those numbers against the real file. A shifted header silently puts results on the wrong case.

For a workbook, a small script outside the repository with a library such as `exceljs` is enough; `NODE_PATH=<repo>/node_modules` lets it use what's installed.

## 5. Ask why tests are blocked

Sort by the text of the `fixme`, most specific reason first, because one title can match several:

known defect → page doesn't exist → open question → needs several users → needs hardware → depends on time → missing data → selector never confirmed → changes data and can't clean up → other

Call the numbers approximate. They come from titles.

## 6. Judge the code

| Healthy | Weak |
|---|---|
| Finds elements by role, label or test ID | Long CSS paths, position in a list |
| Waits for something visible | Fixed waits |
| Makes its own data and cleans it up | Depends on another test or on yesterday's data |
| Signs in once and reuses the state | Signs in through the screen every time |
| One retry in CI, trace kept on failure | Many retries hiding an unstable test |

The vault's Playwright checklist goes further (the auditor's map has the path).

## 7. Write it up

1. **Review:** what works (say it), what was checked with exact results, findings F-01… with severity, file and line, effect and advice, then a plan
2. **Coverage and traces:** the tables, and the commands to repeat them
3. **Questions for the team:** numbered, each with why it matters and an **Answer:** line. Mark those that block

**Order of the plan:** make it run → make it stable → fill the gaps → put it in CI → grow. Coverage before stability produces more unstable tests.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Rewriting while reviewing | Findings first, then a decision |
| "156 tests pass" after `--list` | "156 are active", until a run says more |
| Changing `.gitignore` to save the review | Mention that it hides `.md` files, and ask |
| Believing a `***` on screen is in the file | The terminal hides secrets. `grep -c '[*][*][*]' <file>` shows what is on disk |
| `/c/...` paths for Node or Python on Windows | `C:/...`; only Git Bash knows the other form |

## Finished When

- [ ] A newcomer could repeat every number with a command in the report
- [ ] Every finding has a file and a line
- [ ] Every local change is listed or undone
- [ ] The plan starts with whatever stops it from running
