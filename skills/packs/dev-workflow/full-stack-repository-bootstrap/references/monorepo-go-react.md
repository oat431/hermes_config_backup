# Monorepo: Go API, React app, browser tests

```text
<project>/
├── api/            Go. Own go.mod, Makefile, Dockerfile, .env.example
│   ├── cmd/server/
│   ├── internal/
│   └── migrations/      easy to find, not buried in internal/
├── web/            React with Vite. Own package.json, Dockerfile, .env.example
├── e2e/            Playwright. Own package.json, .env.example
├── docker-compose.yml
├── AGENTS.md
└── README.md       what it is, and how to start all of it
```

Each part has its own dependencies and test command. A `package.json` at the top isn't needed.

## Names

- Go module: `github.com/<owner>/<repo>/api`, the place where it really is.
- For a company task a name in the company's style can look better: `blog.example.com/api`, `@example/blog-web`, image `example/blog-api`. Ask, and then use it everywhere.
- Never the name of the exercise (`question-009`).

Renaming a module: `go.mod`, all imports (`grep -rl "<old>" --include="*.go" .`), proto files, `package.json`, image names, README, then `go mod tidy` and a build.

## Compose

```yaml
services:
  postgres:
    image: postgres:18-alpine
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?set it in .env}
      POSTGRES_DB: app
    ports: ["127.0.0.1:${POSTGRES_PORT:-5432}:5432"]
    volumes: [pgdata:/var/lib/postgresql]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app"]
      interval: 5s
      timeout: 5s
      retries: 5

  api:
    build: ./api
    environment:
      DATABASE_URL: postgres://app:${POSTGRES_PASSWORD}@postgres:5432/app?sslmode=disable
    ports: ["8080:8080"]
    depends_on:
      postgres: { condition: service_healthy }

  web:
    build: ./web
    ports: ["5173:80"]
    depends_on: [api]

volumes:
  pgdata:
```

- From version 18 the Postgres image keeps its data under `/var/lib/postgresql`. For 17 and older, mount `/var/lib/postgresql/data`.
- For daily work start only the database here (`docker compose up -d postgres`), and run API and app directly.
- **Is the port taken?** `docker ps --format '{{.Names}}\t{{.Ports}}'` first. Then use another port, or a new database in the running server. A bind error is a bad first impression for a reviewer.

## Development wiring

- Vite passes `/api` to the API (`react-vite-spa`), so CORS isn't needed. If the app calls the API directly, allow exactly `http://localhost:5173`.
- Each part reads its own `.env`. In Go, `godotenv` doesn't replace variables that are set, so the test runner can give the API another port.
- Start order: database, API, app.

## Browser tests

```ts
// e2e/playwright.config.ts
import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./tests",
  use: { baseURL: process.env.WEB_URL ?? "http://localhost:5173" },
  webServer: [
    {
      command: "go run ./cmd/server",
      cwd: "../api",
      url: "http://localhost:8080/healthz",
      reuseExistingServer: !process.env.CI,
      env: { PORT: "8080", DATABASE_URL: process.env.TEST_DATABASE_URL ?? "" },
    },
    { command: "npm run dev", cwd: "../web", url: "http://localhost:5173", reuseExistingServer: !process.env.CI },
  ],
});
```

- Playwright doesn't read `.env` by itself; add `dotenv` if it is needed.
- **Every test starts from known data.** Use its own unique values, or clear through the API before it. With a server that was already running, make sure it uses the test database before clearing anything.
- An empty list has to be `[]`. A `null` breaks the cleaning loop with "not iterable".
- `getByRole("button", { name: "Send" })`, not `getByText("Send")`: a comment with the word "send" matches too. The same goes for a heading whose word appears in the empty text.
- Dates in Thai show the Buddhist year (2026 is 2569).
- Worth covering first: page opens, create by Enter, create by click, newest first, delete.

A suite that has grown and is in trouble goes to the auditor's `playwright-suite-health-review`.

## A take-home task

- Look at every picture in the task. In a `.docx` they are in `word/media/` of the zip. They often show what will be judged.
- **Keep:** error handling, validation, health check, a clear structure, a README that works on the first try, tests in each part.
- **Leave out, and say so:** tracing, metrics, a rate limiter, sign-in nobody asked for, pagination of a short list.
- One table is fine when there is one thing to store. Without rules, the handler may call the repository directly.
