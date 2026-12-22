---
name: react-vite-spa
description: "Use when building or testing a React app with Vite: setup, API client, Tailwind and daisyUI, Vitest, MSW demo mode, CI."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [react, vite, typescript, tailwind, daisyui, vitest, msw, frontend, ci]
    related_skills: [full-stack-repository-bootstrap, issue-to-pull-request, ux-feature-design, playwright-suite-health-review]
---

# React App with Vite

For a single-page app: a dashboard, an internal tool, a small product behind a login. Something public that must be found by search engines is a Next.js question; ask the designer if no ADR settles it.

**Read the checklist first:** `VAULTS_ROOT/swe-knowledge/checklist/web-checklist/react.md`, and `web.md` next to it for the tier. It decides over habit. What it settles:

| Topic | Choice |
|---|---|
| Folders | By feature, not `components/` and `hooks/` at the top |
| Server data | TanStack Query. No `useEffect` with `fetch` |
| Shared client state | Context for what rarely changes (theme, session); a small store for what changes often. No Redux in a new project |
| API types | Generated from the OpenAPI file where there is one |
| Test runner | Vitest |
| Finding elements | `getByRole`, then `getByLabelText`. A test id is the last choice |
| Interaction | `userEvent`, not `fireEvent` |
| Fake network | MSW, not mocked modules |
| Long lists | `@tanstack/react-virtual` |
| Outside stores, media queries | `useSyncExternalStore`, not an effect that sets state |

An existing project keeps its own choices until an ADR changes them.

## Start

```bash
npm create vite@latest web -- --template react-ts --no-interactive
```

- **Node:** Vite 8 needs 20.19 or 22.12 and newer; MSW 3 needs 22.12. Check `node --version` in the shell that will run it. An agent's shell may find an older one first.
- **The package manager is the one whose lockfile exists.** Never add a second lockfile. After changing `package.json`: a normal install, commit the lockfile, then check that a frozen install works.
- Versions: take what the template gives, and look up the rest. Don't copy numbers from an old note.

**Tailwind 4 with daisyUI 5.** No `tailwind.config.js` and no PostCSS file, but the Vite plugin is needed, or no class does anything:

```ts
// vite.config.ts
import tailwindcss from "@tailwindcss/vite";
export default defineConfig({ plugins: [react(), tailwindcss()] });
```

```css
/* src/index.css */
@import "tailwindcss";
@plugin "daisyui";
```

Colours and spacing come from the project's tokens, not from hex values in components. `branding-ci` and the designer own them.

**"Cannot find module './index.css'"** in TypeScript: `src/vite-env.d.ts` with `/// <reference types="vite/client" />` is missing.

## Talking to the API

- One typed client in one place. It knows the envelope, the base address and what a 401 means. Components never call `fetch`.
- In development the Vite server passes `/api` on, so there is no CORS to solve:

```ts
export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), "APP_");
  return {
    envPrefix: "APP_",
    server: { proxy: { "/api": { target: env.APP_API_URL || "http://localhost:8080", changeOrigin: true } } },
  };
});
```

- **Every variable with the prefix ends up in the browser.** No secret may carry it.
- The browser can't reach a container by its service name. `http://api:8080` works between containers only.

## Every screen has four states

Loading, empty, error and filled. The designer's screen spec names them; if one is missing there, ask, don't invent. Inputs have labels, errors are tied to their field, and everything works by keyboard.

## Tests

The recipe, the shared provider wrapper and a table of errors with their causes: `references/testing-and-demo-mode-setup.md`.

Test what a user notices: submit an empty form, a wrong password, a list that is empty, a session that ends. A hook with a timer or storage gets its own test. Pure logic such as a reducer needs no DOM.

**One set of fake answers, two uses.** The same MSW handlers run the tests and a demo without a backend. Copy the real API's envelope and status codes exactly, or the demo shows an app that doesn't exist.

## `react-hooks` complains (version 7)

The newer rules follow the React compiler and flag patterns many tutorials use.

1. **Fix it for real first.** An effect that copies a prop into state usually isn't needed.
2. If the pattern is the point, for example a demo of render counts: one line, with a reason: `// eslint-disable-next-line <rule> -- <why>`.
3. Relax rules for test files in the config, by file pattern, never for everything.
4. Ignore generated files such as `public/mockServiceWorker.js`.

## CI

```yaml
on:
  push: { branches: [main, develop] }
  pull_request:
```

Then install from the lockfile, lint, type check, test, build. **Look up the default branch first** (`git remote show origin`). A workflow that listens to `main` in a repository that uses `dev` never runs, and nobody notices.

## Done when

- Lint has 0 errors, tests pass and the build works, each judged by its exit code. A failing test is reported, not quietly changed.
- After a push that Panomete asked for: `gh run list` shows green.
- The four states were looked at in a browser, in the narrow width too.
- The auditor gets the pull request. I don't approve it.
