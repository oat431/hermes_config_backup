# Vitest, Testing Library and MSW

First set up in August 2026 with React 19, Vite 7 and MSW 2. Vite 8, Vitest 5 and MSW 3 came out since. The package facts below were checked on 2026-12-22, but this setup wasn't run again with them.

## Set up, in this order

1. Dev dependencies: `vitest jsdom @testing-library/react @testing-library/user-event @testing-library/jest-dom msw`
2. `vitest.config.ts`: jsdom, globals, the setup file, and **the same `@` alias as the app**. Without it, imports work in the app and fail in tests.

```ts
import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";
import { fileURLToPath } from "node:url";

export default defineConfig({
  plugins: [react()],
  resolve: { alias: { "@": fileURLToPath(new URL("./src", import.meta.url)) } },
  test: {
    environment: "jsdom",
    globals: true,
    setupFiles: ["./src/test/setup.ts"],
    include: ["src/**/*.test.{ts,tsx}"],
    css: false,
  },
});
```

3. `src/test/setup.ts`:

```ts
import "@testing-library/jest-dom/vitest";
import { server } from "../mocks/server";

beforeAll(() => server.listen({ onUnhandledRequest: "error" }));
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

// jsdom has no matchMedia
window.matchMedia ??= (query) =>
  ({ matches: false, media: query, addEventListener() {}, removeEventListener() {}, dispatchEvent: () => false }) as unknown as MediaQueryList;
```

4. TypeScript: add `vitest/globals` to `types`, and `vitest.config.ts` to an `include`.
5. Scripts: `"test": "vitest run"`. Run it with `npm test` or `npx vitest run`. `vite test` isn't a command.

## One wrapper with all providers

A page renders a layout, the layout a menu, the menu a badge that reads the store. So a page test needs everything the app has:

```tsx
export function renderWithProviders(ui: ReactElement, { route = "/" } = {}) {
  const client = new QueryClient({ defaultOptions: { queries: { retry: false } } });
  return render(
    <QueryClientProvider client={client}>
      <AuthProvider>
        <MemoryRouter initialEntries={[route]}>{ui}</MemoryRouter>
      </AuthProvider>
    </QueryClientProvider>,
  );
}
```

A new client for each test, and no retries, or a test for an error waits for them.

## Fake answers for tests and demo

```text
src/mocks/handlers.ts   the answers: same envelope, same status codes as the real API
src/mocks/server.ts     setupServer(...handlers) from msw/node, for tests
src/mocks/browser.ts    setupWorker(...handlers) from msw/browser, for the demo
```

`npx msw init public/ --save` writes the worker file. Start it before the first render:

```ts
async function startDemo() {
  if (import.meta.env.APP_DEMO !== "true") return;
  const { worker } = await import("./mocks/browser");
  await worker.start({ onUnhandledRequest: "bypass" });
}
void startDemo().finally(renderApp);
```

- **Demo mode is off unless it is switched on.** The other way round, a production build with a forgotten setting talks to fake data.
- Let a protected answer check the token, so "session ended, user is signed out" can be tested from end to end.
- Show the demo sign-in on the page, and say that it is a demo.

MSW 3: ES modules only, Node 22.12 or newer, TypeScript 5.9 or newer. `graphql` moved to `msw/graphql`.

## What to test

| Kind | Example |
|---|---|
| Hook with a timer | Debounce: first value at once, nothing before the delay, the new value after it, and **a quick series gives one value**. The last one proves the clean-up |
| Hook with storage | Default, written through, read again after a fresh mount |
| Pure logic | Reducers and selectors, without a DOM |
| Page | Labels are connected, empty submit is blocked with messages, wrong password shows an alert, success goes on |
| Context | A small probe component; sign out clears everything; a 401 signs out; using it outside its provider throws |

## Error and cause

| Message | Cause |
|---|---|
| `could not find react-redux context value`, "No QueryClient set" | The test lacks a provider. Use the wrapper |
| `Found multiple elements with the text of: /password/i` | The button "Show password" matches as well. Match the exact label, or name the button differently |
| `Cannot find name 'beforeAll'` | `vitest/globals` isn't in `types` |
| ESLint: "file was not found in any of the provided project(s)" | The config file is in no `include` |
| `matchMedia is not a function` | The stand-in above is missing |
| `no-misused-promises` at `setTimeout(() => navigate(…))` | `setTimeout(() => { void navigate("/login"); }, 3000)` |
| `Unused eslint-disable directive` | It was fixed; `npx eslint . --fix` removes the comment |
| A date test fails on the year | `th-TH` shows the Buddhist year: 2026 is **2569** |
| Hermes refuses `vite build` as a "long-lived process" | It takes every `vite` command for a server. Use `npm run build`, or `node ./node_modules/vite/bin/vite.js build` |
| A tool refuses to edit `tsconfig.json` | It contains comments, so it isn't strict JSON. Edit it as text |
