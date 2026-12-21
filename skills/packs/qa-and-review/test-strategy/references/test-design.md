# Test design techniques

Pick the technique that fits the behaviour, then stop when another case would fail for the same reason as one you already have.

## Boundaries and groups

A rule says "display name is 1 to 50 characters". Groups: empty, 1–50, more than 50. Boundaries: 0, 1, 50, 51.

Also try: missing, null, only spaces, Thai and emoji (length in characters or bytes?), leading and trailing spaces.

**Easy to miss:** boundaries in time (midnight, month end, UTC+7 against UTC), in paging (last page, empty page), and in money (rounding).

## Decision tables

For rules with several conditions. One column per combination, then merge the columns where a condition doesn't matter.

| | R1 | R2 | R3 |
|---|---|---|---|
| Signed in | yes | yes | no |
| Owns the item | yes | no | any |
| **Result** | show | 404 | 401 |

Every column is a test. A combination nobody can answer is a requirements gap. The kit keeps the table in `SRS-NN` §3, so test from that one instead of making another.

## State transitions

Draw the states and the allowed moves. Test each allowed move once, then the moves that must be **refused**. Those are the ones that go missing.

Ask of every move: can it happen twice? A total that grows on "approved" doubles if an item can go approved → review → approved.

## User journeys

Main path first. Then, at each step: what if the user goes back, repeats it, waits too long, loses the connection, or has no permission?

## Pairs

Three browsers, four roles and three languages make 36 combinations. Covering every **pair** takes about 12. Use a generator, and add by hand any combination known to be dangerous.

## Exploratory sessions

A charter, not "clicking around":

> Explore **the import screen** with **damaged and huge files** to find **what the user is told when it fails**. 60 minutes.

Write down as you go: what was tried, what looked wrong, what raised a question. Afterwards sort into defects, gaps in the requirements, and cases worth automating.

## Kinds that need their own plan

| Kind | Settle before testing | Typical trap |
|---|---|---|
| Performance | Target and load ("p95 under 300 ms at 50 users") and a realistic amount of data | A fast result on an empty database |
| Security | The threats from `SEC-NN` | Running a scanner and calling it done |
| Reliability | Which dependency gets switched off, and what should happen | Never testing the way back up |
| Accessibility | Keyboard, contrast, screen reader on the main journey | Automatic checks find only part of the problems |
| API | Every status code in the contract, the exact error body, repeat calls | Checking the status and not the body |
| Mobile | Which devices, offline, permissions refused | Only testing on the developer's phone |

**Load tests answer different questions.** Baseline: how fast is it now, alone? Load: does it hold at the expected use? Stress: where does it break, and how? Spike: a sudden crowd. Soak: hours of normal use, to find leaks. Pick the question first.

## Is the test itself any good?

- Break the code on purpose. If the test stays green, it checks nothing. Mutation testing does this automatically.
- One reason to fail per test, and a name that says what broke.
- No test depends on another. Run them in random order to prove it.

Full lessons are in the vault, under Quality and Test Engineering. The auditor's map has the paths.
