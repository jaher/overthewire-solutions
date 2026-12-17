#!/bin/bash
# l16watch.sh - L16 campaign win watcher (repo copy of the live /tmp/l16watch2.sh,
# reconstructed 2026-12-17 from the running container).
#
# Blocks until either (a) win evidence appears in any cycle log or WIN/ log, or
# (b) both the supervisor and the relaunch helper have exited (campaign dead).
# Exit 0 = WIN; exit 1 = BOTH-EXITED (no win, loop gone - needs a nudge/restart).
# Run detached so the agent/session can poll it.
#
# Usage: nohup bash tools/vx/l16/campaign/l16watch.sh > /tmp/l16camp/watch.out 2>&1 &
while true; do
  for f in /tmp/l16camp/cycle-*.log /tmp/l16camp/WIN/*.log; do
    [ -f "$f" ] || continue
    if grep -aq 'WON! after' "$f"; then
      echo "WIN: $f $(date -u +%FT%TZ)"; exit 0
    fi
  done
  if ! pgrep -f l16relaunch.sh >/dev/null && ! pgrep -f l16supervisor.sh >/dev/null; then
    echo "BOTH-EXITED $(date -u +%FT%TZ)"; exit 1
  fi
  sleep 20
done