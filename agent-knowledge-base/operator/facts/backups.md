---
title: "Backups"
tags: [fact, homelab, backup]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/deployment/backup-automation.md
  - VAULTS_ROOT/oralita_md/home-lab/audit/server/homelab-infra-audit-2026-12-10.md
source_checked: 2026-12-21
---

# Backups

> ⚠️ **Treat the homelab as not backed up until this is settled.** The notes contradict each other, and nobody has tested a restore.

| Note | Says |
|---|---|
| `VAULTS_ROOT/oralita_md/home-lab/deployment/backup-automation.md` (2026-07-24) | Scripts deployed and tested, cron installed: databases daily 03:00, volumes Sunday 04:00 |
| Audits of 2026-07-24, 07-26 and 2026-12-10 | No cron job. The last one adds: restore never rehearsed |

**To settle it**, on the server (read-only):

```bash
crontab -l; sudo -n crontab -l; systemctl list-timers --all   # is anything scheduled?
ls -la ~/scripts/ ~/backups/ ~/backups/postgres | tail -20     # scripts there? newest dump?
tail -20 ~/backups/backup.log                                  # last run
rclone lsl onedrive:panomete-backups/postgres | tail -5        # newest offsite copy
```

## The design in the July note

| What | How | Kept |
|---|---|---|
| PostgreSQL, all databases | `pg_dumpall`, gzip, rclone to OneDrive | 7 days locally |
| Volumes: PostgreSQL, Valkey, Portainer | tar, rclone to OneDrive | 4 weeks locally |

**Not covered by it:** MongoDB, CouchDB (Obsidian LiveSync), SeaweedFS, the AdGuard configuration, compose files and `.env` files. Stirling PDF also has an encryption key that can't be recreated.

## Ownership

The operator owns hosts, schedules, offsite copies and the restore test. The `worker` soul (data-engineer hat) checks that restored data is right.
