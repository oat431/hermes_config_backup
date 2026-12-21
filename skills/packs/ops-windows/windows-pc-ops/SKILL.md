---
name: windows-pc-ops
description: "Use when the Windows PC is slow, crashing or needs an audit: event logs, Start menu, Store apps, PATH, client DNS."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [windows, powershell, audit, appx, troubleshooting]
    related_skills: [hardware-ops, network-ops]
---

# Windows PC Ops

Audit and repair Panomete's Windows 11 laptop. The machine's specs, quirks and installed tools are in `AGENT_KB_ROOT/operator/facts/personal-devices.md`. **Read them first:** this is an Insider build, and some odd behaviour is already known.

## Fixing a problem

1. **What changed?** Update, driver, new app, new hardware, heat.
2. **Evidence before action:** error signature, count, and *first* occurrence. Line that time up with the update and app-deployment logs.
3. **Least invasive first:** setting, app repair, driver, system repair (`DISM`, then `sfc`), reinstall. Move on only when the step before failed.
4. **Restore point before** registry, driver or system changes.
5. **Prove it:** count the errors since the fix. "Seems fine" isn't a result.

Findings first; changes after Panomete agrees.

## Auditing

1. Read the newest PC audit, so this one can show drift.
2. Run `scripts/pc-audit-probe.ps1`. It is read-only and covers hardware, storage, network, security, software, services and seven days of errors:

   ```powershell
   powershell.exe -NoProfile -ExecutionPolicy Bypass -File pc-audit-probe.ps1 -ServerIp <server-tailscale-ip> > out.txt 2>&1
   ```

3. Disk wear and BitLocker status need an elevated shell. If they weren't read, record them as gaps.
4. Write the snapshot in the shape given in `AGENT_KB_ROOT/operator/guides/note-formats.md`.

| Looking for | Query |
|---|---|
| Hardware, OS | `Get-CimInstance` on `Win32_OperatingSystem`, `Win32_ComputerSystem`, `Win32_Processor`, `Win32_PhysicalMemory` |
| Disks | `Get-PhysicalDisk`; `Get-StorageReliabilityCounter` (elevated) |
| Security | `Get-MpComputerStatus`, `Get-NetFirewallProfile`, `manage-bde -status` (elevated) |
| Errors | `Get-WinEvent -FilterHashtable @{LogName='System','Application'; Level=1,2; StartTime=(Get-Date).AddDays(-7)}` |
| Installed software | Uninstall keys in HKLM, HKLM\WOW6432Node and HKCU |

## Running PowerShell from Git Bash

- Put the commands in a `.ps1` file and run it with `-File` and a `C:/...` path. In `powershell -Command "..."`, bash expands `$variables` first and the script arrives broken.
- Keep the file ASCII. One curly quote or long dash gives a "missing terminator" error somewhere else.
- For an elevated step, `Start-Process powershell -Verb RunAs -Wait` shows one UAC prompt for Panomete to accept. Have the script write its results to a file, and trust that file, not the exit code.
- After a timeout, check whether the process is still running before starting it again.

## Start menu, Store and app-package trouble

Read `references/windows-appx-debugging.md` first. Two rules matter most:

- **Never run `Reset-AppxPackage` on a system package without elevation.** It hangs and queues a stuck removal that blocks every app operation, Store updates included.
- **An app-package command that hangs with no output means the pipeline is wedged. Stop, and reboot.** More commands make it worse.

## Client DNS

Windows prefers IPv6 DNS from the router over a static IPv4 entry, so a correct-looking IPv4 setting may be unused.

- Read both `netsh interface ipv4 show dnsservers` and the `ipv6` form.
- Test with `Resolve-DnsName`, which uses the real resolver; `nslookup` asks only the first server. A blocked name returns `0.0.0.0` or `::`.
- After a router change: `ipconfig /release6`, then `/renew6`.

Commands to change it, and to undo the change: `references/pc-recipes.md`. Server side: `network-ops`.

## Pitfalls

Worked examples for most of these are in `references/pc-recipes.md`.

- **Docker Desktop runs on WSL2 here.** Uninstalling WSL removes its engine. If the goal is to drop an unwanted Linux distro, remove only that distro, and ask which one is meant.
- **MSYS2 Python isn't native Python.** `uv` and `pipx` reject it with `Unknown operating system: mingw_x86_64_ucrt_gnu`. Point them at the python.org interpreter.
- **`setx` affects new shells only.** Back up PATH before editing it.
- **Raw `msiexec` doesn't elevate itself.** Use `Start-Process msiexec.exe -Verb RunAs -Wait`, then check the uninstall keys.
- **Don't mass-disable the laptop vendor's services.** Fan control depends on some of them.
- **Disk encryption is Panomete's to switch on,** because it creates a recovery key. On Home editions, Device Encryption covers the system drive; other volumes may need a different tool. Recommend it, don't run it.
