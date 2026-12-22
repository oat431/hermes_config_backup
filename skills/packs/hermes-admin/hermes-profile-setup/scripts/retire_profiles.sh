#!/usr/bin/env bash
# Retire Hermes profiles safely: preserve (.env, memories, SOUL.md) -> export -> verify -> delete.
#
# Usage: bash retire_profiles.sh <profile> [<profile> ...]     or: --all for every profile
#
# Deletes the named profiles, chats included. Only after a yes that names them.
#
# Resumable: a profile whose directory is gone is skipped; a profile whose archive is newer
# than its last chat skips the export. An older archive never counts as a backup. Re-run the same command after an interruption.
#
# Run it in the BACKGROUND and tail $HERMES_HOME/cache/scratch/retire_profiles.log -
# one export takes minutes, and a foreground call may be capped before the fleet finishes.
set -u

if [ -n "${HERMES_HOME:-}" ]; then H="$HERMES_HOME"
elif [ -n "${LOCALAPPDATA:-}" ]; then H="$LOCALAPPDATA/hermes"
else H="$HOME/.hermes"; fi
EX="$H/profile-exports"
LOG="$H/cache/scratch/retire_profiles.log"

if [ "$#" -eq 0 ]; then
  echo "Name the profiles to retire, or --all." >&2; exit 2
elif [ "$1" = "--all" ]; then
  PROFILES=$(for d in "$H"/profiles/*/; do n=$(basename "$d"); case "$n" in _*) continue;; esac; echo "$n"; done)
else
  PROFILES="$*"
fi

mkdir -p "$EX/_env" "$EX/_memories" "$EX/_souls" "$(dirname "$LOG")"

for p in $PROFILES; do
  SRC="$H/profiles/$p"
  if [ ! -d "$SRC" ]; then echo "skip $p (already gone)" >>"$LOG"; continue; fi

  # 1. preserve what the archive omits
  [ -f "$SRC/.env" ] && cp "$SRC/.env" "$EX/_env/$p.env"
  [ -d "$SRC/memories" ] && mkdir -p "$EX/_memories/$p" && cp -r "$SRC/memories/." "$EX/_memories/$p/"
  [ -f "$SRC/SOUL.md" ] && cp "$SRC/SOUL.md" "$EX/_souls/$p-SOUL.md"

  # 2. export, unless an archive newer than anything in the profile exists
  newest() { ls -1t "$EX/$p"-[0-9]*.tar.gz 2>/dev/null | head -1; }
  f=$(newest)
  if [ -z "$f" ] || [ -n "$(find "$SRC" -newer "$f" -type f -print -quit)" ]; then
    echo "--- $p export $(date +%H:%M:%S)" >>"$LOG"
    old="$f"
    hermes profile export "$p" >>"$LOG" 2>&1 || { echo "ABORT: export of $p failed" >>"$LOG"; exit 1; }
    f=$(newest)
    [ "$f" = "$old" ] && f=""
  fi

  # 3. verify the archive is readable and non-trivial BEFORE deleting anything
  if [ -z "$f" ]; then echo "ABORT: $p has no archive" >>"$LOG"; exit 1; fi
  n=$(tar -tzf "$f" 2>/dev/null | wc -l)
  if [ "$n" -lt 10 ]; then echo "ABORT: $p archive unreadable ($f)" >>"$LOG"; exit 1; fi
  echo "$p -> $(basename "$f") ${n} entries" >>"$LOG"

  # 4. delete via the CLI (removes the ~/.local/bin/<name>.bat alias too)
  if hermes profile delete "$p" -y >>"$LOG" 2>&1; then
    echo "  deleted $p" >>"$LOG"
  else
    # Windows: [WinError 32] .mcp-discovery.lock held by the gateway - retry the same command.
    echo "  delete FAILED for $p - retry: hermes profile delete $p -y" >>"$LOG"
  fi
done

echo "DONE $(date +%H:%M:%S)" >>"$LOG"
