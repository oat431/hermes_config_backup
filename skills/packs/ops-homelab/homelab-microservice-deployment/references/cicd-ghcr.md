# CI/CD: build in GitHub, pull on the server

## CI/CD Migration: build → image (Critical Pattern)

Once CI/CD is set up, the server must ONLY pull pre-built images from GHCR. Never build on the server.

**Wrong (building on server):**
```yaml
flowero-discover:
  build:
    context: ./flowerodiscovery
    dockerfile: Dockerfile
```

**Correct (pulling from GHCR):**
```yaml
flowero-discover:
  image: ghcr.io/oat431/flowero-discovery:latest
```

**Migration steps:**
1. Update compose: replace `build:` with `image: ghcr.io/...`
2. Remove local repo copies from server (`rm -rf ~/platform/flowerodiscovery`, etc.)
3. Server layout becomes: `.env`, `docker-compose.platform.yml`, `docker-compose.observability.yml`, `observability/` config dir
4. Verify: `docker ps` should show GHCR image names, not local build names

**Why:** The user explicitly corrected this — "why you modified the local repo in the first place, i thought we just setup ci/cd". Source code lives in GitHub. CI builds + pushes to GHCR. Server pulls. No source code on server.

### CI Pitfalls (Gradle projects)

- **`gradlew: Permission denied`** — Windows doesn't preserve Unix execute bits.
  Fix: `git update-index --chmod=+x gradlew` AND add `chmod +x gradlew` step in CI.
- **`Task 'checkstyleMain' not found`** — Only run if Checkstyle plugin is in `build.gradle`.
  If the project doesn't have it, remove the lint step entirely.
- **`.dockerignore` excluding needed files** — The Guard CI failed because
  `panomete-realm.json` was listed in `.dockerignore`. Always verify `.dockerignore`
  doesn't exclude files referenced by `COPY` in the Dockerfile.

### GHCR Package Visibility Pitfall

GHCR package visibility is **separate from repo visibility**. Making a repo public
does NOT make its container image public. You must also set the package to public:

1. Go to `https://github.com/<owner>/<repo>/packages`
2. Click the container package → **Package settings**
3. Under **Danger Zone** → **Change visibility** → **Public**

Or link the package to the repo (inherits visibility). Without this,
`docker pull` from a public repo still returns `unauthorized`.
