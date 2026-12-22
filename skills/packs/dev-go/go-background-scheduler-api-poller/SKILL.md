---
name: go-background-scheduler-api-poller
description: "Use when a Go service must fetch from an outside API on a timer: poller, sync job, OAuth refresh token, quota."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [go, scheduler, background-job, poller, oauth, quota, external-api]
    related_skills: [go-backend, issue-to-pull-request, web-research]
---

# Go Background Poller

A job inside a Go service that asks an outside API for news every few minutes and stores it. The first one sets the shape; the next ones copy it.

## Before building

- **Try the real API first,** with `curl` and a real token. A spec's example URL can be wrong in the parameter that matters. Mock tests will then agree with the mistake.
- **Is there a webhook?** If the other side can call us, polling may not be needed.
- **Count the quota:** calls per run × runs per day. A list that only returns ids needs a second call for the details.
- **Check what the API leaves out.** Compare its own total with what the list gives. If it exposes only a part, that is a limit of the platform: write it down for `manager` and `designer`, because it changes what the requirement can promise. Don't try to fix it in the client.

## Parts

```text
cmd/server/            starts the poller next to the HTTP server
cmd/oauth-init/        one-time consent, stores the refresh token
internal/<provider>/   API client: token, requests, parsing, error types
internal/scheduler/    timer, and what to do about each kind of error
internal/repository/   token storage
internal/service/      existing rules, shared with the HTTP handlers
```

1. **The poller has no business rules.** It calls the same service method as the HTTP handler. No second validation, no second upsert.
2. **The client knows nothing about the database.** When the API turns out to work differently, only the client changes.
3. **The poller names its own small interfaces.** It doesn't import the repository.
4. **The refresh token lives in the database;** client id and secret come from the environment.

## The poller

Compiled and tested as shown.

```go
var (
	ErrQuota        = errors.New("quota used up")
	ErrUnauthorized = errors.New("access refused")
)

type fetcher interface {
	Fetch(ctx context.Context) ([]Item, error)
}
type registrar interface {
	Register(ctx context.Context, it Item) (created bool, err error)
}

type Poller struct {
	source   fetcher
	items    registrar
	log      *slog.Logger
	interval time.Duration
	pause    time.Duration // after a quota error
	now      func() time.Time
	resumeAt time.Time
}

// Run polls at once, then on every tick, until ctx ends. Runs can't overlap.
func (p *Poller) Run(ctx context.Context) {
	tick := time.NewTicker(p.interval)
	defer tick.Stop()
	for {
		if err := p.PollOnce(ctx); err != nil && ctx.Err() == nil {
			p.log.Error("poll failed", "error", err)
		}
		select {
		case <-ctx.Done():
			return
		case <-tick.C:
		}
	}
}

// PollOnce is one cycle. Tests call this and never wait for a ticker.
func (p *Poller) PollOnce(ctx context.Context) error {
	if p.now().Before(p.resumeAt) {
		p.log.Info("poll skipped", "resume_at", p.resumeAt)
		return nil
	}
	ctx, cancel := context.WithTimeout(ctx, p.interval)
	defer cancel()

	found, err := p.source.Fetch(ctx)
	switch {
	case errors.Is(err, ErrQuota):
		p.resumeAt = p.now().Add(p.pause)
		p.log.Warn("quota used up", "resume_at", p.resumeAt)
		return nil
	case errors.Is(err, ErrUnauthorized):
		p.log.Error("sign-in expired", "action", "run the consent command again")
		return nil
	case err != nil:
		return err
	}

	var created, updated, failed int
	for _, it := range found {
		isNew, err := p.items.Register(ctx, it)
		switch {
		case err != nil:
			failed++
			p.log.Error("item not saved", "id", it.ID, "error", err)
		case isNew:
			created++
		default:
			updated++
		}
	}
	p.log.Info("poll completed", "fetched", len(found), "created", created, "updated", updated, "failed", failed)
	return nil
}
```

- **Errors are named by the client,** wrapped with `%w`, so the poller decides without knowing HTTP. A 403 can mean quota or a missing permission: read the reason in the body before calling it quota.
- **Pause as long as the quota needs.** Skipping one round doesn't help when the quota is per day.
- **One bad item doesn't stop the rest.**
- **More than one copy of the service** means more than one poller. Take a database lock (`pg_try_advisory_lock`) or run the job in one place.

## Settings

- The interval comes from the environment, with a default. A missing or senseless value gives the default, never zero: `NewTicker(0)` panics.
- **No credentials?** Log a warning that names the consent command, and start the HTTP API without the poller.
- The credentials file is in `.gitignore`, and `.env.example` names the variables.

Getting the refresh token, also from an account owner who sits somewhere else: `references/google-oauth-consent.md`.

## Build it in slices

One test, then the code for it, then the next:

1. Client, normal answer, against `httptest.NewServer`. Check the query and the `Authorization` header too. Base URL and token URL are settings of the client, so tests can point them at the stub.
2. Empty answer, and more than one page. Cap the number of pages.
3. Quota and unauthorised.
4. `PollOnce` with stubs: normal, empty, quota then resume, unauthorised, one failing item.
5. Token storage against a real database (`go-backend`, `references/database-tests.md`).

The clock is a field, so a test moves it:

```go
clock = clock.Add(time.Hour)
_ = p.PollOnce(t.Context()) // runs again
```

## Prove it live

Mocks show that the code does what I thought. Only a real run shows that I thought right.

1. Start the service with real settings. The first poll runs at once: `fetched=N created=N updated=0`.
2. Look at the rows: right source, real values.
3. **Restart.** Now `fetched=N created=0 updated=N`, and the row count is the same. That proves "no duplicates" without waiting for the timer.
4. Stop it, and check for a clean exit.

**Check a secret without showing it:** that the row exists, its length, and the status code of a token exchange. Never the value or a part of it. Keep it in a shell variable, and out of the command line where others can read it.

## Known APIs

- YouTube subscribers: `references/youtube-subscriptions-api.md`
