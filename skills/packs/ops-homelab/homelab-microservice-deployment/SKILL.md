---
name: homelab-microservice-deployment
description: "Use when deploying a new service to the homelab, wiring compose, ports or CI/CD, or fixing a 502 on first deploy."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [homelab, docker, compose, deployment, cicd, nginx]
    related_skills: [network-ops, docker-service-updates, keycloak-deployment, homelab-infra-audit, release-readiness-audit]
---

# Homelab Microservice Deployment

Getting a new containerised service onto the homelab, from registry check to a verified public URL. Updating or removing one is `docker-service-updates`.

## Order of work

1. **Registry.** Check the service list and the port convention (`AGENT_KB_ROOT/operator/facts/homelab.md` points to both), then `ss -tlnp` on the server. Notes lag behind; the socket list doesn't.
2. **Exposure.** Decide public or private before writing config. No login of its own means Tailscale only.
3. **Dependencies first.** Databases, then identity provider, then service registry, then gateway. A service deployed before its dependency collects workarounds.
4. **Show the plan.** Compose file, Nginx site, environment variable names and rollback go to Panomete before anything changes on the server.
5. **Deploy one service.** Verify, report, wait for approval, then the next.
6. **Finish it.** Registry row, monitoring check and service note are part of the deploy.

## Compose rules

```yaml
services:
  my-service:
    image: ghcr.io/<owner>/<repo>:<tag>     # pulled, never built on the server
    container_name: my-service
    ports:
      - "127.0.0.1:<port>:<container-port>" # Nginx is the only way in
    env_file: .env                          # chmod 600; names documented in .env.example
    networks: [shared-network]
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://127.0.0.1:<container-port>/health"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 30s
    deploy:
      resources:
        limits:
          memory: 512M

networks:
  shared-network:
    external: true
    name: db-network
```

- **Container names are the hostnames** on `db-network`: `local-postgres`, `local-valkey`, `local-mongodb`. `host.docker.internal` doesn't exist on Linux.
- **Healthchecks use `127.0.0.1`.** `localhost` can resolve to `::1` while the app listens on IPv4 only, and the container then reports unhealthy while it works.
- **`docker compose restart` doesn't reload `.env`.** Run `docker compose up -d`, which recreates what changed.
- **Create bind-mounted files first.** If the file is missing, Docker makes a *directory* with that name and the app crash-loops.
- **Add services with a YAML parser or by rewriting the file.** Appending text can nest the service under `networks:`.

### Which probe tool the image has

| Image | Use |
|---|---|
| Alpine-based, Prometheus | `wget` |
| Uptime Kuma | `curl` |
| Grafana | either |
| Ubuntu-based JRE | neither: install `curl` in the Dockerfile |
| Keycloak | neither: `timeout 5 bash -c '</dev/tcp/127.0.0.1/8080'` |
| Loki 3.7 and later | no shell at all: leave the healthcheck out |

Check with `docker exec <c> which curl wget`. Images change between versions.

## Public access

The wildcard tunnel already covers new subdomains, so add only an Nginx site. Rules and templates: `network-ops`.

## CI/CD

GitHub Actions builds and pushes to GHCR; the server only pulls. No source code on the server. Runners reach it by joining the tailnet for the length of the job, and deploys are started by hand (`workflow_dispatch`). Details: `references/cicd-ghcr.md`, `references/tailscale-cicd-bridge.md`.

## 502 on first deploy

Run `scripts/502-debug-ladder.sh <ssh-target> <container> <port> <domain>`, or walk it by hand: container running, restart count, port listening, app answers locally, Nginx site exists, `nginx -t`, logs, public URL. Don't start with the logs; a missing container has none. Worked example: `references/deployment-debugging.md`.

## Verify

- [ ] Healthy, with restart count 0 after two minutes
- [ ] The local port and the public URL return the expected code
- [ ] A real action works: log in, run a query
- [ ] It survives `docker compose up -d --force-recreate`
- [ ] Registry row, monitoring check and service note exist

## Panomete does these by hand

Passwords, keys and `.env` values, UFW rules, the Portainer admin password, rclone sign-in. Give the variable name or the exact command, never a value.

## References

| Topic | File in `references/` |
|---|---|
| Multi-service compose, Eureka client, Spring profiles | `docker-compose-patterns.md` |
| Spring Boot images and healthchecks | `spring-boot-docker-patterns.md` |
| Gateway and service discovery | `spring-cloud-gateway.md` |
| Moving an app onto the shared databases | `shared-database-migration.md` |
| pnpm monorepo in Docker | `pnpm-monorepo-docker.md` |
| Prometheus, Grafana, Loki, Uptime Kuma | `observability-stack.md`, then `observability-pitfalls.md` |
| Backups with rclone | `backup-automation.md` |
| App notes | `searxng.md`, `infisical.md`, `ots.md`, `bytestash.md`, `couchdb.md`, `github-stats-extended.md` |

App notes record how each was installed in mid-2026. Check the current image and docs before reusing a version or a flag.
