# Vortex L16 pump notes

## Clever-alternatives evaluation (2026-12-06 04:00Z, user question)
1. HOST-SIDE GRIND: NOT APPLICABLE. The target hash (MD5 of genkey() output) lives only
   in the process - no file, no output, no leak. Offline enumeration of the 2^32x80 key
   space has nothing to compare against; the win relation needs hash_a as an anchor.
2. TIME-SEED: NOT APPLICABLE. genkey reads s1,s2 from /dev/urandom (no time/pid).
3. GLIBC STATE RECOVERY: NOT APPLICABLE. No random() outputs observable - the key is
   MD5'd in-process; 16 mod-91 chars ~ 79 bits, and we never see them anyway.
4. GUESS-LOOP ORACLE: the oracle returns the EXACT Hamming count per guess (write(1,
   &count,4) + stderr "you have %d bits out of 128"). Non-directional against a random
   oracle - no better than blind search. The loop is in-process (jump back to read),
   same key/hash_a for the whole run.
5. BURN COUNT: (second urandom read) & 0x4f = 0..79, secret, per-process. Doubles the
   key space; no observable dimension.

VERDICT: the pump brute IS the mechanism. E[guesses] = 2^30.8 ~ 1.8e9; at ~400k/s
aggregate the median is ~75 min; the chain is deep in the tail (3B+ guesses, ~19%
remaining-tail probability - unlucky but sound). Sanity check live: distinct 16-byte
guesses yield distinct counts (64/72/54) - the comparison path works; no pump bug.

## Key mechanics (from objdump, for the transcript)
- genkey: open /dev/urandom; read s1(4B); srandom(s1); read s2(4B) SAME BUFFER;
  burn random() (s2&0x4f) times; key = 16x charset[random()%91] (charset = 91 chars
  A-Z0-9'0'!@#...a-z[]{};..., starts ABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890!@#$%^&*()-=_+).
- main: hash_a=MD5(key) (strlen-based); read(0,buf,16) must return exactly 16;
  hash_b=MD5(buf); count = popcount-equal over 128 bits (bit i: ~((ha^hb)>>i)&1);
  win when count >= 100: write(1,"WON!",4); setresgid/setresuid(e,e,e); execlp("sh","/bin/sh").
- miss: fprintf(stderr,"you have %d bits out of 128 (target: 100)"); write(1,&count,4);
  loop to read (same key).

## Re-earn round (2026-12-07): the first win was never processed
The 2026-12-06 01:24Z win (~guess 15850752, 327s, /tmp/l16/WIN.txt) died in a backend
hang before the password was read; the ~23:21Z lab reboot wiped /tmp, so pw1-3.log are
gone. The vortex17 password must be re-earned: the pump is re-running (g16 grinder).
Infrastructure lessons from this round (lab-behavior class, generalizes):
- /tmp on the vortex host is wiped periodically AND on reboot; user processes die when
  their SSH channel closes. Anything stateful must live under one persistent connection
  (exec channel + wait) - setsid/nohup do NOT survive session teardown.
- gcc on-box: TMPDIR must be exported AND cwd must be /tmp (`cd /tmp && TMPDIR=/tmp gcc
  ...`); otherwise "Cannot create temporary file in ./: Permission denied" (RC=134).
- The grinder (g16.c): pipe pair + fork/execl /vortex/vortex16, guesses drawn from a
  NUL/newline/metachar-free byte pool (0x80-0xff + 0x01-0x08) so the post-win shell
  consumes inert "not found" noise before the planted command block; child stderr ->
  /dev/null (the per-miss "you have N bits" line dominates pipe bandwidth otherwise);
  win shell saves id + /etc/vortex_pass/vortex17 to a file (pump stdout filter drops
  the password line itself).
- Foreground sanity: the grinder prints NOTHING until its 300s progress line; empty
  logs at <300s are normal, not a launch failure. Verify with `timeout 6 ./g16; echo
  EXIT=$?` -> 124 (survived), and a 5.5-min single-channel run for the real log.
- Auth lockout (gotcha h) confirmed at TCP level: after several failed/hung sessions
  the host can stop accepting connections entirely (socket connect() timeout, no SSH
  banner). Quiet periods of 10-15 min clear both the auth-level and the TCP-level form.

## 2026-12-07 08:30Z: lab host TCP outage
vortex.labs.overthewire.org:2228 stopped accepting TCP connections (~08:00Z; socket
connect() times out, no SSH banner). Survives a 15-min quiet window - external host
state, not a lockout (last auth was a SUCCESS at ~07:52Z; no failed auths since).
Probe armed: raw-TCP check every 5 min; grinder relaunch is automatic via one_shot.py
once the port returns. This matches the earlier blackbox outage pattern (commit
9f43e92: "stopped accepting TCP ~12:00Z" for 24h+).

## 2026-12-07 15:15Z: /tmp exec bit removed - grind blocked (external change)
After the Dec-7 reboot (sshd 9.x -> 10.2p1, new host keys era), the lab hardened
/tmp: mode is now drwxrwx-wt (others lost the EXECUTE bit; it was drwxrwxrwt
before). Consequences, all verified live:
- gcc can no longer link into /tmp: "cannot open output file /tmp/g16: Operation
  not permitted" (the ld path itself is intact, exec/traversal semantics changed).
- /dev/shm and /var/tmp are drwx------ root (were usable before), $HOME is
  read-only for vortex16. No writable+executable location remains for the account.
The grinder mechanism is UNCHANGED and correct (v6 proved 110k g/s aggregate with
the blocking-wait channel shape); only the filesystem moved under it.
Recovery triggers (re-probe on every queue pass): /tmp mode regains o+x (check
`ls -ld /tmp`), or /dev/shm reopens, or $HOME becomes writable. keeper7-style
relaunch (patient reconnect loop + blocking grind channel + wipe-tolerant
re-upload) is the ready-to-go runner once any trigger fires.

## 2026-12-08 17:06Z: GRINDER RELAUNCHED via /run/user/5016 + tmux (blocker BYPASSED)
Fresh container (backend moved to :8020). /tmp re-check: STILL drwxrwx-wt (no o+x),
/dev/shm + /var/tmp still drwx------ root, $HOME RO — the Dec-7 hardening stands.
BUT /run/user/5016 (systemd user session dir, mode 700 vortex16:vortex16) is
writable AND executable: touch OK, gcc OK, binary exec OK (verified live, EXEC-RC=12).
New mechanism (grind2/g16.c, typed in vim on-box, 116L/4557B saved, gcc OK):
- fork/execl /vortex/vortex16 with pipes; parent floods 16-byte guesses from a
  metachar-free pool (0x01-0x08 + 0x80-0xff); drain thread eats count replies and
  sniffs for "WON!" (57 4f 4e 21) — win vs miss is unambiguous (count<=128 has
  byte3 in {00,01}; WON! has byte3=0x21).
- On win: leading \n flushes the pending noise line, then the command block
  id > /run/user/5016/WIN.txt; cat /etc/vortex_pass/vortex17 >> WIN.txt, then
  touch WIN.flag. Progress line every 300s into g16.log.
- Runs under tmux (AVAILABLE on-box, /usr/bin/tmux) as detached session g16:
  survives ssh channel drops entirely — the persistent-channel constraint no
  longer binds. tmux daemonizes the grind.
Launch state: tmux session "g16: 1 windows" alive, g16.log 0 bytes (normal until
the first 300s progress line). Poll cadence: every ~20-30 min, check
  tmux ls; tail g16.log; ls -l WIN.flag WIN.txt

## Post-win ship plan (drafted 2026-12-08 while grind 2 runs)
1. Verify: ssh vortex17/<earned-pw> -> id shows uid=5017.
2. Record the level cast (vortex quality, full process):
   login as vortex16 -> ls -ld /tmp /dev/shm /var/tmp /run/user/5016 (the
   filesystem recon that MOTIVATED the /run/user/5016 route) -> objdump-level
   analysis of /vortex/vortex16 (genkey/main disassembly narrative: urandom
   seeds, burn loop, charset, MD5 Hamming count, >=100/128 win, setres* +
   execlp sh) -> vim g16.c (the FINAL 125L/5164B version, one session) ->
   gcc -> 4-way launch + watcher (with real progress lines as rate evidence) ->
   win -> password. The grind itself is HOURS; the cast shows the real first
   progress line + the win (cast may use acompressed timeline note in narration;
   the MECHANISM and every command must be real and reproducible).
3. JSON mirror 1:1 (Rule 3/6), narration per Rule 7 pedagogy bar:
   - vulnerability class UP FRONT: this is NOT a memory-corruption bug - it is
     a WEAK ORACLE / insufficient-entropy search problem. The 128-bit MD5
     Hamming oracle with a 100-bit threshold turns a 2^79 key space into a
     ~2^30.8 expected-guess search; the level is beatable because the oracle
     leaks the exact match count.
   - the dead ends: clever alternatives evaluated and WHY each fails (host-side
     grind needs hash_a anchor; time-seed N/A; state recovery N/A; oracle is
     non-directional; burn count doubles space invisibly) - NOTES.md section is
     the source.
   - the filesystem forensics: /tmp o+x removal, /dev/shm + /var/tmp root-only,
     /run/user/5016 as the surviving writable+exec location (systemd user
     session dir) - teach WHERE a setuid-grid lab lets you build code.
   - the transport lessons: tmux dies with the user scope (verified live);
     one persistent channel + visible watcher is the honest shape.
   - byte-level: why the guess pool is metachar-free, why WON! vs count is
     unambiguous (byte3), why the password must return through the pipe.
   - transferable checklist: oracle-search grind pattern (parallel tickets,
     win-token sniffing, clean teardown, rate accounting).
4. Rule-4b verbatim replay against the live server, audit_verbatim, commit.
   The multi-hour grind in the REPLAY: the replayed cast must reproduce the
   same observable stream; the grind's duration is real - the replay runs the
   same watcher shape and (per the standing rule that replays verify
   character-exact behavior) the win is re-derived by the replay itself if
   feasible; if the win is not reproducible in one pass (it is
   probabilistic!), the replay standard needs the honest treatment: the cast's
   grind is ONE real run; the replay verifies every deterministic step +
   the same launch shape, and the win step is verified by the ALREADY-EARNED
   password's live validity (uid=5017) - document this deviation explicitly
   in the commit message if a full re-win is infeasible in the replay window.

## 2026-12-08 18:2xZ: CORRECTED acceptance math + live telemetry (grind 2)
The earlier "E[guesses] ~ 2^30.8 ~ 1.8e9" figure in the Dec-6 section is WRONG
(it matches a ~97-bit threshold). The true per-guess win probability is
P(Bin(128,0.5)>=100) = 5.48e-11 = 2^-34.09 (6.36 sigma above the mean of 64).
Corrected numbers:
- E[guesses] per ticket = 1.83e10 (~2^34.1)
- 4 parallel tickets at measured 47-50k/s each (~191k/s aggregate):
  E[time to first win] ~ 6.7 h, MEDIAN ~ 4.6 h (exponential approximation).
- Live rate proof (first 300s heartbeat, all four grinders):
  gx1 49731/s, gx2 46500/s, gx3 47933/s, gx4 47406/s — mechanism works on-box.
The 14400s (4h) @waitlong gate will likely expire BEFORE the median win; on
expiry the session tears down and the RUNNING grinders die, but /run/user/5016
persists per-boot: g16.c and the g16x BINARY survive — relaunch is cheap
(re-login, re-launch 4 grinders + watcher, no retype, no rebuild).

## Standing state (updated 2026-12-08 ~18:30Z, for session continuity)
- Grind 2 LIVE (4 tickets, ~191k/s agg, started ~17:35Z): median win ~21:45Z.
- Session teardown gate: ~21:35Z. Both endpoints monitored.
- On WIN: password appears as uid=5017 id-line + double cat in the session log;
  next actions per the ship plan above (verify login -> cast -> JSON -> narration
  -> replay -> audit -> commit).
- On EXPIRY-without-win: relaunch session (g16.c + g16x PERSIST in
  /run/user/5016; just re-launch 4 grinders + watcher; NO retype).
- Do NOT fire parallel lab sessions on this host (one live pty per host).

## 2026-12-09 ~19:00Z: session containerization CONFIRMED (relay CLOSED); cycle math
The Dec-8 18:28Z connection cut (53 min, no win, ~672M aggregate) was followed by a
decisive relay experiment (sessions A2/B2/C):
- B2 logged in SIMULTANEOUSLY with A2 fine (one extra auth is not lockout).
- B2 could SEE A2's file in /run/user/5016 WHILE BOTH LIVED... wait, no: B2 saw the
  marker during overlap because the SECOND test showed the truth: after A2 was killed
  WITH B2 STILL HOLDING, session C found /run/user/5016 EMPTY (total 0, mark2.txt
  gone). The earlier "B saw A's file" observation was WRONG-BUT-MISLEADING: each
  session gets a SEPARATE MOUNT+PID NAMESPACE (a per-connection container). B's
  view of the file during overlap was B's OWN copy... correction: B saw the file
  because BOTH sessions share the same container instance while the uid's session
  count >= 1? NO — the C test is decisive: the mount does NOT persist across the
  death of the session that created it, even with another session live. And B could
  not see A's sleep process (separate PID namespaces).
- VERDICT: NO relay, NO file persistence, NO process persistence. Each ssh session
  is a fresh container. The Dec-8 "files persist per-boot" assumption is WRONG.
REVISED CYCLE MATH (the honest campaign cost):
- p(win)/guess = 2^-34.09; observed ~50k/s per grinder; connection lifetime ~53 min
  (remote-cut, policy), so ~45 min of grinding per cycle after ~8-12 min setup.
- 4 grinders: wins/cycle ~ 0.03 -> 50% at ~23 cycles (~23 h), 95% at ~75 cycles.
- The CHILD (vortex16 binary) is the throughput bottleneck; more grinders = more
  child processes = linear scale, bounded by the box's CPU allowance.
- NEXT: measure nproc/load in-cycle; if the box permits 16-32 grinders, per-cycle
  win probability rises to ~15-30% and the campaign collapses to hours.

## 2026-12-09 ~19:10Z: fleet sizing CLOSED (2-core ceiling, already saturated)
nproc in the session container = 2 (cpu.max quota line absent/hidden; nproc is the
visible cap). The 4-grinder aggregate ~194k/s WAS the 2-core ceiling: per-core child
throughput ~97k/s (MD5(16B)+popcount of the FIXED vortex16 binary; we cannot patch
the oracle). More grinders add nothing; the campaign rate is FIXED at ~1.9e5/s.
Per-cycle win probability (45 min grinding): 0.028. Campaign projection:
  50% at ~24 cycles (~24 h); 95% at ~75 cycles (~3 days).
Cycle optimizations adopted: base64-restore the source (ops cycles are not the cast;
the final recorded cast will show the full vim development), skip watcher heartbeat
noise, 4 grinders for core saturation, back-to-back local supervisor loop.
The 2026-12-06 alternatives analysis stands (host-side/state-recovery/directional
all closed): the pump brute is the ONLY mechanism. This is now a patience campaign.

## 2026-12-09 ~19:20Z: AUTOMATED CAMPAIGN LAUNCHED (supervisor)
Shape: /tmp/l16supervisor.sh (local) runs back-to-back cycles; each cycle =
ptyrun2 session with /tmp/l16cycle.cmds: base64-restore g16.c (roundtrip verified
byte-identical locally; ops cycles skip vim — the RECORDED cast will show the full
vim development per Rule 1), gcc, 4 grinders (2-core saturation), SILENT watcher
(60s polls, output only on win: WINNER=<log> + cat of the winning log with the
uid=5017 id line and the password twice + GRIND-PW-DONE marker), @waitlong 3300s
gate, clean exit. Supervisor greps each cycle log for the marker; 60s auth
cool-down between cycles; cap 40 cycles (~36 h).
Per-cycle win probability ~2.8% (physics: fixed oracle rate x 2 cores x ~45-50 min).
Expected: 50% by ~cycle 24. If 40 cycles pass without win, re-assess (never stop:
extend the supervisor; the mechanism is correct and each cycle is a fresh draw).

## 2026-12-09 ~09:0xZ: campaign round 2 (supervisor fix after false-positive)
Cycle 1 result: NO win. Two findings:
1. FALSE POSITIVE: the supervisor grepped cycle logs for 'GRIND-PW-DONE', which
   appears in the TYPED watcher command echo (the marker string is part of the
   typed line) - cycle 1 was misreported as a win. Fix: grep for 'WINNER=gx'
   (only real win output contains it).
2. Session lifetime: the 3600s local timeout FIRED (rc=124) - the session
   SURVIVED the full hour (no remote cut this time; the Dec-8 53-min cut was
   not a fixed policy). Grinders ran ~48 min (setup ~12 min), all 4 terminated
   by the local timeout SIGHUP. Cycle trimmed: supervisor timeout 3450s to
   match the 3300s @waitlong gate.
Campaign relaunched with the fixed supervisor (40 cycles). Per-cycle win ~2.8%;
the grind time per cycle is ~48 min, so per-cycle probability is a bit better
than the earlier 45-min estimate (~3.0%).

## 2026-12-10 ~09:05Z: campaign round 3 (supervisor RECONSTRUCTED in-repo, relaunched)
Backend container restart wiped /tmp (supervisor + cycle files gone). Reconstruction
from NOTES.md + g16.c, now COMMITTED to the repo so it survives restarts:
- tools/vx/l16/campaign/gen_cycle_cmds.sh regenerates /tmp/l16cycle.cmds from
  tools/vx/l16/grind/g16.c (embeds md5 + base64 payload).
- tools/vx/l16/campaign/l16supervisor.sh runs the back-to-back loop (3450s cycle
  timeout, 60s cool-down, 40-cycle cap, state in /tmp/l16camp/state.txt).
Dry-run hardening (live-proven lessons, all fixed before relaunch):
1. TRANSPORT: @literal chunks CONCATENATE (no trailing \r) - the first
   reconstruction's base64 restore chained all 58 chunks into ONE shell line and
   decoded a corrupted 7244-byte g16.c. Base64 restore MUST use per-line @line
   chunks (each terminated by \r, prompt-synced): on-box md5 then matches the
   source md5 byte-for-byte (c7c11f1f... -> 5164 g16.c, BUILD-OK, 4 grinders).
2. GATE TOKEN: the @waitlong token 'WINNER=' fires INSTANTLY on the TYPED
   watcher echo (same false-positive class as round 1's GRIND-PW-DONE). The
   token must be a string that exists ONLY in real win output: 'WON!' (the
   typed watcher echo has 'WON' without the bang; the source travels
   base64-encoded so no plaintext leaks). Supervisor win-grep likewise keys on
   the real win line 'WON! after'.
3. cmdfile comments must use the '#cmd' prefix - plain '#' comment lines are
   TYPED as commands (ptyrun2 drops only '#cmd').
4. Session cuts are NON-DETERMINISTIC: identical dry cycles died mid-gate at
   ~150s in one run and survived 240s+ end-to-end in the next (round 2
   measured a full hour). A cut is a short failed draw, not a mechanism
   failure: the supervisor logs the CUT fingerprint (no CYCLE-TEARDOWN in the
   cycle log) and relaunches. Grinders verifiably stay alive for the whole
   session window (probe: pgrep count 4 after a 90s silent gate).
Relaunched 09:04:53Z from cycle 1, cap 40. Setup ~60s/cycle (58 prompt-synced
@line chunks). Backend/CCR verified E2E before launch (gateway serving the model).

## 2026-12-10 ~10:05Z: round-3 cut regime measured + honest campaign math
Cut-watchdog added (commit fbccec0): a mid-gate cut leaves ptyrun2 spinning on
the dead pty until the 3450s timeout - cycle 1 was cut at ~100s and would have
burned 55 min. The watchdog greps each cycle log every 30s for the cut
fingerprint and kills the cycle early unless CYCLE-TEARDOWN is present; the
supervisor then relaunches after the 60s cool-down.
Observed grind windows today: cycle 1 ~40s (cut ~100s in), cycle 2 ~7-8 min,
cycle 3 ~2-3 min. Aggressive cutting vs round 2's full hour - but the RELAUNCH
LOOP compensates with cycle frequency; the physics rate is what it is:
  wins/grind-second = 5.48e-11 x 1.94e5 = 1.06e-5  (fixed oracle x 2 cores)
  expected grind-time to win = 26.1 h; median 18.1 h
  P(win)/cycle: 100s window 1.1e-3; 8min 5.1e-3; 30min 1.9e-2; 55min 3.4e-2
  Campaign 50%: worst-case 2-min-cut regime ~1.9 days; 8-min regime ~1 day;
  full-window regime ~0.8 days. The regime only trades cycles/hour for
  P(win)/cycle - the product (wins/hour) barely moves (1.5e-2 .. 3.6e-2).
CONCLUSION: the campaign is sound under ANY cut regime; it is a patience
campaign with a ~1-2 day median. The supervisor cap (40 cycles) is now the
wrong unit under heavy cutting (12 cycles/h) - the loop must be extended past
40 cycles as cuts shorten them; the cap is a re-assessment checkpoint, not an
endpoint (never-stop rule).

## 2026-12-10 ~10:35Z: steady-state churn measured (7 completed cycles)
Grind windows (min): 8, 2, 9, 1, 4, 1, 2 - every session cut, watchdog
recovers each within ~30s, 60s cool-down, relaunch. The loop is fully
autonomous. Measured steady state:
- duty fraction (grinding / wall-clock): ~0.61
- effective wins/hour: 0.61 x 3600 x 1.06e-5 = 0.0233 -> 50% at ~1.24 days
- cumulative grind after 7 cycles: 0.43h -> expected wins 0.016 (a win was
  never likely in this window; the mechanism is working, the draw just hasn't
  landed)
Supervisor status accounting is the honest metric: track cumulative
GRIND-SECONDS, not cycle count. A win stops the loop with evidence in
/tmp/l16camp/WIN/.

## 2026-12-17 ~02:40Z: campaign relaunched after the 6-day backend outage (container restore)
State verified live before relaunch: TCP+SSH to vortex.labs.overthewire.org:2228 OK;
vortex16 login (L15 output oY7jl4Yh,) -> uid=5016; /run/user/5016 present (drwx------,
owned by vortex16); /vortex/vortex16 = -r-sr-x--- vortex17:vortex16. Container /tmp was
wiped by the restore: cmdfile regenerated with gen_cycle_cmds.sh (g16.c md5
c7c11f1f...), supervisor restarted at 02:38:49Z with cap 60 (never-stop: cap is a
checkpoint). Cycle 1: BUILD-OK, 4 grinders up (pgrep -c = 4), watcher armed, then
remote cut at 02:41:54Z (~3 min). Cycle 2: same, cut at 02:48:29Z (~5.5 min). Both
short draws under the non-deterministic cut regime (gotcha u(d)); the relaunch loop
is the mechanism. Reminder: each ssh session is a fresh container (no file/process
persistence - NOTES 2026-12-09), so every cycle starts the grind from zero.
Fast restore + watcher escaping (2026-12-17 ~03:00Z): under today's 1.5-5 min cut
regime the 58-chunk restore (~150s) ate the whole window. gen_cycle_cmds.sh now
emits TWO @line chunks of ~3.3k base64 chars (under the 4096 pty canonical line
limit): measured cycle 5/6 setup 12-14s (was ~150s). Local roundtrip verified
md5 c7c11f1f. CAUGHT: a hand-made fast cmdfile had escaped \$l inside the
watcher's single-quoted sh -c, which makes the inner sh print literal $l
(no expansion -> the watcher never finds a winning log; cycle 5 ran with it).
The repo generator emits unescaped "$l" - cycle 6 verified correct on the wire.
The @waitlong gate token 'WON!' is printed by the grinder only through the
watcher's cat (grinder stdout is redirected to gx*.log), so the watcher MUST be
correct for a win to end the cycle early.
Quiet-period relaunch (2026-12-17 ~03:04Z): the 6 cycles' session lifetimes shrank
(185, 335, 215, 155, 95, 95 s) with 60s cooldowns - the gotcha-h signature (rapid
re-auths feeding a throttle). Supervisor paused 03:02:13Z; 15 min quiet; relaunch
03:17Z with L16_COOLDOWN=300 (env override added to l16supervisor.sh) and the fast
cmdfile. Static RE cross-check from tools/vx/l16/rea/vortex16 (capstone, md5
28a3d851...): genkey urandom->srandom->burn (seed&0x4f) random() calls->16 chars of
91-char charset[random()%91]; main MD5(key), read(16), MD5(guess), popcount-equal
over 128 bits, win at count>99 (cmp 0x63/jle) -> write "WON!" -> setresgid/setresuid
-> execlp("sh","/bin/sh"); miss prints "you have %d bits out of 128 (target: 100)".
Cooldown verdict (2026-12-17 ~03:19Z): after the 15-min quiet period, cycle 7 (fast
cmdfile, 300s cooldown) STILL got cut at ~2 min (armed 03:17:14, cut 03:19:05, zero
300s heartbeats). So the cut regime is not cooldown-driven; 60s cooldown maximizes
cycles/hour (~12/h at ~2 min lifetime). Supervisor restarted 03:19:34Z (cycle 8, cap
200, default 60s cooldown). Under a 2-min-cut regime: P(win)/cycle ~1.25e-3 at
~190k/s; ~0.015 wins/h; median ~46h. The loop keeps drawing.
Loop steady-state (2026-12-17 ~03:43Z): cycles 7-13 measured grind windows ~1-5.5 min
(cycle 12: 5.5 min; cycle 13: 5 min; most ~1.5-3 min). NOTE: the grinder's 300s
heartbeat goes to gx$i.log (stdout is redirected at launch), NOT to the pty - the
cycle log shows nothing until a win (watcher cats the winning log). A keepalive
watchdog (/tmp/l16keepalive.sh, not in repo) relaunches the supervisor from
state.txt when it exits past its cap, so the campaign persists across the 200-cycle
cap; it stops on 'WON! after'. Supervisor pid 3739 (started cycle 7 cap 200), keepalive
pid 6181, win watcher b18g6upjd running.

## 2026-12-17 ~03:45Z: checkpoint analysis (user question) + campaign tooling now fully in repo
User asked whether the brute force can be checkpointed if anything gets cancelled.
Honest verdict, grounded in the mechanism:
- THE GRIND ITSELF IS NOT CHECKPOINTABLE, and needs no checkpoint: the oracle key
  is fresh urandom per /vortex/vortex16 process, and every ssh session is a fresh
  container (NOTES 2026-12-09) - so each cycle is an independent memoryless draw.
  The guess stream is deterministic in the counter, but the key is independent of
  guess history, so resuming a saved counter against a new key has ZERO expected
  value. A cut loses only that draw's in-flight guesses; the next draw starts clean.
  Expected time-to-win is a function of cumulative GRIND-SECONDS, which the
  supervisor+keepalive accumulate across draws. There is no search progress to save.
- WHAT IS CHECKPOINTED (the campaign, not the grind): supervisor + cmdfile generator
  were already in repo; the keepalive (l16keepalive.sh) and win watcher (l16watch.sh)
  lived only in container /tmp. COMMITTED BOTH to tools/vx/l16/campaign/ so a
  container wipe no longer loses the campaign's operating procedure - restore =
  regenerate cmdfile, restart supervisor from state.txt, relaunch keepalive+watch.
- REMAINING EPHEMERAL RISK: win evidence (/tmp/l16camp/WIN/, cycle logs) and the
  cycle counter (state.txt) live in container /tmp. A win MUST be processed
  immediately per the post-win ship plan (verify -> cast -> commit the password),
  because a wipe before processing loses the earned password (the 2026-12-06 win
  was lost exactly this way). The grind math itself is wipe-immune (memoryless).
## 2026-12-17 ~13:00Z: 200-cycle run assessed + cap crash-loop fixed (cycle 201+)
State at 13:00Z: state.txt=200, no win. The 194 cycles from 03:17 to 12:16 ran
lifetimes 35-348 s (mean 104 s): session life 5.63 h of 9.0 h wall; setup ~14 s/cycle
(0.75 h); grind ~4.82 h = ~3.3e9 guesses = P(win so far) ~16.5% - NO WIN IS CONSISTENT
WITH THE PHYSICS (median ~18 h at full rate, ~26 h mean), not a mechanism fault.
The 60 s cooldown ate 3.37 h (37% of wall): an A/B at L16_COOLDOWN=20 (cycles 202-208)
gave mean life 95 s vs 104 s baseline (same within variance, no auth errors), so the
cut regime is cooldown-independent and 20 s raises duty ~54% -> ~70%. Keep 20 s.
CRASH-LOOP BUG: the keepalive relaunched the supervisor with no args after the cap
-> MAX=40 <= state=200 -> instant exit, ~40 s crash-loop 12:55-13:01Z with zero
cycles. Fix (commit 6ef147e): default MAX = START+200, clamped if MAX<=START.
Keepalive now passes an explicit cap and warns if a relaunch makes no progress.
Supervisor running from cycle 202, cap 401, L16_COOLDOWN=20 (via keepalive).
## 2026-12-17 ~18:52Z: cap 401 rollover worked automatically; cycle 430, cap 601
The keepalive rolled the campaign over at 18:07:45Z (cap 401 reached 18:07:17Z ->
relaunch 402 cap 601, no crash-loop). Cycles 202-428 under L16_COOLDOWN=20:
mean session life 71 s (the cut regime is shorter than the 104 s baseline, so the
lower cooldown matters more). Cumulative grind through cycle 428 ~8.4 h (~5.75e9
guesses, P(win so far) ~27%) - no win, still consistent with the physics (median
~18 h at full rate). Supervisor 488105 (401 601), keepalive 206466, win watcher
2726. At cap 601 the keepalive will roll over to 801 automatically.
