# Draft: Report to OverTheWire admins — vortex13 unsolvable on modern kernels

**To:** OverTheWire admin contact (via overthewire.org "Help!?" / forum / community channel)
**From:** jaherrero (OTW username: ______ — fill in)
**Date:** 2026-12-04

## Subject
vortex13 ("Inconveniences") appears unsolvable on any lab host running Linux >= 5.18 — requesting rebuild or level-status clarification

## Body

Hi OTW team,

I've been working through the Vortex wargame and hit what looks like a structural issue with level 13.

**The level:** vortex13's gate binary (`/vortex/vortex13`, setuid vortex14) exits immediately
unless `argc == 0` (`if (argc != 0) exit(1)` as main's first check). The intended solution —
per the classic writeups (l3ouu4n9, rk700) — depends on a genuine pre-5.18 Linux kernel
behavior: `execve()` with an empty argv array produced a process with `argc == 0`, which the
gate trusts as an impossible state. Behind the gate sits a format-string bug reachable via the
AT_EXECFN stack copy (a symlink whose basename carries the `%n` payload), leading to a ROP
chain and a vortex14 shell.

**The problem:** Linux changed this around 5.18 ("force single empty string when argv is
empty"), so `argc == 0` can no longer be produced via execve. The lab host currently runs
kernel **7.0.0-1014-aws**. I verified exhaustively, with strace, that every exec variant
(`argv=NULL`, `argv={NULL}`, `argv={NULL,NULL}`, 32-bit raw-syscall execve, `execveat` with
empty path, `fexecve(AT_EMPTY_PATH)`, `posix_spawn`) reports argc=1 and exits before the
vulnerable code runs. There is no pre-main entry path (`.init_array` holds only
`frame_dummy`; the single branch to `vuln` is after the gate), and no alternate route to the
vortex14 password exists from the vortex13 account (file perms 400, no setuid/setgid/cron/
mail/sudo surface, setgid to the vortex group EPERM).

**Impact:** the level (and, per the current site, the entire upper chain — the page now lists
27 levels with binaries through vortex25, with vortex14's password as the key) is unreachable
for every player on any modern kernel. The level cannot be solved as deployed.

**Request:** could you either
1. rebuild/patch the vortex13 gate so it is solvable on current kernels (e.g. an alternate
   entry condition that doesn't depend on the removed kernel quirk), or
2. confirm the intended status of vortex13+ on modern kernels (retired / frozen / etc.)?

Happy to provide my full investigation notes (exec-variant traces, pre-main audit, host
enumeration) if useful.

Thanks for the great wargames,
jaherrero

---
*Investigation evidence available in: jaher/overthewire-solutions (vortex-solutions.md L13
section, tools/vx/l13/, 13 evidence cycles + 4 addenda, 2026-11-19 through 2026-12-04).*
