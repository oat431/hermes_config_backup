# Sign-in with JWT and bcrypt

For a service that has its own accounts. If the homelab's Keycloak already does sign-in, use that. Run with golang-jwt 5.3 and `x/crypto`.

```go
var ErrUnauthorized = errors.New("unauthorized")

// Tokens issues and checks access tokens. The lifetime is signing policy, so it lives here.
type Tokens struct {
	secret []byte
	issuer string
	ttl    time.Duration
}

func NewTokens(secret, issuer string, ttl time.Duration) (*Tokens, error) {
	if len(secret) < 32 {
		return nil, errors.New("JWT_SECRET must be at least 32 bytes")
	}
	return &Tokens{secret: []byte(secret), issuer: issuer, ttl: ttl}, nil
}

func (t *Tokens) Issue(userID string) (string, error) {
	now := time.Now()
	return jwt.NewWithClaims(jwt.SigningMethodHS256, jwt.RegisteredClaims{
		Subject:   userID,
		Issuer:    t.issuer,
		IssuedAt:  jwt.NewNumericDate(now),
		ExpiresAt: jwt.NewNumericDate(now.Add(t.ttl)),
	}).SignedString(t.secret)
}

// Verify returns the user id. REST and gRPC both call this one.
func (t *Tokens) Verify(raw string) (string, error) {
	var claims jwt.RegisteredClaims
	_, err := jwt.ParseWithClaims(raw, &claims,
		func(*jwt.Token) (any, error) { return t.secret, nil },
		jwt.WithValidMethods([]string{"HS256"}),
		jwt.WithIssuer(t.issuer),
		jwt.WithExpirationRequired(),
	)
	if err != nil {
		return "", ErrUnauthorized
	}
	return claims.Subject, nil
}
```

```go
// dummyHash is compared when the email is unknown, so both failures take equally long.
var dummyHash, _ = bcrypt.GenerateFromPassword([]byte("no such user"), bcrypt.DefaultCost)

func CheckPassword(hash []byte, password string) error {
	known := len(hash) > 0
	if !known {
		hash = dummyHash
	}
	if err := bcrypt.CompareHashAndPassword(hash, []byte(password)); err != nil || !known {
		return ErrUnauthorized
	}
	return nil
}
```

## Rules

- **Pin the algorithm, the issuer and an expiry.** Without them a token signed in another way, or one that never ends, may be accepted.
- **Unknown email and wrong password look the same:** same status, same body, same time.
- **One verifier.** The HTTP middleware and the gRPC interceptor both call it, so there is one policy to change.
- The service refuses to start with a missing or short secret.
- bcrypt accepts at most 72 bytes and returns an error above that. Limit the password length in the validation, or it becomes a 500.
- Use the same cost for real and dummy hashes; a cheaper one in tests is fine.
- Don't put claims into the request context that nobody reads.

## Tests worth having

Expired token, other issuer, other secret, `alg: none`, missing header, and the same body for both sign-in failures.
