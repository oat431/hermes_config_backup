---
name: spring-boot-service
description: "Use when building or fixing a Spring Boot 4 service in Java: Eureka, gateway, OAuth2 login, tests, Docker."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [java, spring-boot, spring-cloud, eureka, gateway, oauth2, gradle]
    related_skills: [full-stack-repository-bootstrap, issue-to-pull-request, spec-driven-design]
---

# Spring Boot 4 Service

What differs from the Spring Boot 3 that most examples show. From two platform services built with Boot 4.1 and Java 25 in July 2026, compared with the official guides on 2026-12-22. Look up current versions before starting.

Checklist by tier: `VAULTS_ROOT/swe-knowledge/checklist/api-checklist/spring-boot-api.md`.

## Build

```groovy
plugins {
    id 'java'
    id 'org.springframework.boot' version '<boot-version>'
    id 'io.spring.dependency-management' version '<plugin-version>'
}
java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }

dependencyManagement {
    imports { mavenBom "org.springframework.cloud:spring-cloud-dependencies:<train>" }
}
```

- Boot 4.1 worked with Spring Cloud 2025.1. Each Cloud train fits certain Boot versions; check the table on the project page before raising one of them.
- **Name only the starters.** The BOM picks versions for Eureka, Jersey and Jackson; pinning one of those breaks the set.

| Boot 3 | Boot 4 |
|---|---|
| `spring-boot-starter-web` | `spring-boot-starter-webmvc` |
| `spring-cloud-starter-gateway` | `spring-cloud-starter-gateway-server-webflux` |
| Jackson 2, `com.fasterxml.jackson` | Jackson 3, `tools.jackson`. The annotations keep the old package. Customise with a `JsonMapper` bean, not `ObjectMapper` |
| One test starter | One for each area, such as `spring-boot-starter-webmvc-test` |

## Tests

**`TestRestTemplate` doesn't compile.** It moved to the module `spring-boot-resttestclient` and the package `org.springframework.boot.resttestclient`, and is no longer set up by itself. Three ways:

1. `RestTestClient` with `@AutoConfigureRestTestClient`: the new choice for servlet applications.
2. The old class: add `spring-boot-resttestclient` for tests and `spring-boot-restclient` at runtime, and put `@AutoConfigureTestRestTemplate` on the class.
3. A plain `RestTemplate` with `@LocalServerPort`. It throws on 4xx and 5xx, so it suits simple health checks.

**The context doesn't start in tests, because of OAuth2.** The errors hide each other:

| Message | Cause | Fix |
|---|---|---|
| `PlaceholderResolutionException` | An `@Value` without default isn't in the test configuration | Add it there |
| `clientRegistrationRepository cannot be null` | `.oauth2Login()` needs a client registration | Add a test registration |
| `ConnectException` in `ClientRegistrations` | `issuer-uri` under `client.provider` fetches the provider's metadata at start | Leave it out in tests and name the endpoints |

```yaml
spring.security.oauth2.client:
  registration:
    keycloak:
      client-id: test-client
      client-secret: <any-test-value>
      authorization-grant-type: authorization_code
      redirect-uri: "{baseUrl}/login/oauth2/code/{registrationId}"
      scope: openid,profile,email
  provider:
    keycloak: # no issuer-uri here
      authorization-uri: http://localhost:9000/realms/test/protocol/openid-connect/auth
      token-uri: http://localhost:9000/realms/test/protocol/openid-connect/token
      user-info-uri: http://localhost:9000/realms/test/protocol/openid-connect/userinfo
      jwk-set-uri: http://localhost:9000/realms/test/protocol/openid-connect/certs
      user-name-attribute: preferred_username
```

Excluding the auto-configuration doesn't help while the real security configuration still calls `.oauth2Login()`. Tests that aren't about security can import a `@TestConfiguration` with a permissive `@Primary` filter chain. **Tests about security never do;** otherwise they pass on an open door.

**Removing a default** from `@Value("${name:default}")` breaks every test that starts the context, not only those that use it. Search the test configurations first. A default is right for a harmless value and wrong for a secret or an address that must be set.

## CORS

`setAllowedOrigins` compares text, so `https://*.example.com` never matches. Use `addAllowedOriginPattern`. With credentials allowed, a bare `*` is refused as an origin; a pattern for our own domain works.

## Eureka

- Standalone server: `register-with-eureka: false` and `fetch-registry: false`.
- Names appear in capitals; hyphens and underscores stay. Compare with capitals in tests.
- `/eureka/apps` answers XML, or JSON with `Accept: application/json`.
- API and dashboard share one port. Two host ports can point at it, but **a port mapping exists only on the host.** Another container always uses the inside port, whatever is mapped.
- Harmless when it stops: "Unregistering application … with status DOWN", and `Cannot clean connections` from the Jersey client.
- Worth testing: context starts, health is `UP`, dashboard opens, empty registry in XML and JSON, and it isn't registered with itself.

## Image

Two stages: build with a JDK image, run with a JRE image as its own user. Copy the Gradle files first and the source later, so dependencies stay cached. Match `-Xmx` to the container: heap is only part of the memory, and a service with a 256 MB limit ran with `-Xmx192m`. Measure under load.

## On Windows

In Git Bash, `JAVA_HOME="/c/Program Files/…"` becomes `C:\c\…` and Gradle warns. Write `C:/Program Files/…`. The build works either way when the toolchain finds the JDK.

## Done when

`./gradlew clean build` passes with every test run, not skipped. The container is healthy, sign-in was tried against the real provider, and README and `.env.example` match.
