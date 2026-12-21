# Observability stack: pitfalls

The stack itself: `observability-stack.md`.

> **Loki 3.7 and later is distroless** (no shell, no `wget`): remove its compose healthcheck and make Promtail depend on `service_started`. Any older note that gives Loki a `wget` healthcheck is out of date (found 2026-12-10).

### Key Pitfalls

1. **Prometheus target "down" with 404** — Spring Boot needs `micrometer-registry-prometheus` dependency AND `prometheus` in `management.endpoints.web.exposure.include`. Without the dependency, the endpoint returns 404.

2. **Keycloak metrics on management port 9000, NOT main port 8080** — With `KC_METRICS_ENABLED=true`, metrics are at `http://container:9000/metrics`. Prometheus scrape target must use port 9000.

3. **Promtail `docker_sd_configs` with filters fails** — Use filesystem log reading instead:
   ```yaml
   scrape_configs:
     - job_name: docker-logs
       static_configs:
         - targets: [localhost]
           labels: {job: docker-logs, __path__: /var/lib/docker/containers/*/*.log}
       pipeline_stages:
         - docker: {}
   ```

4. **Loki ingestion rate limit exceeded** — Default is 4MB/s. Increase in loki-config.yml:
   ```yaml
   limits_config:
     ingestion_rate_mb: 16
     ingestion_burst_size_mb: 32
   ```

5. **Grafana alert rules "data source not found"** — Alert rules need the actual Prometheus datasource UID, not a placeholder. Get it via:
   ```bash
   curl -sf -u admin:$GRAFANA_ADMIN_PASSWORD http://localhost:3000/api/datasources | python3 -c "import sys,json; [print(d['uid']) for d in json.load(sys.stdin) if d['type']=='prometheus']"
   ```

6. **Keycloak healthcheck — no tools in image** — Keycloak image has no curl, wget, or even `which`. Use TCP check:
   ```yaml
   healthcheck:
     test: ["CMD-SHELL", "timeout 5 bash -c '</dev/tcp/localhost/8080' || exit 1"]
   ```

7. **Uptime Kuma healthcheck — `wget` not found** — The `louislam/uptime-kuma` image does NOT have `wget` (unlike Prometheus/Grafana/Loki which do). The default image healthcheck uses `wget` and permanently fails with `exec: "wget": executable file not found in $PATH`. Fix by overriding in compose:
   ```yaml
   uptime-kuma:
     healthcheck:
       test: ["CMD-SHELL", "curl -sf http://localhost:3001 > /dev/null"]
       interval: 15s
       timeout: 5s
       retries: 3
   ```
   `curl` IS available in the Uptime Kuma container. Container will go from `unhealthy` to `healthy` within one check interval after recreating.

### Prometheus Scrape Config (verified)

```yaml
scrape_configs:
  - job_name: "flowero-gate"
    metrics_path: "/actuator/prometheus"
    static_configs:
      - targets: ["flowero-gate:8000"]
  - job_name: "flowero-discover"
    metrics_path: "/actuator/prometheus"
    static_configs:
      - targets: ["flowero-discover:8999"]
  - job_name: "flowero-guard"
    metrics_path: "/metrics"
    static_configs:
      - targets: ["flowero-guard:9000"]  # Management port, NOT 8080
  - job_name: "prometheus"
    static_configs:
      - targets: ["localhost:9090"]
```
