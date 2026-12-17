#!/bin/bash
# l16keepalive.sh - L16 campaign keepalive (repo copy of the live /tmp version).
# Keeps the supervisor alive past its cycle cap: relaunches from state.txt with
# an explicit cap (START+200) and L16_COOLDOWN (default 20s - the 200-cycle A/B
# showed the cut regime is cooldown-independent, so 20s raises the duty cycle
# ~54% -> ~70%). Guards against the 2026-12-17 12:55Z crash-loop (a bare
# relaunch used the supervisor's old default cap 40 <= state 200 -> instant
# exit, zero new cycles): warns and backs off if a relaunch makes no progress.
# Stops itself the moment a WIN lands in any cycle log.
#
# Usage: nohup bash tools/vx/l16/campaign/l16keepalive.sh >> /tmp/l16camp/ka.log 2>&1 &
LOCK=/tmp/l16ka.lock
cd /workspace
while true; do
  if grep -aq 'WON! after' /tmp/l16camp/cycle-*.log 2>/dev/null; then echo "[ka] WIN detected"; exit 0; fi
  if ! pgrep -f l16supervisor.sh >/dev/null; then
    if mkdir "$LOCK" 2>/dev/null; then
      ST=$(cat /tmp/l16camp/state.txt 2>/dev/null || echo 0)
      case "$ST" in ''|*[!0-9]*) ST=0 ;; esac
      CAP=$((ST + 200))
      echo "[ka] $(date -u +%FT%TZ) supervisor not running (state=$ST) - relaunching cap $CAP"
      L16_COOLDOWN=${L16_COOLDOWN:-20} nohup bash tools/vx/l16/campaign/l16supervisor.sh "$ST" "$CAP" >> /tmp/l16camp/sup2.log 2>&1 &
      sleep 10
      ST2=$(cat /tmp/l16camp/state.txt 2>/dev/null || echo 0)
      if [ "$ST2" = "$ST" ]; then
        echo "[ka] $(date -u +%FT%TZ) WARNING: relaunch made no progress (state still $ST) - backing off 60s"
        sleep 60
      fi
      rmdir "$LOCK" 2>/dev/null
    fi
  fi
  sleep 30
done
