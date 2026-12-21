# Moving an app from its bundled database to the shared one

## Service Consolidation Pattern (Shared Databases)

When a third-party application ships its own bundled database (Valkey, Redis, PostgreSQL), replace it with the shared instance on `db-network`. This reduces resource usage and centralizes data management.

### Steps

1. **Remove the bundled service** from the application's `docker-compose.yml`
2. **Remove its volume** (the shared instance has its own)
3. **Add the application to `db-network`**:
   ```yaml
   services:
     app:
       networks:
         - db-network
   networks:
     db-network:
       external: true
   ```
4. **Configure the connection** — point the app at the shared service. If the shared service has a DNS alias matching the old bundled service name (e.g., `local-valkey` has alias `valkey`), the app may work with zero config changes.
5. **Handle authentication** — shared services may have passwords the bundled ones didn't. Add credentials via `settings.yml`, `.env`, or environment variables.

### DNS Alias Trick

`local-valkey` on `db-network` has aliases `["local-valkey", "valkey"]`. Applications that reference `valkey:6379` resolve to the shared instance automatically — no config rename needed.

### Verifying Connection

```bash
# Check container is on the right network
docker ps --filter "name=APP" --format "{{.Networks}}"

# Check logs for connection errors
docker logs APP 2>&1 | grep -i "redis\|valkey\|connect\|refused"

# HTTP health check
curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:PORT/
```

### Pitfalls

- **Remove `depends_on` healthcheck conditions when deleting bundled DBs** — compose files often declare `depends_on: {bundled-db: {condition: service_healthy}}`. Once the bundled service is removed, these blocks break `docker compose up` with "dependency failed to start". Delete them along with the service (external services can't satisfy `depends_on` anyway).
- **Multi-service apps may reference the DB from several services** — e.g., Penpot's backend AND exporter both declare `PENPOT_REDIS_URI`. Grep the whole compose for DB connection env vars and update every occurrence, not just the main app service.
- **File permissions (UID mismatch):** Container config files are often owned by the container's internal UID (e.g., SearXNG uses UID 977). Regular shell redirection (`>`) fails with "Permission denied". Use `sudo tee` instead:
  ```bash
  sudo tee /path/to/container-owned/config.yml > /dev/null << 'EOF'
  content here
  EOF
  ```
- **Env var overrides config file:** Some apps (like SearXNG) let environment variables override config files. If you set the connection in `settings.yml` AND as an env var, the env var wins — and may use the wrong key name (causing deprecation warnings). Pick one approach, not both.
- **Network name collision:** If the bundled service had the same container name as a shared service alias, Docker DNS conflicts. Rename the bundled service before removing it, or just remove it entirely.
- **SQLite-based apps cannot integrate:** Some apps (e.g., ByteStash uses `better-sqlite3`) are file-based with no network database support. Check `package.json` or container dependencies before attempting migration.
- **Port conflicts:** Always check occupied ports (`ss -tlnp | grep 127.0.0.1:`) before deploying. Common conflicts: port 3000 (Grafana), port 80 (system services).

### Documentation Workflow

When consolidating services, create a running guide in the user's **Obsidian vault** (`VAULTS_ROOT/oralita_md/home-lab/miscellaneous/` — verify the path first; the vault gets reorganized). The user reviews and edits docs locally in Obsidian — server-side docs get ignored.

Also update the port reference in `~/knowledge_base/oralita_md/Quick Note/Home Lab App.md` when ports change.

### Sequential Review Preference

Process one service at a time. After each migration:
1. Start the container
2. Verify it's healthy (HTTP check, logs, DB connectivity)
3. Present the results to the user
4. **Wait for user approval** before proceeding to the next service

Do NOT batch all migrations in one shot — the user reviews each change before moving on.

### Port Conflicts

Port 3000 is commonly taken by Grafana. Always check before deploying:

```bash
ss -tlnp | grep -E "127\.0\.0\.1:" | awk '{print $4}' | sort -t: -k2 -n
```

Known port allocations on the Panomete homelab:

| Port | Service |
|------|---------|
| 3000 | Grafana |
| 3001 | Uptime Kuma |
| 5432 | PostgreSQL |
| 5984 | CouchDB |
| 6379 | Valkey |
| 7000 | AdGuard |
| 7004 | SearXNG |
| 7005 | Infisical |
| 7006 | OTS |
| 7007 | StirlingPDF |
| 7008 | ByteStash |
| 7009 | Penpot |
| 7010 | GitHub Stats Extended |
| 8000 | Spring Cloud Gateway |
| 8001 | Keycloak |
| 8999 | Eureka |
| 9000 | Portainer |
| 9001 | Penpot (alt, direct access) |
| 9090 | Prometheus |
| 27017 | MongoDB |
