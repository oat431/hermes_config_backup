---
title: "Paths"
tags: [agent-kb, fact, setup]
created: 2026-12-21
owner: _common
audience: [all]
---

# Paths

By default there is nothing to fill in here.

| Name | Default | Override |
|---|---|---|
| `VAULTS_ROOT` | The folder that contains the `hermes_config_backup` repo | none |
| `AGENT_KB_ROOT` | `hermes_config_backup/agent-knowledge-base` | never |

To override, replace `none` with a path in forward slashes, for example `D:/notes` or `~/vaults`. The check script reads this table.
