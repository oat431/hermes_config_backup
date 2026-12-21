# Phone-Control Options Landscape

When raw ADB from the terminal is not the right packaging. Decision table for this Windows host.

## Choose by task shape

| Task shape | Best fit | Why |
|---|---|---|
| One-off settings change, verify a state, take a screenshot | **Raw ADB + uiautomator** (the SKILL.md loop) | zero installs, already works |
| Multi-step app flows, interactive exploration | **mobile-mcp** (mobile-next) or `uvx android-mobile-mcp` | screenshot/tap/list-elements as named MCP tools |
| Repeatable scripted setup (e.g. re-apply phone config after reset) | **uiautomator2 (Python)** | scriptable element queries + assertions, reusable runbook script |
| Android UI testing at app-dev scale | Appium / android-mcp-server (minhalvp) | overkill for personal config tasks |

## Availability notes (checked on this host)

- Hermes catalog plugins `android-pilot` and `android-emulator` are **Linux/macOS only** — not usable on this Windows host.
- Hermes catalog skills `android-adb`, `adb-phone-control`, `adb-controller` exist (community tier) if an installable packaging is wanted; raw ADB needs none of them.
- iPhone is a hard wall on Windows: real-device UI control requires macOS (XCUITest/WebDriverAgent). On Windows at most limited file access via `pymobiledevice3`. Recommend "not practical from this machine" for iOS.

## General rules

- Prefer raw ADB first; reach for an MCP only when the loop gets repetitive enough that named tools pay for the install.
- Any installed MCP still obeys the SKILL.md standing rules (review-then-execute, no credential apps) — packaging does not change the safety boundary.
