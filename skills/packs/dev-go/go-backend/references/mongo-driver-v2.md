# MongoDB driver v2

Compiled with `go.mongodb.org/mongo-driver/v2` 2.8.

## What changed from v1

| v1 | v2 |
|---|---|
| `mongo.Connect(ctx, opts)` | `mongo.Connect(opts)`, without a context. It connects later, so call `Ping` to know |
| `bson/primitive` | Gone. `bson.ObjectID`, `bson.ObjectIDFromHex`, `bson.NilObjectID` |
| `mongo.IsDuplicateKeyError`, `client.Disconnect(ctx)` | The same |

Many "missing go.sum entry" errors after `go get`? Run `go mod tidy` once instead of following each hint.

## Connect

```go
func Connect(ctx context.Context, uri string) (*mongo.Client, error) {
	client, err := mongo.Connect(options.Client().ApplyURI(uri).
		SetMaxPoolSize(50).SetMinPoolSize(5).
		SetServerSelectionTimeout(5 * time.Second))
	if err != nil {
		return nil, fmt.Errorf("configure mongo: %w", err)
	}
	if err := client.Ping(ctx, readpref.Primary()); err != nil {
		return nil, fmt.Errorf("reach mongo: %w", err)
	}
	return client, nil
}
```

The default server selection timeout is 30 seconds: a wrong address looks like a hanging start.

## Unique index at start

```go
_, err := users.Indexes().CreateOne(ctx, mongo.IndexModel{
	Keys:    bson.D{{Key: "email", Value: 1}},
	Options: options.Index().SetUnique(true).SetName("ux_users_email"),
})
```

Running it again with the same name and definition does nothing. A changed definition under the same name is an error.

## The adapter

- `mongo.ErrNoDocuments` becomes the domain's "not found", and `mongo.IsDuplicateKeyError(err)` its "already exists".
- `bson` tags belong to a document struct inside the adapter. The domain entity doesn't know them.
- The domain id is the hex string. **Its format is checked in the domain** with `^[0-9a-fA-F]{24}$`; the adapter's own check is only a safety net.
- Reading back after an update and finding by id share one helper.
- An empty result: start with `make([]T, 0)`, or the API returns `null`.
