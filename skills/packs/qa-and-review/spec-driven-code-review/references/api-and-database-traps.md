# Traps in APIs and databases

Things that look finished in the code and aren't. The examples are Go, Fiber and PostgreSQL; the traps are the same elsewhere.

| Looks fine | Actually | How to check |
|---|---|---|
| The route is registered | The rate limiter isn't attached to it, or `/health` is outside "all endpoints" | Send N and N+1 requests to that route |
| Two tiers of rate limit | The middleware on the shorter path also runs on the longer one, so the lower limit wins | Test the higher tier alone, on a fresh process. Fix: `pr-follow-up-review` → `fiber-rate-limit-tiers` |
| The client gets a clean 500 | The real error is never logged, so nobody can find the cause | Force a database failure. Check the answer has no details and the log does, without secrets |
| Validation returns an error | "Missing" and "too long" share one message, but the contract has two | Leave out each field in turn, then send `{}`. Compare the whole body |
| Success returns 200 | A promised field is missing, or not normalised | Check every field in the contract, including ID and times |
| Handles are normalised | Only tested with a fake. In the database `@Name` and `name` are two rows | Insert variants (case, spaces, `@`) into the real engine |
| Duplicates are handled | Tested one after the other. Two at the same moment both pass the check | Many parallel requests; count the rows. Look for one statement with `ON CONFLICT` |
| The database tests are green | They called `t.Skip` because the connection string wasn't set | Search the output for `SKIP`. Run them with a disposable database |
| Database tests exist | Packages run in parallel and empty each other's tables | `go test -p=2 -count=20` on those packages. One clean run proves little |
| There is a separate integration target | CI never calls it | Read the workflow file and what `make all` runs |
| It compiles | A direct dependency is still marked `// indirect` | `go mod tidy -diff` |

## Probing a running service

Only on a local or disposable copy, with its own database. Never on something others use without a yes.

1. Health answers.
2. A valid request gives the promised status and body.
3. The same request again: same result, no second row.
4. Empty, broken and too long: the promised errors.
5. Limits at N and N+1, body size, CORS, sign-in missing and wrong.

Throw away the bodies during a volume test. Write down the status codes you saw, not the ones you expected. Remove only the rows you made.

## Words for the result

- "Default suite passed" and "database suite passed" are two statements.
- "It races" needs a failure you saw. "It could race" is a Medium, with the reason.
- Missing isn't wrong unless a requirement asks for it. Name the requirement.
