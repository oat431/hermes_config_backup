---
name: docker-service-updates
description: "Use when updating or removing a self-hosted Docker service: version checks, digests, pinning, rollback, decommissioning."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [docker, update, rollback, homelab]
    related_skills: [homelab-microservice-deployment, homelab-server-recovery, network-ops]
---

# Updating a Self-Hosted Docker Service

"Is there an update?" is three separate questions: what image is actually running, what the registry
currently offers, and whether the app inside is healthy. Answer all three before proposing a change — a
container reporting `Up 2 months` can be either current or badly stale.

## When to Use

- The user asks whether a self-hosted service (SearXNG, Grafana, Uptime Kuma, Penpot, a database) has an
  update available
- A service looks healthy but its behaviour suggests an old build
- You are about to pin, bump, or roll back a compose-managed container
- You are about to remove or decommission a compose-managed stack

## 1. Identify what is actually deployed

Read the version from image metadata and from the running app, not from the compose file:

```bash
docker inspect <repo>/<name>:<tag> --format '{{.Id}} created={{.Created}} version={{index .Config.Labels "org.opencontainers.image.version"}}'
docker inspect <container> --format '{{index .Config.Labels "com.docker.compose.project.config_files"}}'
```

The compose label gives you the authoritative source directory — find the deployment from the label
rather than searching the filesystem, especially when the service may exist on more than one host. Then
confirm the build from the application's own endpoint (`/config`, `/version`, `/healthz`): the image
label can lag, and the endpoint is what clients actually see.

## 2. Determine what is available

Compare **digests**, never tag names — `:latest` exists in both the current and the stale state, so a tag
proves nothing. Pull the tag's current digest and `last_updated` from the registry and compare against
the local image. Digest equality proves sameness; digest inequality is *not* proof of difference for
multi-arch images, so confirm the version label or the app endpoint before announcing an update.

Exact commands and API shapes: `references/version-probes.md`.

## 3. Pin, do not float

When compose already parameterizes the version (`image: repo/name:${SERVICE_VERSION:-latest}`), set the
concrete tag in `.env` instead of tracking `latest`. Pinning makes the running state reproducible, turns
the next update into a one-line diff, and makes rollback a single value change. Two hosts floating on
`latest` can also run different builds while claiming the same version.

## 4. Back up the compose inputs first

Record `compose.yml`, `.env`, and any config-directory file you intend to touch in a timestamped backup
directory, plus the running image ID as the rollback reference. Restore = copy back and `up -d`.

## 5. Apply

```bash
docker compose pull && docker compose up -d
```

`restart: always` recreates a crashed container but **never re-pulls an image** — an update only happens
when something explicitly pulls. That is precisely why services drift for months while reporting healthy.

## 6. Verify with the live version AND a functional probe

- the version endpoint reports the new build
- exercise the service the way its clients do (a real query, a real API call) — not just a port check
- **repeat the functional probe after warm-up.** A container started seconds ago fails every dependency
  check it has and will report all of its backends as broken. Sleep ~30–45 s and re-probe before
  believing a degradation report, and again before acting on one.

## 7. Rollback

Revert the pin to the previous tag (or the recorded image ID) and `up -d`. Keep the backup directory
until the user confirms the new build is good.

## Pitfalls

- **No healthcheck + `restart: always` = invisible staleness.** The container reports `Up` indefinitely,
  so version drift is never surfaced. Verify by version, never by status.
- **A distroless image can make the *compose* healthcheck fail while the app is healthy.** Loki 3.7 has no shell and no `wget`, so a `wget .../ready` healthcheck reports `unhealthy` forever and any `depends_on: service_healthy` blocks its dependants. Read the health log (`docker inspect .State.Health.Log`) and drop or replace the check.
- **Persist stateful sidecars on the host.** A promtail `positions.yaml` under `/tmp` is lost on recreate → it replays every container log from the beginning; Loki then rejects entries older than `reject_old_samples_max_age` with HTTP 400. Seed positions at EOF and mount a host directory (`pos:/positions`), not a single file (atomic rename over a file bind-mount fails).
- **`docker compose up -d` printing `Running` means the pulled digest equals the running one** — a no-op, not a failed update. Confirm with `docker inspect <container> --format '{{.Image}}'` vs the tag's `{{.Id}}`.
- **Major version jumps migrate state silently.** Check the app's own migration lines (AdGuard `config_migrator: upgrade yaml from=34 to=35`, Grafana DB migrations) and re-run a functional probe, not just a port check.
- **After a shared database restarts, dependent apps log reconnect errors** for ~30–45 s. Verify their health endpoints before treating it as a failed update.
- **A registry or runbook naming a host is a claim, not a fact.** Services migrate between hosts and the
  registry lags behind. Confirm the host is reachable (e.g. `tailscale status`) and check for a duplicate
  deployment locally before investigating a "dead" service on the wrong box.
- **Do not apply conditional remediations on pre-fix evidence.** When the agreed action is "disable X if
  it is still broken", re-measure X after the update. Disabling components the update already fixed
  removes working capability and merely looks like diligence.
- **Rolling-release projects have no changelog.** When upstream states that every master commit is a
  release, stop looking for release notes (the GitHub releases API returns empty; there are no version
  tags). Report the date gap and the digest instead.
- **A wrapper MCP fronting the service can report "degraded" while the MCP is fine** — check the upstream
  container's uptime before debugging the client. Diagnosing the MCP side belongs to the main Hermes profile.

## Reporting

For fleet-wide sweeps, update in blast-radius order: DNS → stateless apps → monitoring → own images → databases last. Keep a timestamped config archive plus a per-container image-ID list first (`docker inspect -f '{{.Image}}'`), verify each service's live version *and* a functional probe, and leave old images un-pruned until the user confirms the new builds are good.

Give before/after versions with the evidence (digest or live-endpoint output), state plainly when
something needed no action, and ask before restarting a service other things depend on. "No update
needed" is a complete answer — do not invent work to look thorough.
