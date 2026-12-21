# Version probes: installed vs available

Commands that answer "what is running" and "what is offered" for each deployment shape. Substitute the
real repo/name/tag. Fetch to a file, then read it — do not pipe a download straight into an interpreter.

## Docker image: what is running

```bash
docker inspect <repo>/<name>:<tag> --format 'id={{.Id}} created={{.Created}} version={{index .Config.Labels "org.opencontainers.image.version"}}'
docker inspect <repo>/<name>:<tag> --format '{{index .RepoDigests 0}}'
docker inspect <container> --format 'started={{.State.StartedAt}} restarts={{.RestartCount}} health={{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}} policy={{.HostConfig.RestartPolicy.Name}}'
```

`started` plus `health=none` is how you recognise "no healthcheck, so staleness is invisible".
`restarts` counts Docker-initiated restarts only — a container the user started by hand shows 0.

## Docker image: what is offered

```bash
OUT="${TMPDIR:-.}/tag.json"
curl -s -o "$OUT" "https://hub.docker.com/v2/repositories/<org>/<repo>/tags/latest"
python -c "import json,sys;d=json.load(open(sys.argv[1]));print(d['last_updated'], d['digest'])" "$OUT"
```

Most recently published tags — how you read a rolling-release project's version stream:

```bash
OUT="${TMPDIR:-.}/tags.json"
curl -s -o "$OUT" "https://hub.docker.com/v2/repositories/<org>/<repo>/tags?page_size=12&ordering=last_updated"
python -c "import json,sys;[print(t['name'],'|',t['last_updated']) for t in json.load(open(sys.argv[1]))['results']]" "$OUT"
```

For GHCR-hosted images use the GitHub packages UI/API instead; the tag list has the same dated-tag shape.

## Release metadata: when there is nothing to read

```bash
OUT="${TMPDIR:-.}/rel.json"
curl -s -o "$OUT" "https://api.github.com/repos/<org>/<repo>/releases/latest"
curl -s -o "$OUT" "https://api.github.com/repos/<org>/<repo>/tags?per_page=5"
head -c 300 "$OUT"
```

An empty array (or a null/`Not Found` body) for a project that clearly ships constantly means it is
rolling-release: version identity is the registry tag (date + commit) and the changelog is the commit
history. Stop digging and report the date gap.

## Application endpoint: what the process believes

Prefer the app's own report over any label:

- SearXNG: `GET /config` → `.version`; functional probe `GET /search?q=test&format=json`, and read
  `unresponsive_engines` for per-backend health
- Common alternatives: `/healthz`, `/health`, `/api/version`, `/version`

```bash
OUT="${TMPDIR:-.}/cfg.json"
curl -s -o "$OUT" "http://127.0.0.1:<port>/config"
python -c "import json,sys;print(json.load(open(sys.argv[1]))['version'])" "$OUT"
```

## Functional probe that survives warm-up

A just-restarted container fails dependency checks, so retry before concluding anything:

```bash
OUT="${TMPDIR:-.}/probe.json"
for i in 1 2 3; do
  curl -s -m 25 -o "$OUT" "http://127.0.0.1:<port>/<probe>"
  python -c "import json,sys;d=json.load(open(sys.argv[1]));print('results=%s unresponsive=%s' % (len(d.get('results',[])), d.get('unresponsive_engines') or 'none'))" "$OUT" 2>/dev/null || echo "attempt $i: not ready"
  sleep 8
done
```

Run a handful of *varied* probes rather than repeating one query: many upstream throttles are
query-dependent, so a single query can hide a blocked backend or fake one.

## Compose inputs

```bash
docker inspect <container> --format '{{index .Config.Labels "com.docker.compose.project"}} | {{index .Config.Labels "com.docker.compose.project.config_files"}} | {{index .Config.Labels "com.docker.compose.project.working_dir"}}'
grep -nE '^<SERVICE>_(VERSION|PORT|HOST)=' <dir>/.env
grep -nE 'image:|restart:|healthcheck:' <dir>/compose.yml
```

A `healthcheck:` block is absent far more often than expected — note its absence explicitly, because it
is the reason drift stays silent.

## MCP server packages

Different layer, different probe — see the `hermes-mcp-diagnosis` skill (`npm view` for the offered
version, the `_npx` cache manifest for the running one).
