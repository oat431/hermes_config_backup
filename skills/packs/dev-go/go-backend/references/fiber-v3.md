# Fiber v3

Run on Fiber 3.0, 3.1 and 3.4, and compared with the 3.8 source, on 2026-12-22. Look up a name before relying on it: `go doc github.com/gofiber/fiber/v3.Config`.

## What changed from v2

| v2 | v3 |
|---|---|
| `func(c *fiber.Ctx) error` | `func(c fiber.Ctx) error`; it is an interface now |
| `c.BodyParser(&x)` | `c.Bind().Body(&x)`, or `.JSON(&x)` |
| `c.QueryParser`, `c.ParamsParser` | `c.Bind().Query(&x)`, `c.Bind().URI(&x)` |
| `c.ParamsInt("id")` | `fiber.Params[int](c, "id")`. It gives 0 for `abc`, not an error; use `c.Bind().URI(&x)` when that must be a 400 |
| `c.UserContext()` | `c.Context()` |
| `c.Context()` for fasthttp | `c.RequestCtx()` |
| `c.Locals("requestid")` | `requestid.FromContext(c)` |
| `requestid.HeaderXRequestID` | `fiber.HeaderXRequestID` |
| `Config.Prefork`, `Config.DisableStartupMessage`, `Config.Network` | Moved to `fiber.ListenConfig` (`EnablePrefork`, `DisableStartupMessage`, `ListenerNetwork`) |
| CORS `AllowOrigins: "a, b"` | `[]string{"a", "b"}`; the same for methods and headers |

Three claims that go around and are wrong:

- *"Immutable freezes the config."* It makes values read from a request stay valid after the handler returns, at the cost of copying. Without it, copy a string before storing it or handing it to a goroutine.
- *"Fiber has no automatic 405."* It answers 405 with an `Allow` header. **A catch-all `app.Use(notFound)` at the end hides it**, and every wrong method becomes 404. Leave the catch-all out and shape both answers in the error handler.
- *"There is no built-in validation."* There is no validator included, but there is a hook for one: see below.

## The app

```go
// APIError is an error the client may see.
type APIError struct {
	Status  int    `json:"-"`
	Code    string `json:"code"`
	Message string `json:"message"`
	Details any    `json:"details,omitempty"`
}

func (e *APIError) Error() string { return e.Code + ": " + e.Message }

// New builds the app without starting it, so tests can use it too.
func New(log *slog.Logger) *fiber.App {
	app := fiber.New(fiber.Config{
		BodyLimit:    1 << 20,
		ReadTimeout:  10 * time.Second,
		WriteTimeout: 30 * time.Second,
		IdleTimeout:  60 * time.Second,
		JSONDecoder:  strictJSON,
		ErrorHandler: errorHandler(log),
	})
	app.Use(requestid.New(), accessLog(log), recover.New())
	return app
}

func strictJSON(data []byte, out any) error {
	dec := json.NewDecoder(bytes.NewReader(data))
	dec.DisallowUnknownFields()
	return dec.Decode(out)
}
```

`WriteTimeout` includes the handler's own work, so keep it longer than `ReadTimeout` and longer than the slowest normal request.

## One place for errors

Handlers return an error; this decides what the client sees.

```go
func errorHandler(log *slog.Logger) fiber.ErrorHandler {
	return func(c fiber.Ctx, err error) error {
		var api *APIError
		var fe *fiber.Error
		switch {
		case errors.As(err, &api):
		case errors.As(err, &fe):
			api = fromFiber(fe)
		default:
			log.Error("request failed", "error", err, "request_id", requestid.FromContext(c))
			api = &APIError{Status: 500, Code: "INTERNAL_ERROR", Message: "Something went wrong"}
		}
		return c.Status(api.Status).JSON(fiber.Map{"error": api})
	}
}

func fromFiber(fe *fiber.Error) *APIError {
	codes := map[int]string{
		400: "BAD_REQUEST", 404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED", 413: "REQUEST_TOO_LARGE",
	}
	code, ok := codes[fe.Code]
	if !ok {
		code = "REQUEST_FAILED"
	}
	return &APIError{Status: fe.Code, Code: code, Message: fe.Message}
}
```

Add a case for each domain error, for example `errors.Is(err, domain.ErrNotFound)` to 404. `fiber.Error` has only a status and a message, which is why there is a type of our own.

Use `errors.As`, not `err.(*fiber.Error)`: a wrapped error would fall through to 500.

## Logging the right status

The error handler runs **after** the middleware chain. A logger that calls `c.Next()` and then reads the status writes 200 for a request that ended as 400. So it handles the error itself:

```go
func accessLog(log *slog.Logger) fiber.Handler {
	return func(c fiber.Ctx) error {
		start := time.Now()
		if err := c.Next(); err != nil {
			if err := c.App().ErrorHandler(c, err); err != nil {
				return err
			}
		}
		log.Info("request", "method", c.Method(), "path", c.Path(),
			"status", c.Response().StatusCode(),
			"duration_ms", time.Since(start).Milliseconds(),
			"request_id", requestid.FromContext(c))
		return nil
	}
}
```

Order: request id, logger, recover, then security headers, CORS, compression and rate limit as the tier asks. `recover` comes after the logger, so a panic is logged as a 500.

Skip health checks in the log if they drown the rest.

## Reading input

```go
var in CreateItem
if err := c.Bind().JSON(&in); err != nil {
	return badRequest(err)
}
```

`Bind` returns an ordinary error, for broken JSON and for validation alike. Returned as it is, it ends as a 500, so `badRequest` turns it into an `APIError`.

For validation, set `StructValidator` in the config to anything with `Validate(out any) error`. `Bind` then calls it by itself:

```go
type structValidator struct{ v *validator.Validate } // go-playground/validator/v10

func (s structValidator) Validate(out any) error { return s.v.Struct(out) }
```

Map `validator.ValidationErrors` to the field messages from the spec: `required` to one text, `max` to another.

## Deadlines

`c.Context()` is a background context: no deadline, and it isn't cancelled when the client goes away. Give work its own:

```go
ctx, cancel := context.WithTimeout(c.Context(), 5*time.Second)
defer cancel()
item, err := items.Get(ctx, id)
```

## Start and stop

```go
go func() {
	errs <- app.Listen(":"+cfg.Port, fiber.ListenConfig{
		DisableStartupMessage: true,
		ListenerNetwork:       fiber.NetworkTCP, // IPv4 and IPv6
	})
}()

select {
case err := <-errs: // could not start
	return err
case <-ctx.Done(): // from signal.NotifyContext(…, os.Interrupt, syscall.SIGTERM)
}
stop, cancel := context.WithTimeout(context.Background(), 10*time.Second)
defer cancel()
return app.ShutdownWithContext(stop)
```

**The container is "unhealthy" but works from outside.** Fiber listens on IPv4 only by default, and `localhost` inside an Alpine container may resolve to `::1` first. Set `ListenerNetwork` as above, or let the health check call `127.0.0.1`.

## Sign-in and groups

- `users := v1.Group("/users", requireAuth(tokens))`. Middleware on a group also runs for every path below its prefix.
- Write the auth middleware yourself around one verifier when gRPC needs the same check (`auth.md`).

## Tests

```go
resp, err := app.Test(httptest.NewRequest("GET", "/items/1", nil),
	fiber.TestConfig{Timeout: 5 * time.Second})
```

- The default timeout is one second, too short for a test that hashes passwords.
- `httptest.NewRequest`, not `http.NewRequest`: one return value, made for this.
- Set `Content-Type: application/json`.
- A body over the limit makes `app.Test` return an error instead of a response. To see the 413, listen on a local port. A client that is still sending a large body may see a reset connection instead.
- A new app for each test. The rate limiter counts in memory.
