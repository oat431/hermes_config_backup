# Does the test gate really hold?

## Four checks

1. **Without the database setting,** run the normal test command and look for `SKIP`. Green with skips means the database part is unproven.
2. **Without the setting, run the integration command.** It has to **fail**. A skip here is a gate that is always open.
3. **Find who calls it.** Read `.github/workflows/` and what `make all` does. A separate target that nobody calls is documentation.
4. **With a disposable database,** run it, and then in parallel a number of times: `go test -p=2 -count=20 -failfast ./internal/repository ./internal/server`.

A target that fails properly:

```make
test-integration:
	@test -n "$(TEST_DATABASE_URL)" || (echo "TEST_DATABASE_URL is required" >&2; exit 1)
	go test -p=1 -count=1 ./internal/repository ./internal/server
```

(With `export TEST_DATABASE_URL` at the top, so the value never shows in the output.) In CI, a database service container makes every PR run it.

## Tests that get in each other's way

**Signs:** the first insert reports "updated"; a row is missing; a name belongs to another test. It comes and goes.

**Cause:** packages run at the same time, empty the same tables, and use the same fixed names.

**Fix, best first:** a database or schema per package; unique names per test and no `TRUNCATE`; one package at a time with `-p=1`. The last one is a stopgap, and worth keeping as a second guard.

## Does it check the whole answer?

For create and update: ID, every field sent and returned, times, status, new against updated. For errors: top message **and** field messages. For limits: one test per tier, at the edge.

## Line endings

`go mod tidy -diff` on Windows can report nothing but line endings: `spec-driven-code-review` → `windows-go-review`.
