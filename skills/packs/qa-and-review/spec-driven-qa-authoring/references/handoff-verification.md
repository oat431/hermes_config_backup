# Checking a developer's handoff

The developer says the feature is finished, tested and documented. The job is to find out which parts of that are true, then close or report the rest.

## Order of work

1. **Read the handoff and the spec.** The criteria are the measure. The API's error table is the contract.
2. **Repeat every claim yourself.** Build, tests, coverage, smoke script, container health. Record a table: claim, how I checked, result.
3. **Try it live before reading much code.** Reproduce the reported defect, then check the response body for each error status in the contract.
4. **Read the code against the spec.** Is each fix the handoff mentions really there?
5. **Close the gaps, riskiest first:**
   - Parts with no coverage, tested against the real engine. Use a throwaway database per test and drop it afterwards.
   - Race conditions at the level where they happen: many requests at once against the real database, then count. Exactly one succeeds, the rest are refused, one row exists.
   - Walk the list of criteria against the names of the actual tests. A "fully covered" project often has one or two that nothing checks.
   - Extend the smoke script; keep the existing numbering.
6. **Report:** verdict, trace table with what is still uncertain, defects with evidence, questions for the requirement's owner, and what the security hat should look at.

Adding a missing test is part of this job if Panomete asked for it. Fixing the product isn't.

## Sorting what turns up

| Find | Treat as |
|---|---|
| Right status, misleading error code | Medium. If the error table is agreed with a client, it needs a decision, not a quiet fix |
| A consistent value the contract doesn't mention | Low, a spec gap. Only a row-by-row walk through the contract finds these |
| A secret could end up in a build layer | Prove it by looking inside that stage, then say exactly how far it got: build cache only, or the shipped image |
| Changing the contract would fix it | A question with options. Never changed on the quiet |

## Handing over to the security hat

- What is already checked, with commands: secrets in Git history, contents of the final image, the user the container runs as, no secrets in logs.
- Findings with file and line, and a sketch of the fix.
- Whether the repository is public. That raises the weight of every secret-related finding.

## Traps

- **Database names have length limits** (63 characters in MongoDB and PostgreSQL). Don't put the full test name in one.
- **Stored times lose precision.** Some databases keep milliseconds. Compare with a tolerance.
- **Test scripts with a password in them can get changed on save** by a tool that hides secrets: `***` appears in the file, and the error looks like a quoting problem. Check what's on disk with `bash -n` and `grep -c '[*][*][*]'` before the third retry. Better: read the value from the environment, so the script never contains it.
