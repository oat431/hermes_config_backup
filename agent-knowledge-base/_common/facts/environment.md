---
title: "Environment"
tags: [agent-kb, fact]
created: 2026-12-21
owner: _common
audience: [all]
---

# Environment

| | |
|---|---|
| Time zone | Asia/Bangkok (UTC+7) |
| Main computer | Windows 11 laptop |
| Agent shell | Git Bash, POSIX syntax. Use PowerShell only for Windows system work, and label it |
| Server | One Linux homelab server running Docker |
| Vaults | Obsidian, one Git repo per vault, side by side in one folder |
| Languages | Thai and English. Notes may mix them; don't translate unless asked |

- Some vaults are saved to Git automatically by an Obsidian plugin. In a public repo that means **a file can be published minutes after it is saved**, so nothing secret may be written there even for a moment.
- **Hermes file tools on Windows drive paths** (`F:/…`): `search_files` can return nothing for a folder that exists; list it with `ls` or `find` instead. The `patch` tool wants the Windows form with backslashes.
- Server and device details belong to the operator.
