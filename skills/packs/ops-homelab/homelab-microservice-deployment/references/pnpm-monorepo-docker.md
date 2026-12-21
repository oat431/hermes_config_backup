# Dockerizing a pnpm monorepo

### 7. Dockerizing pnpm Monorepos (Workspace + Turborepo)

pnpm workspace monorepos use symlinks between packages. A naive multi-stage Dockerfile that copies packages individually breaks module resolution at runtime (`ERR_MODULE_NOT_FOUND`).

**Working pattern** — use `pnpm deploy` to flatten the workspace:

```dockerfile
# Build: install, build shared packages, then deploy to flat bundle
RUN pnpm install --frozen-lockfile
RUN pnpm --filter @scope/shared-pkg build
RUN pnpm --filter ./apps/backend/ --legacy deploy ./deployment/

# Run: just copy the flat deployment bundle
COPY --from=builder /app/deployment ./deployment
```

**Pitfall: `--prod` strips runtime deps.** `pnpm deploy --prod` excludes `devDependencies`, but some apps list runtime-critical packages (like `express`) under `devDependencies`. If the app crashes with `Cannot find package 'express'`, remove `--prod` from the deploy command. The project's own `vercel.json` uses `--prod` but pairs it with a `vercel-preparation.sh` script that does additional setup — Docker doesn't have that.

**Pitfall: symlinks don't survive COPY.** Never try to manually copy `packages/core/build` + `node_modules` to the runner stage. pnpm's `node_modules/.pnpm` structure uses symlinks that Docker COPY doesn't preserve correctly. Always use `pnpm deploy` to produce a flat, self-contained bundle.
