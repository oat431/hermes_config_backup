---
name: hardware-ops
description: "Server move, SMART/NVMe, temps, RAM, UPS, PC hardware: physical-layer checks and move checklist."
version: 2.0.0-example
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [hardware, server-move, smart, nvme, thermals, ups, windows]
    related_skills: [homelab-server-recovery, network-ops, windows-pc-ops]
---

# Hardware Ops

The layer under everything else. Covers the homelab server (Linux) and Panomete's PC (Windows). Current specs and readings live in the latest audit (`audit\server\homelab-infra-audit-*.md`, section 1 "Hardware & Base Platform"); this skill holds the procedures.

## Physical server move

### Before unplugging

- [ ] Write down what you **intentionally** stop. A stack you `compose down` before the move looks like a missing service afterwards (the AdGuard lesson from the October move).
- [ ] Confirm the last backup ran **and** the offsite sync finished.
- [ ] Note the NIC MAC address (for the DHCP reservation at the new site) in the private vault.
- [ ] If a kernel update is pending, decide: reboot into it before the move, or after recovery. Not during.
- [ ] Clean shutdown: `sudo systemctl poweroff`. Never pull power on a running database host.
- [ ] Pack: power adapter, network cable, and anything the box can't boot without.

### After plugging in

1. Power on and check the link light. No link = cable / port / switch, not software.
2. Hand off to `homelab-server-recovery` for the ordered software recovery (reachability → read-only sweep → DNS → resolvers → reboot), with `network-ops` alongside.
3. Run the health checks below and record the results in the move log.
4. List the router work for Panomete: DHCP DNS, IPv6 DNS, DHCP reservation for the MAC.

## Health checks (server, Linux)

| Check | Command | Watch for |
|---|---|---|
| NVMe health | `sudo nvme smart-log /dev/nvme0` (nvme-cli) or `sudo smartctl -a /dev/nvme0` (smartmontools) | `critical_warning` ≠ 0, `percentage_used` climbing, `media_errors` > 0 |
| Temperature | `sensors` (lm-sensors) | Sustained CPU temperature near its throttle point under normal load |
| Kernel errors | `journalctl -k -p err -b` | I/O errors, thermal throttling, NIC resets |
| Disk space | `df -h /`; `docker system df` | Over 80% used; reclaimable images and build cache |
| Memory | `free -h`; `docker stats --no-stream` | Swap in use; one container eating RAM |
| Reboot flag | `ls /var/run/reboot-required` | Pending kernel |

Install a missing tool only with Panomete's OK (`sudo apt install smartmontools nvme-cli lm-sensors`).

## Power and UPS

- No UPS means every power cut is a hard crash for the databases. When the audit still lists "No UPS", say so in each audit's open items.
- Sizing a UPS: measure or estimate the server's draw plus router and switch, aim for 10–15 minutes of runtime, and prefer a model with USB so the server can shut itself down cleanly (NUT).

## PC and laptop (Windows, PowerShell)

| Check | Command / tool | Watch for |
|---|---|---|
| Disk health | `Get-PhysicalDisk \| Get-StorageReliabilityCounter \| Select-Object DeviceId, Temperature, Wear, ReadErrorsTotal` | Wear rising, read errors |
| Crashes | Reliability Monitor (`perfmon /rel`) | Hardware errors, repeated app faults |
| Battery | `powercfg /batteryreport` | Full-charge capacity far below design capacity |
| Heat | Vendor tool or HWiNFO (official site only) | Throttling under light load → dust, fan, paste |

## Pitfalls

- **Health tools need sudo or admin.** A blank SMART result without them is not "healthy".
- **Docker build cache grows silently.** Check `docker system df` before blaming data growth.
- **A laptop used as a server runs hot when closed.** Check thermals with the lid in its normal position.

## Leave a trail

Record readings (disk %, temperatures, SMART wear) in each audit's hardware section so trends show up across audits.
