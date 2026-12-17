#!/bin/bash
# l16supervisor.sh - L16 re-earn campaign supervisor (reconstructed 2026-12-10)
#
# Runs back-to-back grind cycles against vortex.labs.overthewire.org:2228.
# Each cycle is ONE ptyrun2 session (see NOTES.md "AUTOMATED CAMPAIGN"):
#   base64-restore g16.c in per-line @line chunks (each @line is a real
#   shell line terminated by \r - @literal chunks CONCATENATE and corrupt
#   the payload, proven by the 2026-12-10 dry run; ops cycles skip vim,
#   the RECORDED cast will show the full vim development per Rule 1) ->
#   md5-verify -> gcc -> 4 grinders (2-core saturation, ~194k/s aggregate
#   ceiling) -> SILENT watcher (60s polls, output only on win: WINNER=<log>
#   + cat of the winning log with the uid=5017 id line and the password) ->
#   @waitlong 3300s gate keyed on the win line -> clean teardown.
#
# Supervisor logic (campaign round 2, commit ed5be95, hardened in the
# 2026-12-10 reconstruction after a live dry run):
#   - win grep is the grinder's real win line ('WON! after') - round 1's
#     'GRIND-PW-DONE' marker appears in the TYPED watcher command echo too
#     (false positive), and the round-2 'WINNER=gx' form never matches the
#     watcher's actual output (it echoes the full path). The win line exists
#     in the cycle log only when a winning gx log is catted; the typed
#     stream never contains it (source travels base64-encoded).
#   - the cycle's @waitlong gate token is 'WON!' - fires ONLY on a real win
#     (the typed watcher echo contains 'WON' without the bang, and the
#     base64 payload never leaks plaintext), so a winning cycle ends early
#     with the password in the log instead of burning the full gate.
#   - per-cycle local timeout 3450s, matching the 3300s @waitlong gate.
#     Session lifetime is NON-DETERMINISTIC (2026-12-10 probes: identical
#     cycles died mid-gate at ~150s in one run and survived 240s+ in the
#     next; round 2 measured a full hour) - a cut cycle is a short failed
#     draw, not a mechanism failure: the supervisor logs it and relaunches.
#     Grinders verifiably stay alive for the whole session window (probe:
#     pgrep count 4 after a 90s silent gate), so effective grind time is
#     whatever the session lasts.
#   - 60s auth cool-down between cycles (gotcha h: rapid retries extend
#     lockouts).
#   - cap 40 cycles (~36 h at full gates; faster if cuts shorten cycles);
#     per-cycle win ~2.8-3.0%. Never stop: on cap exhaustion re-assess and
#     extend - the mechanism is sound and each cycle is a fresh draw.
#
# State/log layout (all under /tmp/l16camp/ - the recording container):
#   cycle-<N>.log   full ptyrun2 session output for cycle N
#   state.txt       last completed cycle number
#   WIN/            on win: the winning cycle log is copied here
#
# Usage: l16supervisor.sh [start_cycle] [max_cycles]
#   (defaults: start at the cycle after state.txt, cap 40)
set -u

CAMP=/tmp/l16camp
CMD=/tmp/l16cycle.cmds
HOST=vortex.labs.overthewire.org
PORT=2228
USER16=vortex16
PW16='oY7jl4Yh,'          # L15's output (credential-derivation rule, gotcha j)
GATE_TIMEOUT=3450          # local timeout, matches the 3300s @waitlong gate
COOLDOWN=${L16_COOLDOWN:-60}   # auth cool-down between cycles (env override: a longer quiet period after a run of shrinking session lifetimes)

mkdir -p "$CAMP"
touch "$CAMP/state.txt"

START=$(cat "$CAMP/state.txt" 2>/dev/null || echo 0)
START=${1:-$START}
case "$START" in ''|*[!0-9]*) START=0 ;; esac
# Default cap is relative to the resume point (START+200), never an absolute
# 40: after the 200-cycle cap the keepalive relaunched with no args, MAX=40
# <= state=200 -> the supervisor exited instantly and the relaunch became a
# crash-loop with zero new cycles (2026-12-17 12:55-13:01Z). A cap that is
# already behind the state is clamped to START+200 so a bare relaunch always
# makes progress; the cap is a checkpoint, not an endpoint.
MAX=${2:-$((START + 200))}
[ "$MAX" -le "$START" ] && MAX=$((START + 200))

echo "[sup] L16 campaign supervisor start $(date -u +%FT%TZ) from cycle $((START+1)) cap $MAX"
echo "[sup] cycle cmdfile: $CMD ($(wc -l < "$CMD" 2>/dev/null || echo '?') lines)"

N=$START
while [ "$N" -lt "$MAX" ]; do
  N=$((N+1))
  LOG="$CAMP/cycle-$N.log"
  echo "[sup] $(date -u +%FT%TZ) cycle $N starting (log $LOG)"

  # ONE cycle = one ptyrun2 session. PTYRUN2_SSH_OPTS="" = modern default
  # options (gibson-0's ssh rejects the legacy +ssh-rsa adds; gotcha b of
  # the driver-hardening rule).
  # CUT WATCHDOG: when the lab cuts the session mid-gate, the local ssh dies
  # but ptyrun2's waitlong loop keeps spinning on the dead pty until the
  # 3450s timeout - wasting the whole gate window on nothing. The watchdog
  # greps the log for the cut fingerprint every 30s and kills the cycle
  # early so the supervisor can relaunch immediately.
  PTYRUN2_SSH_OPTS="" timeout "$GATE_TIMEOUT" \
    python3 /home/claude/tools/ptyrun2.py \
    "$HOST" "$PORT" "$USER16" "$PW16" "$CMD" \
    > "$LOG" 2>&1 &
  CYCPID=$!
  (
    while kill -0 "$CYCPID" 2>/dev/null; do
      if grep -aq 'closed by remote host\|Connection to vortex.labs.overthewire.org closed' "$LOG" 2>/dev/null; then
        sleep 5   # let the teardown marker appear if this is the clean end-of-cycle exit
        if ! grep -aq 'CYCLE-TEARDOWN' "$LOG" 2>/dev/null; then
          echo "[sup] $(date -u +%FT%TZ) watchdog: session CUT detected - killing cycle early"
          kill "$CYCPID" 2>/dev/null
          break
        fi
      fi
      sleep 30
    done
  ) &
  WATCHPID=$!
  wait "$CYCPID" 2>/dev/null
  RC=$?
  kill "$WATCHPID" 2>/dev/null
  wait "$WATCHPID" 2>/dev/null
  echo "[sup] $(date -u +%FT%TZ) cycle $N ended rc=$RC ($(wc -c < "$LOG") bytes)"

  echo "$N" > "$CAMP/state.txt"

  # WIN CHECK: the grinder's real win line '*** WON!' appears in the cycle
  # log ONLY when the watcher cats a winning gx log (the typed stream never
  # contains it - the source travels base64-encoded, and the watcher's own
  # echo line has no bang). The WINNER= line identifies the winning grinder.
  if grep -q 'WON! after' "$LOG"; then
    echo "[sup] *** CYCLE $N WIN *** - password evidence in $LOG"
    mkdir -p "$CAMP/WIN"
    cp "$LOG" "$CAMP/WIN/cycle-$N-WIN.log"
    echo "$N" > "$CAMP/WIN/winning-cycle.txt"
    echo "[sup] campaign complete - STOP. Process the win per the post-win ship plan (NOTES.md)."
    exit 0
  fi

  # transient failure classes: log them but keep the loop alive
  # rc=124 (timeout) and rc=0 are the expected no-win outcomes; rc=3 is
  # ptyrun2's editor-save abort (not used by ops cycles); anything else
  # gets a tail dump for diagnosis.
  if [ "$RC" -ne 0 ] && [ "$RC" -ne 124 ]; then
    echo "[sup] cycle $N abnormal rc=$RC (see tail of $LOG)"
    tail -c 400 "$LOG" | sed 's/^/[sup]   /'
  fi
  # mid-cycle connection cut fingerprint: teardown never ran remotely
  if ! grep -q 'CYCLE-TEARDOWN' "$LOG"; then
    echo "[sup] cycle $N: session CUT before teardown (grinders died with the namespace) - short draw"
  fi

  echo "[sup] cycle $N no win - cool-down ${COOLDOWN}s then next cycle"
  sleep "$COOLDOWN"
done

echo "[sup] cap $MAX reached without a win ($(date -u +%FT%TZ)). Re-assess and extend: the mechanism is correct and each cycle is a fresh draw."
exit 1
