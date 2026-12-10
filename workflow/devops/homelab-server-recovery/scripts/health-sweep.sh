#!/usr/bin/env bash
# Read-only homelab health sweep. Never changes state.
# Usage: ssh -o BatchMode=yes flowero@<host> 'bash -s' < scripts/health-sweep.sh
set -u

HOST_LABEL=$(hostname)
echo "=== SYSTEM ($HOST_LABEL) ==="
uptime -p
uname -r
if [ -f /var/run/reboot-required ]; then cat /var/run/reboot-required; else echo "reboot flag: clear"; fi

 echo "=== NETWORK ==="
ip -4 addr show | grep 'inet ' | grep -v 127.0.0.1
ip route | grep default
cat /etc/resolv.conf | grep -vE '^#' | sed '/^$/d'

 echo "=== CONNECTIVITY ==="
ping -c1 -W2 1.1.1.1 >/dev/null 2>&1 && echo "ICMP 1.1.1.1: OK" || echo "ICMP 1.1.1.1: FAIL"
getent hosts example.com >/dev/null 2>&1 && echo "host DNS: OK" || echo "host DNS: FAIL"

 echo "=== TAILSCALE ==="
tailscale status 2>&1 | head -4
tailscale debug prefs 2>/dev/null | grep -i corpDNS || echo "CorpDNS: unknown"

 echo "=== SYSTEMD UNITS ==="
for s in docker nginx cloudflared tailscaled fail2ban; do
  printf '%-12s %s/%s\n' "$s" "$(systemctl is-enabled $s 2>&1)" "$(systemctl is-active $s 2>&1)"
done
sudo -n nginx -t 2>&1 | tail -1
echo "nginx sites: $(ls /etc/nginx/sites-enabled 2>/dev/null | wc -l)"

 echo "=== DOCKER ==="
echo "running: $(docker ps -q | wc -l)"
docker ps --format '{{.Names}}|{{.Status}}' | grep -iE 'unhealthy|restarting' || echo "no unhealthy/restarting"
docker ps -q | xargs -r -n1 docker inspect -f '{{.HostConfig.RestartPolicy.Name}}' | sort | uniq -c

 echo "=== ADGUARD / :53 ==="
docker ps -a --format '{{.Names}}|{{.Status}}' | grep -i adguard || echo "NO adguard container"
sudo -n ss -ulpn 2>/dev/null | grep ':53 ' || echo "nothing listening on :53"
dig +short +time=2 @127.0.0.1 example.com 2>&1 | head -1

 echo "=== RESOURCES ==="
df -h / | tail -1
free -h | grep Mem

 echo "=== UFW ==="
sudo -n ufw status 2>&1 | head -10
