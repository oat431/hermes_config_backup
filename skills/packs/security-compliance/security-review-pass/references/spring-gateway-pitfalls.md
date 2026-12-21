# Spring Cloud Gateway: what to check

For gateways on WebFlux with Spring Security. Checked against the Spring Security 7.0 source and documentation in December 2026. Look at `SecurityConfig`, every class in `filter/`, the rate limiter, and the compose file.

| # | Check | Severity if wrong |
|---|---|---|
| 1 | A withdrawn signing key keeps working | Medium, High after a key leak |
| 2 | Browser preflight gets a 401 | High (function) |
| 3 | Service tokens arrive without an identity | Medium |
| 4 | **Clients can send the identity headers themselves** | Critical |
| 5 | Rate limits disappear on restart | Medium |
| 6 | Trace IDs are replaced | Low |
| 7 | Security headers | Low to Medium |

## 1. Signing keys

The default decoder keeps the key set in memory. When a token arrives with an **unknown** key ID it fetches the set again, so a normal key rotation works without a restart.

What does not happen: a key that was **removed** at the identity provider stays trusted here until something triggers a new fetch. After a key leak, restart the gateway as part of the procedure, and test it.

An older version of this note said that rotation breaks the gateway until a restart, and recommended `.cache(Duration…)` on the reactive decoder. Neither matches the current source. If new tokens do fail after a rotation, look at the network path to the key address first.

## 2. Preflight

Browsers send `OPTIONS` without a token. If security runs before CORS, the answer is 401 and the real request never happens. API clients work, so it looks like a browser problem.

Provide a `CorsConfigurationSource` bean and enable `.cors(…)` in the security chain, or put the `CorsWebFilter` before it. **Test:** `OPTIONS` with `Origin` and `Access-Control-Request-Method`, no token, from an allowed and from a foreign origin.

## 3. Service-to-service tokens

A `client_credentials` token has no email and often no user. A filter that only reads user fields forwards nothing, and the service behind it can't tell who called. Read the client ID as well (the field's name depends on the identity provider), and forward it under its own header, not as a user.

## 4. Forged identity headers

If the gateway adds `X-User-Id`, the services behind it trust it. So the gateway has to **remove** any such header that arrives from outside, on every route, including routes without sign-in. And the services must not be reachable around the gateway.

**Test:** send `X-User-Id: someone-else` with a valid token, and without one.

## 5. Rate limits

Counters live in Redis or Valkey. Two questions:

- Without persistence they are gone after a restart. For short windows that's often acceptable. Write it down.
- What happens when the store can't be reached: does everything pass, or nothing? That's a choice for `SEC-00`, not an accident.

## 6. Trace IDs

A filter that always makes a new ID breaks the link to the logs of the proxy in front. Keep an existing one, but only if it comes from your own proxy and looks valid. Otherwise strangers write in your logs.

## 7. Headers

Spring Security on WebFlux adds a set of headers by default (no caching, no content sniffing, no framing, HSTS on HTTPS). So a missing `.headers(…)` block is not a finding. Look at the real response. Things to add on purpose: a content security policy and a referrer policy.

HSTS only appears on requests the application sees as HTTPS. Behind a proxy that ends TLS, check it from outside.

## Reporting

Use the project's own class names and paths. If an architecture decision promises something the code doesn't do, name the decision; that makes the finding stronger.
