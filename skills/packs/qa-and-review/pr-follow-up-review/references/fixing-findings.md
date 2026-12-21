# Working through review findings

For whoever fixes. The goal is that the reviewer can check each point in minutes.

1. **Read everything first.** Reviews, line remarks and comments are three separate lists (commands on the main page), plus the spec sections they mention.
2. **Sort:** blocking (contract, security, data, test gate) and the rest. Disagree with one? Answer with a reason before changing anything.
3. **Reproduce it with a test that fails,** at the place where the problem appears: through the real route, not the helper function.
4. **Fix the cause, and only that.** Keep the PR's scope. A finding outside it becomes an issue.
5. **Look for siblings** of the same mistake.
6. **Run everything:** format, tests without cache, race detector, build, dependency check, and the database tests against a disposable database. A red run gets reported, not described as passed.
7. **Commit and push**, with Panomete's yes for the push: `fix(members): address review findings`.
8. **Check that it arrived:** `git ls-remote --heads origin <branch>` shows the new commit. Update the linked issue too.
9. **Answer each finding** with the commit and how it was checked. Use `--body-file`, or line breaks get lost.
10. **Stop.** Ask for a fresh review of the new head commit. Don't approve or merge your own fix.

## Test patterns that settle an argument

| Finding | The test that proves it |
|---|---|
| Rate limit | N requests succeed; N+1 gives 429, the promised body, and `Retry-After` if promised |
| Validation message | Each field left out alone; the whole body compared |
| Error not logged | Make the repository fail, catch the log: general answer outside, cause inside, no secrets |
| Race | Start many at once, count results and rows |

## Database tests on Windows with PostgreSQL in Docker

A socket path from inside the container doesn't work from Windows. Use a normal network address with the test account, or build the test for Linux and run it inside the container:

```bash
GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go test -c -o bin/repo.test ./internal/repository
docker cp bin/repo.test <container>:/tmp/repo.test
docker exec -e TEST_DATABASE_URL <container> /tmp/repo.test -test.v
```

`-e NAME` without a value passes on the variable from your shell, so the connection string stays out of the command and the history. Delete the copied file afterwards.
