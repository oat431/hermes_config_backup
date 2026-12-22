# Tests against a real database

## Rules

- Behind a build tag (`//go:build integration`) or a `t.Skip` when the address is missing. The **make target and CI fail** when it is missing, so a green run can't mean "skipped".
- **Never two packages truncating the same table.** `go test` runs packages at the same time. One empties the table while the other counts, and you get a 200 where a 201 was expected. Give every test its own unique values and don't truncate:

```go
func uniqueHandle(t *testing.T) string {
	t.Helper()
	return "repo_" + uuid.NewString()[:8]
}
```

- Or a throwaway database for each test, which suits MongoDB.
- `-p=1` runs packages one after another. It is a second safety, not the fix.
- To find this kind of flake: `go test -p=2 -count=100` on the two packages.

```makefile
test-integration:
	@test -n "$(TEST_DATABASE_URL)" || (echo "TEST_DATABASE_URL is required" >&2; exit 1)
	go test -tags integration -p=1 -count=1 ./internal/repository ./internal/app
```

Make passes the variable on when it is exported in the shell or in the Makefile (`export TEST_DATABASE_URL`). Don't echo it; it has a password in it.

## In CI

```yaml
services:
  postgres:
    image: postgres:18
    env:
      POSTGRES_DB: app_test
      POSTGRES_PASSWORD: test
    ports: ["5432:5432"]
    options: >-
      --health-cmd pg_isready
      --health-interval 10s
      --health-timeout 5s
      --health-retries 5
```

Then: format check, vet, migrations (`psql … -v ON_ERROR_STOP=1`), `go test -race`, `make test-integration`, build.

## From Windows into a database container

When Go runs on Windows and the database only in Docker, the password would have to be typed on the host. Running the test binary **inside** the container avoids it, if the image trusts its own local socket, as the official one does by default:

```bash
GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go test -tags integration -c -o bin/repo.test ./internal/repository
docker cp bin/repo.test <postgres-container>:/tmp/repo.test
docker exec <postgres-container> chmod +x /tmp/repo.test
docker exec -e TEST_DATABASE_URL='postgres:///app_test?host=/var/run/postgresql&user=postgres&sslmode=disable' \
  <postgres-container> /tmp/repo.test -test.v
docker exec <postgres-container> rm -f /tmp/repo.test && rm -f bin/repo.test
```

In Git Bash, put `MSYS_NO_PATHCONV=1` before `docker cp` and `docker exec`, or `/tmp/…` is rewritten to a Windows path. Always a separate test database, never the real one.

## Noise on Windows

- **Many files "changed" after `gofmt`, but `git diff` is empty.** Only line endings. Set `* text=auto eol=lf` in `.gitattributes` once. `git restore` throws away **all** uncommitted work in those files, so check `git diff --numstat` first and name the files.
- **`go mod tidy -diff` shows every line of `go.sum`.** The same cause.
- **Python in Git Bash can't verify certificates.** Use `curl`.
