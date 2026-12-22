# Postgres with sqlx and goose

The connection code was compiled with sqlx 1.4 and pgx 5.8. The goose part was checked against the 3.27 source but not run; that version needs Go 1.25.7 or newer.

## Connect

```go
import _ "github.com/jackc/pgx/v5/stdlib" // registers "pgx"

func Open(ctx context.Context, dsn string) (*sqlx.DB, error) {
	db, err := sqlx.ConnectContext(ctx, "pgx", dsn)
	if err != nil {
		return nil, fmt.Errorf("connect to database: %w", err)
	}
	db.SetMaxOpenConns(25)
	db.SetMaxIdleConns(10)
	db.SetConnMaxLifetime(5 * time.Minute)
	return db, nil
}
```

`lib/pq` works the same way under the name `postgres`; follow what the project uses. The pool numbers are a starting point. All services on one shared server together must stay under its `max_connections`.

## Queries

- Always the `…Context` versions, with a deadline.
- Parameters are `$1`, never text joined into the query. A sort column can't be a parameter: choose it from a fixed list.
- `sql.ErrNoRows` becomes the domain's "not found" inside the repository.
- A unique violation is SQLSTATE `23505`. It becomes the "already exists" error.
- Pagination needs an `ORDER BY` that ends in a unique column, or rows repeat and go missing between pages.

## Fields that aren't stored

A status worked out from child rows gets `db:"-"`, and the service fills it. To **filter** on it, let SQL calculate it with `CASE WHEN … END` in a subquery and filter outside. Fetching everything and filtering in Go is fine for a small list only, and breaks pagination.

## Migrations

One numbered file for each change, never edited after it ran somewhere else:

```sql
-- +goose Up
ALTER TABLE items ADD COLUMN note TEXT;

-- +goose Down
ALTER TABLE items DROP COLUMN note;
```

To carry them inside the binary, the embed directive must sit in the same folder or above. It can't reach a parent folder, so put a small Go file next to the SQL:

```go
// Package migrations holds the SQL files, embedded in the binary.
package migrations

import "embed"

//go:embed *.sql
var Files embed.FS
```

```go
func Migrate(ctx context.Context, db *sql.DB) error { // sqlx: pass db.DB
	p, err := goose.NewProvider(goose.DialectPostgres, db, migrations.Files)
	if err != nil {
		return fmt.Errorf("load migrations: %w", err)
	}
	if _, err := p.Up(ctx); err != nil {
		return fmt.Errorf("run migrations: %w", err)
	}
	return nil
}
```

Reading them from disk works too, but then the path depends on where the program is started, and the image must contain the folder.

**Changing a column that is in use** takes two releases: add the new one and write both, then move the readers, then drop the old one.

## Configuration

`os.Getenv` doesn't read `.env`. `godotenv.Load()` does, and it does **not** replace a variable that is already set. That is useful: a test runner or a container can override the file.

Check required variables at start and stop with a clear message that names the variable, never its value.
