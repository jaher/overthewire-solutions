# Manpage — solutions

Transcripts: `games/manpage.json` (per-level `cmds`/`out`/`pw`). Casts: not yet
recorded (see OTW-PROGRESS.md).

## Level 0 → manpage1 (SOLVED)
- **Password for manpage1:** `Mu8GvMudHb`, read from `/etc/manpage_pass/manpage1` in the shell the exploit spawns (`uid=17001(manpage1)`).
- **The program:** `/manpage/manpage0` (setuid manpage1): `setuid(getuid()); strcpy(buf[256], argv[1])` — classic overflow. `setuid(getuid())` drops euid to manpage0 but the saved set-user-ID still holds manpage1, so `setresuid(17001,17001,17001)` regains it.
- **Method:** find `buf` on the stack with gdb (EIP offset 260, ASLR off, GNU_STACK RWE); payload = NOP sled + `setresuid(17001,17001,17001)` + `execve("/bin/sh")` shellcode, return address into `buf`.
- **Note (2026-11-17 re-check):** on today's lab the setuid bit is *not honoured on exec* (the process is already Uid 5012-equivalent from `_start`, matching the Vortex L12 finding), so the recorded run stands as the capture; the fresh re-run confirmed the return-address control (ret-gadget probe → SIGILL) but not the privilege regain.

- **Vulnerability class:** strcpy overflow with a setuid-drop neutralizer (setuid(getuid()) before the vulnerable code).
- **Transferable checklist:** (1) the setuid drop affects only the effective uid — the saved set-user-ID still holds the elevated identity, and setresuid(e,e,e) regains it; (2) frame arithmetic from gdb gives the ret offset; (3) measure addresses in the real execution environment, not the debugger's; (4) the same shape scales to every later level.

## Level 1 → manpage2 (SOLVED)
- **Password for manpage2:** `m2uPltjqCJ`.
- **The program:** same strcpy overflow, but `strlen(buf) >= 255` triggers `raise(SIGTERM)` after the copy. The exploit parent blocks SIGTERM (the inherited mask makes `raise()` never deliver), then overflows to `setresuid(17002,17002,17002)` + shell.

- **Vulnerability class:** check-after-copy bypass (SIGTERM raise after the overflow) defeated by an inherited signal mask.
- **Transferable checklist:** (1) a length check that runs after an unbounded copy is decorative — the overflow precedes it; (2) strlen-based checks stop at the first NUL: lead with a short NUL-terminated string; (3) a signal can be neutralized before it fires: block it in the parent, inherit the mask; (4) read the guard's exact semantics — every guard has a bypass shape.

## Level 2 → manpage3 (SOLVED)
- **Password for manpage3:** `A8CLKp6IDp`.
- **The program:** getpass-style check against a file, then `setuid(getuid())` and `execl(argv[0], argv[0], argv[1])` with `argv[1][0]` as a marker.
- **The trick:** launch with `executable=/manpage/manpage2` but `argv[0]="/bin/sh"`, `argv[1]="\x81"`, and plant a script file; after one wrong guess the binary execs `/bin/sh "\x82"` — our script, which does `lseek(fd3,0,0)` + read and dumps the password: `FD3: b'A8CLKp6IDp\n'`.

- **Vulnerability class:** argv[0]/path confusion in a self-restarting exec loop (the exec's argv[0] need not be the executed path).
- **Transferable checklist:** (1) execl's first argument is the PATH, its second the argv[0] — they can differ; (2) a restart loop re-executes under attacker-shaped arguments; (3) inherited fds survive exec — fd-position tricks (lseek+read) leak what the parent read; (4) the same argv[0]-splitting applies to every exec-family call.

## Level 3 → manpage4 (SOLVED)
- **Password for manpage4:** `8O96CWQPaN`.
- **The program:** `strcmp(stdin_line, 256 random bytes from /manpage/manpage3-pw/password)`; `/manpage/manpage3-reset` rewrites the random file.
- **The trick:** loop: reset, then guess a line starting with a NUL byte; `strcmp` matches when the random file *starts* with NUL. "Wow, you should play the lottery!" — password read in the won shell.

- **Vulnerability class:** failed-read equalizer (pre-zeroed buffer + strcmp makes read failure equal empty input).
- **Transferable checklist:** (1) always ask what happens when the open fails — a zeroed buffer compares equal to empty input; (2) the fix is checking the read's return before comparing; (3) the same class covers zeroed keys, empty tokens, and default configs; (4) setreuid before system makes the win stick — note which identity the shell inherits.

## Level 4 → manpage5 (SOLVED)
- **Password for manpage5:** `v2ltdizZfm`.
- **The program:** `/manpage/manpage4.diff` — a patched Wumpus; `log_winner()` sprintf's ctime+firstname+lastname (uninitialised on some paths).
- **The trick:** seed `-s 12345` to replicate the host libc `rand()` → layout player=18, wumpus=13, pits={2,16}, bats={5,3}; the ROOM # line persists in `getnum`'s stack buffer overlapping the name buffers: NOP sled + `setresuid(17005,17005,17005)` shellcode → "AHA! YOU GOT THE WUMPUS!", `uid=17005(manpage5)`, password read.
- **Vulnerability class:** patch-diff exploitation (sprintf concat overflow in the added log_winner) + PRNG-seeded layout replication.
- **Transferable checklist:** (1) the diff IS the recon: added functions on security-sensitive paths are the audit surface; (2) sprintf of user fragments into a fixed buffer is the classic unbounded-concat bug — sscanf width limits do not protect the later sprintf; (3) seed replication: match the host libc's rand() to predict the game layout; (4) overlapping stack buffers across functions are the payload channel; (5) diff, find the new sinks, exploit the newest bug.

