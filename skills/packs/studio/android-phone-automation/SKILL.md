---
name: android-phone-automation
description: "Use when driving the Android phone over ADB (UI, settings, screenshots, health checks)."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [android, adb, mobile, automation]
    related_skills: [hardware-ops, windows-pc-ops]
---

# Android Phone Automation (ADB)

Drive the user's Android phone from this Windows host over ADB. The device is already authorized when `adb devices -l` shows state `device`; ADB itself is installed (`C:/Users/Admin/platform-tools/adb.exe`, also on PATH as `adb`).

## When to Use

- The user asks to control, inspect, or configure something on their Android phone ("open app X and set Y", "take a screenshot", "play/pause music").
- A task needs the phone's screen state read back, UI elements tapped, or app settings changed to match a documented baseline.
- Setup aid: walking the user through ADB pairing/connection steps.
Not for: phone-side credential entry (user does it), banking/payment apps (refuse), iOS devices (see references/phone-control-options.md).

## Standing rules

- **Review-then-execute for every settings change.** Audit current state first, present a diff vs the documented target, apply only after explicit approval, verify each changed value afterward.
- **Never automate into banking, authenticator, payment, or password-manager apps.** Credentials, PINs, and passwords are typed by the user on the phone screen — never via `input text`. A phone is a single blast-radius surface (2FA + banking + email on one device): scope each session to one app/task, then disconnect.
- **For "config the settings for me" tasks, the target values come from the user's vault notes, not from me.** Find the documented baseline (e.g. `~/knowledge_base/oralita_md/audio/setup/` for UAPP/audio chains), diff current state against it, and change only what the notes or the user's explicit instruction specifies.
- **When the user must do phone-side actions** (enable USB debugging, approve RSA prompt, plug a peripheral), give numbered steps with expected outcomes plus a troubleshooting table keyed on what they see — they ask for copy-pasteable step-by-step, not prose.
- Steer away from sensitive apps visible on screen; say so when a screenshot shows them.

## Connection procedure

1. Phone unlocked, plugged in with a **data** cable (charge-only cables silently do nothing).
2. USB mode → **File transfer / MTP** (ADB is often hidden otherwise).
3. Developer options ON (tap Build number 7×), **USB debugging** ON.
4. Approve the **RSA fingerprint** dialog on the phone ("Always allow from this computer").
5. Verify: `adb devices -l` → state must read `device`.

| State seen | Meaning | Fix |
|---|---|---|
| `unauthorized` | RSA dialog not approved | tap OK on phone, replug |
| `offline` | flaky cable/port | replug, try another port/cable |
| *(empty)* | charge-only cable or wrong USB mode | step 2 + change cable |

## The control loop (look → read → act → verify)

1. **LOOK** — `adb exec-out screencap -p > shot.png`. Never `adb shell screencap` (the shell channel CRLF-mangles the PNG).
2. **Read pixels** — pass the **native Windows path** to `vision_analyze` (resolve with `cygpath -w /tmp/shot.png`); a POSIX `/tmp/...` path is not found by it.
3. **READ the UI** — `adb shell uiautomator dump` → XML with every element's `text`, `resource-id`, `bounds`, and toggle state. Read the screen as a structured tree, not by pixel-guessing.
4. **ACT** — `adb shell input tap X Y` (bounds center), `input swipe x1 y1 x2 y2 duration` for sliders, `input text`, `input keyevent`.
5. **VERIFY** — screencap again and confirm the state actually changed before reporting success.

Falls back gracefully: if `uiautomator dump` returns a sparse tree (custom-rendered/WebView screens), switch to vision — screenshot, tap by sight.

## Command quick reference

```bash
adb shell monkey -p <package> 1                    # launch app
adb shell am start -n pkg/.Activity                # launch specific activity
adb shell am start -a android.settings.X_SETTINGS  # deep-link to a settings page
adb shell input keyevent 85|87|88                  # media: play/pause, next, prev
adb shell input keyevent 24|25                     # volume up/down
adb shell settings put system screen_brightness N  # direct settings write (CLI-first)
adb push|pull local remote                         # move files to/from phone
```

**CLI-first:** if a goal has a `settings put`, intent, or `cmd` equivalent, prefer it over clicking through UI — atomic and reliable. Reserve UI clicking for third-party app internals.

## Pitfalls

- **Wired ADB occupies the phone's only USB-C port.** If the task needs a USB peripheral (DAC, dongle) plugged in, switch to wireless first: `adb tcpip 5555`, unplug, `adb connect <phone-ip>:5555`. Re-`adb tcpip 5555` after every phone reboot (one USB connect needed). Discover the IP via `adb shell ip route` — in practice the phone itself HOSTS the Wi-Fi hotspot the PC joins, so its address is that subnet's gateway (observed `<phone-ip>`, changes per network) and `adb connect <gateway>:5555` just works.
- **`FLAG_SECURE` apps (banking) return black screenshots and empty UI dumps** — expected by design, not a tool failure; do not try to work around it.
- **Non-debuggable apps' internal pref files are unreadable without root** (`run-as` fails). Verify settings changes visually from their settings screen. Root stays out of scope on the user's device.
- **Media playback is keys, not clicks** — play/pause/skip via keyevents 85/87/88 works in any player app.
- **Sliders (EQ bands, brightness)** need `input swipe` with a long `--duration` for drag semantics; a single tap sets position on some sliders but not all.
- HyperOS/Xiaomi devices: Bluetooth MACs are masked in `dumpsys` output; identify devices by name/Fast Pair metadata.

## App-specific maps

- `references/uapp-settings-map.md` — USB Audio Player PRO: settings navigation, setting locations, bit-perfect toast verification.

## Session close & reopen

- Close (per the user's manual-security boundary, the USB-debugging toggle is theirs to flip by hand): PC side runs `adb usb` + `adb disconnect <ip>:5555` to kill the TCP listener. Full runbook in the vault: `home-lab/audit/mobile/Manual-Closing-Debugging.md`.
- Reopen: USB debugging ON -> USB plug + RSA approve -> `adb devices -l` -> `adb tcpip 5555` -> `adb connect <phone-ip>:5555` (IP from `adb shell ip route`; when the phone is the hotspot host, its IP is the gateway). USB-C port then stays free for the MX1 DAC.
- `adb tcpip 5555` drops the USB transport briefly (adbd restart); sleep 2-3s before the next adb call.

## Options landscape

For when an MCP packaging beats raw ADB (multi-step app flows, repeatable scripted setups): see `references/phone-control-options.md`.
