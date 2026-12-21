# Spring Cloud Gateway + Eureka

## Spring Cloud Gateway + Eureka Pattern

### Gateway compose environment (verified)

```yaml
environment:
  SERVER_PORT: "8000"
  MANAGEMENT_SERVER_PORT: "8000"    # Merge actuator onto main port
  SPRING_PROFILES_ACTIVE: prod
  # JWT — realm name must match, not "flowerogate" or other legacy names
  JWT_ISSUER_URI: https://auth.panomete.com/realms/panomete
  JWT_JWK_SET_URI: https://auth.panomete.com/realms/panomete/protocol/openid-connect/certs
  # Valkey — container name + password (not host.docker.internal)
  REDIS_HOST: local-valkey
  REDIS_PORT: "6379"
  REDIS_PASSWORD: ${VALKEY_PASSWORD}
  REDIS_SSL: "false"
  # Eureka — enable + correct URL (not eureka:8761)
  EUREKA_CLIENT_ENABLED: "true"
  EUREKA_URI: http://flowero-discover:8999/eureka
  # Disable features not yet needed
  SPRING_AUTOCONFIGURE_EXCLUDE: org.springframework.cloud.circuitbreaker.resilience4j.Resilience4JAutoConfiguration
  OTLP_ENABLED: "false"
  # SecurityConfig requires this — no default in code
  APP_POST_LOGIN_REDIRECT_URL: ${POST_LOGIN_REDIRECT_URL}
  KEYCLOAK_GATEWAY_SECRET: ${KEYCLOAK_GATEWAY_SECRET}
```

### Gateway Dockerfile (Alpine — uses wget for healthcheck)

```dockerfile
FROM eclipse-temurin:25-jdk-alpine AS builder
WORKDIR /app
COPY gradlew gradlew.bat settings.gradle build.gradle ./
COPY gradle/ gradle/
RUN chmod +x gradlew && ./gradlew dependencies --no-daemon 2>/dev/null || true
COPY src/ src/
RUN ./gradlew bootJar --no-daemon -x test

FROM eclipse-temurin:25-jre-alpine
RUN addgroup -S flowero && adduser -S flowero -G flowero
WORKDIR /app
COPY --from=builder /app/build/libs/*.jar app.jar
EXPOSE 8000
USER flowero
# Alpine has wget via busybox — no curl install needed
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD wget -qO- http://localhost:8000/actuator/health/liveness || exit 1
ENTRYPOINT ["java", "-XX:+UseZGC", "-XX:MaxRAMPercentage=75.0", "-jar", "app.jar"]
```

**Key difference from Ubuntu-based images:** Alpine (`jre-alpine`) has `wget` via
busybox but NOT `curl`. Ubuntu (`jre-noble`) has neither. Use `wget` for Alpine
healthchecks, or `apt-get install curl` for Ubuntu.

### Gateway routing (application.yaml)

```yaml
spring:
  cloud:
    gateway:
      routes:
        - id: blog
          uri: lb://cute-gufo              # Eureka service name
          predicates: [Path=/api/blog/**]
          filters:
            - StripPrefix=1                # /api/blog/posts → /posts
            - RemoveRequestHeader=Authorization
            - name: RequestRateLimiter
              args:
                key-resolver: "#{@ipKeyResolver}"
                redis-rate-limiter.replenishRate: 100
                redis-rate-limiter.burstCapacity: 200
        # ... more routes
```

### Gateway prerequisites checklist

Before deploying Gate, verify:
- [ ] Guard healthy (JWKS endpoint reachable)
- [ ] Discover healthy (Eureka registry available)
- [ ] Valkey healthy (password known)
- [ ] `.env` has: `VALKEY_PASSWORD`, `KEYCLOAK_GATEWAY_SECRET`, `POST_LOGIN_REDIRECT_URL`
- [ ] `flowero-gateway` OAuth2 client registered in Keycloak `panomete` realm
- [ ] Nginx block for `api.panomete.com` created
- [ ] Port 8000 free

### Gateway 401 behavior

- **Browser request** (`Accept: text/html`) → 302 redirect to Keycloak login
- **API request** (no token) → 401 JSON body
- **API request** (valid JWT) → route to backend via Eureka → 502 if no backend registered (expected in Phase 1)

### Post-login redirect URL

`SecurityConfig` uses `@Value("${app.post-login-redirect-url}")` with NO default.
If `POST_LOGIN_REDIRECT_URL` is not set in `.env`, the app crashes on startup.
Always set it before deploying Gate.

## Repository Architecture

**NOT a monorepo.** Each service has its own GitHub repo. CI/CD workflows live inside each repo (not a shared `.github/workflows/` at root).

```
oat431/flowero-guard      → .github/workflows/{ci,deploy}.yml
oat431/flowero-discovery  → .github/workflows/{ci,deploy}.yml
oat431/flowero-gateway    → .github/workflows/{ci,deploy}.yml
```

Each repo gets its own `TS_AUTH_KEY` and `HOMELAB_SSH_KEY` secrets (duplicated across repos).
