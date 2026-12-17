#!/bin/bash
# gen_cycle_cmds.sh - regenerate /tmp/l16cycle.cmds for the L16 campaign.
#
# The cycle cmdfile embeds the base64 payload of the FINAL grinder source
# (tools/vx/l16/grind/g16.c) and must be regenerated after any source
# change. The 2026-12-10 dry run proved two transport constraints:
#   1. base64 lines MUST go as @line chunks (each terminated by \r):
#      @literal chunks concatenate into ONE shell line and corrupt the file.
#   2. the @waitlong gate token must be a string that appears ONLY in real
#      win output ('WON!'): round 1's marker (GRIND-PW-DONE) and the
#      round-2 'WINNER=' both appear in the TYPED watcher echo - the gate
#      fires instantly on the typed line (false positive).
# Verify the on-box md5 against the local source md5 in the first cycle of
# every campaign relaunch.
set -eu

SRC="$(dirname "$0")/../grind/g16.c"
OUT="${1:-/tmp/l16cycle.cmds}"

[ -f "$SRC" ] || { echo "missing $SRC" >&2; exit 1; }

MD5=$(md5sum "$SRC" | cut -d' ' -f1)
# FAST RESTORE (2026-12-17): the 58-chunk prompt-synced restore cost ~150s of
# each cycle (each @line drains 0.6s idle + remote round-trip); under the
# 3-5 min cut regime that was most of the session. Two @line chunks of ~3.3k
# base64 chars each fit under the remote pty canonical line limit (4096) and
# arm the grinders in ~12s (measured cycle 5: 02:57:41 -> 02:57:53).
B64=$(base64 -w 0 "$SRC")
C1="${B64:0:3300}"
C2="${B64:3300}"

{
  echo "#cmd l16 campaign cycle - ops launch (base64 restore via @line chunks, no vim; the RECORDED cast shows full vim development per Rule 1)"
  echo "#cmd source md5: $MD5"
  echo "@line cd /run/user/5016"
  echo "@line rm -rf b64 g16.c g16x gx*.log WIN.txt WIN.flag watch16.log"
  echo "@line mkdir -p b64"
  echo "@line echo '$C1' >> b64/g.b64"
  echo "@line echo '$C2' >> b64/g.b64"
  echo "@line base64 -d b64/g.b64 > g16.c && wc -c g16.c && md5sum g16.c"
  echo "@line TMPDIR=/run/user/5016 gcc -O2 -o g16x g16.c -lpthread && echo BUILD-OK"
  echo "@line for i in 1 2 3 4; do (./g16x > gx\$i.log 2>&1 &) ; done; sleep 2; pgrep -c g16x"
  echo "@line (setsid sh -c 'while pgrep -x g16x >/dev/null; do for l in /run/user/5016/gx*.log; do if grep -q \"^\\[.*WON\" \"\$l\" 2>/dev/null; then echo WINNER=\$l; cat \"\$l\"; echo GRIND-PW-DONE; exit 0; fi; done; sleep 60; done; echo NO-WIN-CYCLE' 2>&1 &) ; echo WATCHER-ARMED"
  echo "@waitlong 3300 WON! -"
  echo "@line pkill -x g16x; sleep 1; pgrep -c g16x; echo CYCLE-TEARDOWN"
} > "$OUT"

echo "wrote $OUT ($(wc -l < "$OUT") lines; source md5 $MD5)"
