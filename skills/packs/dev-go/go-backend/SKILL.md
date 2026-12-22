---
name: go-backend
description: "Use when building, changing or cleaning up a Go API: Fiber v3, Postgres or MongoDB, JWT, gRPC, tests, Docker."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [go, golang, fiber, postgres, mongodb, jwt, grpc, api, worker]
    related_skills: [go-background-scheduler-api-poller, full-stack-repository-bootstrap, issue-to-pull-request, spec-authoring, spec-driven-design]
---

# Go Backend

One way to build a Go service, from an agreed spec to a running container. Code examples were compiled and run with Fiber 3.4 and Go 1.25 unless a file says otherwise.

## Before the first line

1. **There is a spec.** No spec, or an open question in it? That goes to the designer. Data model, endpoints and error codes come from the spec, not from me. With an existing database, compare its real columns, constraints and indexes with the spec first.
2. **The framework is a decision, not a habit.** Fiber v3 is the default for REST. It is still written down as an ADR with the reason; choosing the standard library quietly was corrected before.
3. **Read the checklist** `VAULTS_ROOT/swe-knowledge/checklist/api-checklist/api.md` for the project's tier. The Fiber one next to it still has some v2 names in it; `references/fiber-v3.md` wins where they differ.
4. **Check the machine:** `go version`, `docker info`, and whether the ports are free. Fiber 3.0 to 3.5 needs Go 1.25; 3.8 needs Go 1.26.
5. **The module path is the repository name:** `github.com/<owner>/<repo>`. A rename touches `go.mod`, every import, the proto `go_package` and the Makefile's `module=`, then the generated code.

## Which layout

| | Layered | Hexagonal |
|---|---|---|
| Choose when | CRUD on one database, one way in | Real domain rules, two ways in (REST and gRPC), or a database that may change |
| Shape | handler → service → repository | domain ← application ← infrastructure |
| Usual store | Postgres with sqlx | Any, behind a port |

Tiny projects may leave the service layer out until there is a rule to put in it.

If the ADR chooses the standard library: `mux.HandleFunc("GET /items/{id}", …)` with `r.PathValue("id")` works since Go 1.22, and it answers 405 by itself.

**Layered**

```text
cmd/server/main.go        load config, app.New, listen, shut down. About 30 lines
internal/
  config/                 environment variables, checked at start
  database/               connect and migrate
  model/                  structs and error types
  repository/             SQL only
  service/                rules, ownership checks, the interfaces it needs
  handler/                HTTP in and out
  middleware/
  app/                    wires it all together; tests call it too
migrations/
```

**Hexagonal**

```text
cmd/api/main.go           wiring and shutdown only
internal/
  domain/                 entities, rules, sentinel errors. Standard library only
  application/            use cases, and the ports they need
  infrastructure/
    mongodb/ auth/ httpapi/ grpcapi/ config/ logger/
  worker/                 background jobs, interval injectable
testutil/                 hand-written fakes
proto/ gen/               definitions, and generated code (committed)
```

Dependencies point inward. If `domain` imports a driver, a framework or `bson`, something is in the wrong place.

## Order of work

1. Domain or model, with its rules and tests.
2. Use cases and the interfaces they need. **The consumer defines the interface.**
3. Adapters: database, auth, HTTP. Look up the real signature with `go doc` before using a library.
4. Wiring and `main`.
5. Tests alongside each step, not at the end.
6. Container, smoke script, README.
7. gRPC or other extras last.

Each step compiles before the next begins.

## Rules that prevent most defects

**Input**
- Format rules live in the domain, not in the database adapter. Otherwise a fake repository skips them, and a bad id becomes a 404 in tests and a 400 in production.
- Create and update use the same validation functions. Normalise an email in one function, called on create **and** login.
- Reject unknown JSON fields. It stops `password` or `role` slipping in through an update.
- "Required" and "too long" are separate messages, worded as the spec says. Tests compare the whole error body, not a part of the text.

**Output**
- One envelope for data and one for errors: `{"error":{"code","message","details"}}`. The spec decides the shape.
- An empty list is `[]`. Start with `make([]T, 0)`; a nil slice becomes `null`.
- An unknown error is logged in full and answered as a plain `INTERNAL_ERROR`. Never send `err.Error()` to a client: it can hold a query or a connection string.
- The password hash never leaves the service. Tag it `json:"-"` or use a separate response type.

**Data**
- Uniqueness needs two things: a check first for a friendly 409, and a unique index for the race.
- A child belongs to a parent, so the service loads the parent and checks the owner before touching the child.
- Every call that leaves the process has a deadline. Fiber's `c.Context()` has none.

**Limits**
- Set body limit, timeouts and pool sizes; the defaults are open-ended or generous.
- Two rate limits on nested paths both apply, and the lower one wins. Use paths that don't overlap, or skip with `Next`. Test request N and N+1.
- Health checks are outside the limits. Say so in the spec.

## Where the details are

| Working on | Read |
|---|---|
| App setup, errors, binding, middleware, shutdown | `references/fiber-v3.md` |
| Postgres: pool, queries, migrations | `references/postgres.md` |
| MongoDB driver v2 | `references/mongo-driver-v2.md` |
| Login, tokens, passwords | `references/auth.md` |
| gRPC, on Windows too | `references/grpc.md` |
| Tests against a real database | `references/database-tests.md` |
| "Is the code clean?" | `references/clean-code-audit.md` |
| Makefile to start from | `templates/Makefile` |
| Checking a running stack | `scripts/smoke.sh` |

## Tests

- Standard `testing`, table-driven, with hand-written fakes. No mock library, so a reviewer reads plain Go. In a project that already uses testify, follow the project.
- Test packages are external (`package service_test`). `testutil` imports the package under test, and an internal test would be an import cycle.
- Handler tests go through the real app, `app.Test(httptest.NewRequest(…))`, so routes, middleware and error mapping are covered too.
- Inject the logger, then assert the log line and check that the secret part isn't in the response.
- Aim for 80% in domain, application and HTTP. A database adapter is covered by integration tests; say so instead of mocking the driver to raise a number.

## Comments and commits

- One line on each exported symbol. Beyond that only *why*: security, races, a decision. No `// ---- section ----` markers and no restating the code.
- `feat:`, `fix:`, `refactor:`, `docs:`. A refactor is its own commit, never mixed with a feature.

## Done when

Run these and show the output. Any failure is reported, not quietly fixed.

1. `gofmt -l .` prints nothing; `go vet ./...` and `go build ./...` pass.
2. `go test -race -count=1 ./...` passes. On Windows `-race` needs a C compiler; without one, say it wasn't run and let CI do it.
3. Integration tests ran against a real database. Skipped isn't passed.
4. `docker compose up -d --build`, wait for health, then `scripts/smoke.sh`. Rebuild after every code change, or you test the old image.
5. For gRPC: `grpcurl` lists the services, a call with a token works, one without gives `Unauthenticated`.
6. The log has method, path, **the right status**, duration and request id, and the worker's ticks.
7. `docker stop` ends with a clean shutdown message and exit code 0.
8. `go run golang.org/x/vuln/cmd/govulncheck@latest ./...` finds nothing reachable.
9. README, `.env.example` and spec match what was built.

Shutdown order: signal, stop accepting, drain, stop the worker, close the database, exit 0.

## Traps on Windows

- `make run` has to load `.env` itself, on one line, because each recipe line is a new shell: `set -a && . ./.env && set +a && go run ./cmd/server`.
- Docker Desktop must be running; the client alone only gives a pipe error.
- `/tmp` in Git Bash isn't a path Go understands. Use a folder in the repository or a drive path.
- `docker compose up` without `-d` never returns. Start it detached and poll the health endpoint.
- `.dockerignore` lists `.env`, `.git`, `.agents` and `tools/`. Without it, secrets end up in the build image's layers.
