---
name: keycloak-deployment
description: "Use when Keycloak fails, or needs deploying or a realm change: crash loops, HTTPS required, realm import, admin access."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [keycloak, oauth2, oidc, iam, docker]
    related_skills: [homelab-microservice-deployment, network-ops]
---

# Keycloak Deployment

Keycloak 26+ in Docker behind Nginx and a Cloudflare Tunnel, on a single node. Here it runs as `flowero-guard`, the identity provider the other platform services depend on, so **restarting it needs Panomete's OK**.

## Symptom to cause

| Log or symptom | Cause | Fix |
|---|---|---|
| `panomete-realm.json (Is a directory)`, crash loop | The file was missing at first start, so Docker created a directory | Stop, remove that directory, create the file, `docker compose up -d` (recreate, not restart) |
| `Permission denied` when editing the realm file | Docker created it as root | `sudo chown <user>:<user>` on that file |
| `HTTPS required` (403) | Keycloak sees plain HTTP: Cloudflare ends TLS, so `$scheme` is `http` | Nginx: `proxy_set_header X-Forwarded-Proto https;` |
| `KC_SSL_REQUIRED` has no effect | The realm's own `sslRequired` wins | Change it in the realm |
| `JOIN ... timed out`, about 20 s slower start | Trying to form a cluster | `KC_CACHE: local` |
| `Unable to find composite client role: view-profile` | A composite role points at client roles the JSON doesn't define | Remove those references; Keycloak creates its own defaults |
| `Referenced client scope ... doesn't exist` | Undefined optional scope | A warning only. Define it or remove it |
| `Hostname v1 options [proxy]`, `KEYCLOAK_ADMIN is deprecated` | Names from before version 26 | `KC_PROXY_HEADERS: xforwarded`, `KC_BOOTSTRAP_ADMIN_USERNAME` and `_PASSWORD` |
| "logged in as a temporary admin user" | By design: bootstrap admins are always temporary | Create a permanent admin (below) |
| Only the `master` realm exists | JSON not mounted, or `--import-realm` missing | Check the mount and the command |

Full messages and checks: `references/pitfalls.md`.

## Compose environment

```yaml
command: ["start", "--import-realm"]
ports:
  - "127.0.0.1:8001:8080"          # main
  - "127.0.0.1:<free-port>:9000"   # management: health and metrics. Host port 9000 may be taken
environment:
  KC_DB: postgres
  KC_DB_URL: jdbc:postgresql://local-postgres:5432/keycloak
  KC_DB_USERNAME: ${KC_DB_USERNAME}
  KC_DB_PASSWORD: ${KC_DB_PASSWORD}
  KC_BOOTSTRAP_ADMIN_USERNAME: ${KC_BOOTSTRAP_ADMIN_USERNAME}
  KC_BOOTSTRAP_ADMIN_PASSWORD: ${KC_BOOTSTRAP_ADMIN_PASSWORD}
  KC_HOSTNAME: auth.<domain>       # must equal the Nginx server_name; it becomes the token issuer
  KC_HTTP_ENABLED: "true"          # TLS ends at Cloudflare
  KC_PROXY_HEADERS: xforwarded
  KC_CACHE: local
  KC_HEALTH_ENABLED: "true"
  KC_METRICS_ENABLED: "true"
healthcheck:                       # the image has no curl and no wget
  test: ["CMD-SHELL", "timeout 5 bash -c '</dev/tcp/127.0.0.1/8080' || exit 1"]
volumes:
  - ./panomete-realm.json:/opt/keycloak/data/import/panomete-realm.json:ro
```

Database and role: `references/database-setup.md`. The Nginx site needs `client_max_body_size 10M` and the hardcoded `https` header.

**`sslRequired`: the v1 notes disagreed.** The template here ships `none`. `external` keeps Keycloak's own HTTPS check and is the stricter choice; it relies on Nginx sending `X-Forwarded-Proto https`. Fix the header first either way.

## Health and metrics live on port 9000

Inside the container, `8080` serves realms and the Admin Console, and `9000` serves `/health/ready` and `/metrics`. Prometheus scrapes `flowero-guard:9000`. A 404 for health on the main port is expected.

## Realm changes

The realm JSON in Git is the record. After any Admin Console change: Realm settings, Action, Partial export, include groups, roles and clients, then commit. Read the export for secrets before committing.

## Permanent admin, once after the first deploy

1. Sign in with the bootstrap admin.
2. Users, Create user, set a password with **Temporary off**, assign the `admin` role.
3. Sign in as the new user, then delete the bootstrap one.

Panomete types the passwords.

## Verify

```bash
curl -s https://auth.<domain>/realms/<realm>/.well-known/openid-configuration | jq .issuer         # https and the right host
curl -s https://auth.<domain>/realms/<realm>/protocol/openid-connect/certs | jq '.keys | length'   # above 0
curl -s -o /dev/null -w '%{http_code}\n' https://auth.<domain>/admin/                              # 302
```

First boot is slow (15 to 60 s) while Liquibase builds the schema.

## Resetting the database

This **deletes every user, session and realm change that isn't in the JSON**. It is only for a first deploy whose import went wrong, after a fresh dump exists and Panomete has agreed to exactly that consequence. Steps: `references/database-setup.md`, "Cleanup".

More background, including CI checks for the realm file: `references/homelab-deploy.md`.
