#!/bin/bash
# l16keepalive.sh - L16 campaign keepalive (repo copy of the live /tmp version,
# reconstructed 2026-12-17 from the running container so the campaign survives a
# container wipe: every moving part - supervisor, cmdfile generator, keepalive,
# win watcher - now lives in version control).
#
# Keeps the supervisor alive past its cycle cap: relaunches it from state.txt
# when it is gone, and stops itself the moment a WIN lands in any cycle log.
# Run detached (nohup/setsid) from the repo root inside the container.
#
# Usage: nohup bash tools/vx/l16/campaign/l16keepalive.sh >> /tmp/l16camp/ka.log 2>&1 &
LOCK=/tmp/l16ka.lock
cd /workspace
while true; do
  if grep -aq 'WON! after' /tmp/l16camp/cycle-*.log 2>/dev/null; then echo "WIN detected"; exit 0; fi
  if ! pgrep -f l16supervisor.sh >/dev/null; then
    if mkdir "$LOCK" 2>/dev/null; then
      echo "[ka] $(date -u +%FT%TZ) supervisor not running - relaunching"
      nohup bash tools/vx/l16/campaign/l16supervisor.sh >> /tmp/l16camp/sup2.log 2>&1 &
      sleep 10; rmdir "$LOCK" 2>/dev/null
    fi
  fi
  sleep 30
done