---
name: hardware-ops
description: "Use when it's hardware: disk health, heat, RAM, UPS, moving the server, or choosing PC and laptop parts."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [hardware, smart, nvme, thermals, ups, server-move]
    related_skills: [homelab-server-recovery, network-ops, windows-pc-ops]
---

# Hardware Ops

The layer under everything else, for the homelab server (Linux) and the PC (Windows). Specs and last readings are in `AGENT_KB_ROOT/operator/facts/`; this skill holds the procedures.

## Moving the server

**Before unplugging**

- [ ] Write down every stack you stop **on purpose**. A stack taken down before a move looks like a lost service afterwards; that happened to AdGuard in October 2026.
- [ ] Confirm the last backup ran **and** reached offsite storage.
- [ ] Note the network card's MAC address, for the DHCP reservation at the new place.
- [ ] Kernel update pending? Reboot into it before the move or after recovery, not in between.
- [ ] Shut down cleanly: `sudo systemctl poweroff`. Never pull power on a running database host.
- [ ] Pack the power adapter, the network cable, and anything the box needs to boot.

**After plugging in**

1. Check the link light. No light means cable, port or switch, not software.
2. Continue with `homelab-server-recovery` and `network-ops`.
3. Run the health checks below and put the readings in the move log.
4. List the router work for Panomete: DHCP DNS, IPv6 DNS, DHCP reservation.

## Health checks: server (Linux)

| Check | Command | Watch for |
|---|---|---|
| Disk health | `sudo smartctl -a /dev/nvme0` or `sudo nvme smart-log /dev/nvme0` | `critical_warning` not 0, `media_errors` above 0, `percentage_used` climbing |
| Temperature | `sensors` | Sustained CPU temperature near its throttle point under normal load |
| Kernel errors | `sudo journalctl -k -p err -b` | I/O errors, thermal throttling, network card resets |
| Disk space | `df -h /`; `docker system df` | Over 80% used; large reclaimable images or build cache |
| Memory | `free -h`; `docker stats --no-stream` | Swap in use; one container taking most of the RAM |
| Pending reboot | `ls /var/run/reboot-required` | File exists |

Missing a tool? `sudo apt install smartmontools nvme-cli lm-sensors`, after Panomete agrees.

## Health checks: PC (PowerShell)

| Check | Command or tool | Watch for |
|---|---|---|
| Disk health | `Get-PhysicalDisk` | Health not `Healthy` |
| Wear and temperature | `Get-PhysicalDisk \| Get-StorageReliabilityCounter` (elevated) | Rising wear, read errors. Some NVMe drives return blanks: record that as a gap |
| Hardware errors | Reliability Monitor (`perfmon /rel`) | WHEA errors, repeated faults |
| Battery | `powercfg /batteryreport` | Full charge far below design capacity |
| Heat | The vendor's tool, or HWiNFO from its official site | Throttling under light load |

## Power

- Without a UPS every power cut is a hard crash for the databases. While there isn't one, keep it in the open items of each audit.
- To size one: measure the draw of server, router and switch, aim for 10 to 15 minutes, and pick a model with USB so the server can shut itself down (NUT).

## Buying and upgrading

1. Start from the job: what it must do, for how long, on what budget.
2. Check compatibility before naming a part: socket, RAM type and maximum, M.2 slot type (NVMe or SATA), power supply, and whether a laptop can be upgraded at all.
3. Offer two or three options with the trade-off of each.
4. Prices change. Look up the current Thai retail price, or say plainly that you haven't.

## Pitfalls

- **A blank SMART result is not "healthy".** The tool usually needs `sudo` or an elevated shell.
- **Build cache grows quietly.** Check `docker system df` before blaming data.
- **A laptop used as a server runs hotter closed.** Measure with the lid the way it normally sits.
