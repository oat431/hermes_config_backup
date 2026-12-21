# Fiber: different rate limits on nested paths

Written for Fiber v3. Check the current documentation for names before copying.

## The trap

```go
standard := app.Group("/api/v1", rateLimit(100))
webhooks := app.Group("/api/v1/webhooks", rateLimit(200))
```

Group middleware works on the path prefix. `/api/v1/webhooks/…` also starts with `/api/v1`, so both limiters run and the lower one wins: webhooks stop at request 101. It looks correct in the code, and only a test at the edge shows it.

## Two ways out

**Paths that don't overlap.** Easiest to understand:

```go
members := app.Group("/api/v1/members", rateLimit(100))
webhooks := app.Group("/api/v1/webhooks", rateLimit(200))
```

**Tell the general limiter what to skip.** Better when there are many normal routes:

```go
func isWebhook(c fiber.Ctx) bool {
	return strings.HasPrefix(c.Path(), "/api/v1/webhooks/")
}

func rateLimit(max int, skip func(fiber.Ctx) bool) fiber.Handler {
	return limiter.New(limiter.Config{
		Max:        max,
		Expiration: time.Minute,
		Next:       skip, // true means: don't limit this one
		LimitReached: func(c fiber.Ctx) error {
			return c.Status(fiber.StatusTooManyRequests).JSON(fiber.Map{
				"error": fiber.Map{"code": "RATE_LIMITED", "message": "Too many requests"},
			})
		},
	})
}
```

## The test that catches it

Through the real app, with a fresh one for each tier, because the counter lives in memory:

```go
func TestWebhookLimit(t *testing.T) {
	app := server.New(config.Config{})
	for i := 1; i <= 201; i++ {
		req := httptest.NewRequest("POST", "/api/v1/webhooks/payments", strings.NewReader(`{}`))
		resp, err := app.Test(req)
		if err != nil {
			t.Fatal(err)
		}
		resp.Body.Close()
		limited := resp.StatusCode == fiber.StatusTooManyRequests
		if limited != (i > 200) {
			t.Fatalf("request %d: got %d", i, resp.StatusCode)
		}
	}
}
```

## Health checks

`/healthz` without a limit is a normal choice, because the platform calls it all the time. If the security rules say "all endpoints", write the exception down there. Otherwise it's a finding.
