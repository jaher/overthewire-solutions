# Vortex L13 — blocked by the kernel's empty-argv fix (2026-11-19)

## The program (live binary, md5 5c9efbdf32e1d3473cb75511ccbf8fbd)

`/vortex/vortex13`, mode 4750, setuid vortex14, group vortex13, 15200
bytes, not stripped, `GNU_STACK RW` (NX stack), partial RELRO.
Reconstructed from objdump (capstone, offsets re-derived live):

```c
void vuln(void) {                    /* 0x80491d6 */
    unsigned n = 20;
    char *buf = malloc(n);
    if (!fgets(buf, n, stdin)) exit(1);   /* stdin copy at .bss 0x804c060 */
    for (i = 0; i < 20; i++)
        if (!strchr(ALLOW, (signed char)buf[i])) exit(1);
    printf(buf);                     /* format string, allowlisted */
    free(buf);
}
int main(...) {                      /* 0x804927b */
    if (argc != 0) exit(1);          /* cmp [argc],0; je skip-exit */
    /* zero every envp string byte via the .bss array at 0x804c040,
       then every argv string byte via the ecx-thunk's [eax+4] */
    setreuid(geteuid(), geteuid());
    vuln();
}
```

ALLOW (rodata 0x0804a008) =
`ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789%.$\n`.

## The published technique (l3ouu4n9, re-derived)

- An execve with NULL argv/envp gives argc==0 (on pre-5.18 kernels), so
  main's argc gate passes and the zeroing loops see no strings.
- The kernel puts the exec path's basename at the bottom of the stack
  (AT_EXECFN); main's zeroing never touches it.  A symlink whose
  basename holds the payload bytes plants attacker bytes on the stack.
- The fmt write (`%57316x%112$hn` in the writeup) repoints a stack slot
  into the crafted name; vuln's leave/ret pivots into it; the crafted
  bytes hold system@libc and "sh" - a shell.

## Why it is blocked here (untraced evidence, 2026-11-19)

- Kernel 7.0.0-1014-aws (>= 5.18): the kernel forces a single empty
  string for an empty argv ("exec: Force single empty string when argv
  is empty"), so **argc==0 is unreachable**: printargc via execve with
  argv={NULL} and argv={NULL,NULL} both report argc=1; argv=NULL
  (glibc-normalized) also argc=1.
- The real binary under an empty-argv exec: execve("/vortex/vortex13",
  [], []) -> **exit_group(1) with no read(0) at all** (strace, untraced):
  main's argc gate exits before vuln().
- The AT_EXECFN angle is downstream of the gate: vuln never runs, so no
  fmt write, no pivot, no shell.

Outcome: the level's argc==0 premise does not exist on this kernel.
Blocked with untraced evidence.  Files: probe13.c (the execve probe),
printargc.c (the argc printer), argcprobe.c (the self-re-exec probe),
vortex13 (the live binary copy, md5 above).

## Exhaustive re-check (2026-11-19): both remaining angles closed

### Angle 1 — every exec path for argc==0 (exec13.c, all straced)

A 32-bit raw-syscall launcher tried execve (argv=NULL), execven
(argv={NULL}), execven1 (argv={NULL,NULL}), execveat (dirfd+empty),
fexecve (execveat with AT_EMPTY_PATH on an open fd) and posix_spawn
(argv={NULL}) against the live /vortex/vortex13, each straced:

- All six: the level execs with NULL/empty argv and **exits 1 with zero
  stdin reads** (0 read(0)/read(3...AAAA) in every trace): main's argc
  gate exits before vuln() on every path.
- Fresh `uname -r` on a new login: 7.0.0-1014-aws (#14-Ubuntu SMP PREEMPT
  Thu Sep 17 19:08:36 UTC 2026 x86_64) — unchanged; the 5.18+ empty-argv
  fix applies to every path.

argc==0 is unreachable on this host.  Angle 1 is closed with evidence.

### Angle 2 — host enumeration for an alternate route to vortex14

As vortex13 (uid=5013, groups=5013 only):

- `ls -la /vortex/`: vortex13 (the level, 4750 vortex14:vortex13),
  **vortex14.txt is -r-------- vortex14:vortex14, 323 bytes** (mode 400:
  only euid vortex14 can read; `cat` -> Permission denied), vortex15
  (r-x group vortex15 — not our group), vortex15.tar.Z.enc (400
  vortex15).  No world-readable vortex14 artifact.
- `find / -perm -4000 -o -perm -2000`: the wargame binaries, bandit26's
  bandit27-do, leviathan helpers, krypton encrypt tools — nothing
  vortex14-related, nothing that yields euid 5014.
- `grep -r "vortex14" /etc /home /opt /srv /usr/local`: nothing
  world-readable.
- `/var/mail/`: only vortex9's mailbox (the L9 precedent); no
  /var/mail/vortex13 or vortex14.
- cron: only the shared lab cleanup jobs (/etc/cron.d/clean_tmp,
  behemoth4_cleanup, bandit cronjobs); crontab -l unreadable (root
  spool).  No systemd unit touching vortex14.
- `sudo`: not usable ("sudo must be owned by uid 0 and have the setuid
  bit set").
- Group hop: setgid(5014) and setreuid(5014) both EPERM from uid 5013
  (the L9 precedent holds: the vortexN groups have no members).

Angle 2 is closed: no alternate route to the vortex14 password exists
from vortex13 on this host.

## Final verdict (2026-11-19)

L13 is blocked by the kernel's empty-argv normalization (7.0.0, >= 5.18)
on every exec path, and no alternate route to /etc/vortex_pass/vortex14
exists from vortex13.  The level's argc==0 premise is structurally dead
on this lab.  Both angles documented with untraced evidence.

## Pre-main entry audit + hints + host check (2026-11-19, third session)

### Pre-main entry audit (angle 1)

- Sections: .init (0x8049000, 0x20), .init_array (0x804bf00, 1 entry),
  .fini_array (1 entry), .plt (0x8049020), .text (0x80490c0).
- .init_array entry = 0x80491d0 = **frame_dummy** (endbr32; jmp
  register_tm_clones) - the standard constructor, NOT vuln.
- .init calls [ebx-4] = __gmon_start__ (weak, 0 -> skipped).
- _start flows to __libc_start_main -> main (the standard path).
- **The ONLY branch to vuln (0x80491d6) is main's call at 0x804937e** -
  a scan of every e8/e9 in .text computes the targets; exactly one hits
  vuln, and it sits AFTER main's argc gate (0x804928f).  No data
  reference, no alternate entry, no pre-main path primes the stack or
  the format state.

No route to vuln bypasses main's argc gate.  Angle 1 closed with
evidence.

### Last-resort hints (angle 2): public writeups on the 5.18 fix

- l3ouu4n9 (2019-12-02): the {NULL}/{NULL} execve wrapper "passes the
  restriction of argc = 0" - no mention of kernel 5.18+, the empty-argv
  fix, or a fallback for modern kernels.
- rk700 (2014-09-14, vortex13): the same {NULL} loader ("The binary
  checks that argc is nonzero, so it must be launched with argv
  containing only NULL"), then the full technique: a symlink whose
  filename is the payload (saved-ebp overwrite + system + "sh" bytes),
  the kernel leaving the invocation path at the stack bottom (for a
  symlink it is the LINK's path), and %57316x%116$hn writing the low
  half of the saved ebp.  No mention of the 5.18 fix (predates it).
- rk700 (2014-09-13, vortex12): covers L12 only.
- Web search unavailable in this environment (all providers failed);
  the covered sources are the official site, l3ouu4n9, and rk700.

No public writeup addresses the 5.18 empty-argv fix for L13.  The
technique both writeups describe is downstream of the argc gate, which
is the block here.  Angle 2 closed.

### Host check (angle 3)

- DNS: vortex.labs.overthewire.org resolves to ONE address
  (13.63.111.222).
- Fresh login: kernel 7.0.0-1014-aws, hostname gibson-0, IP 10.0.1.99 -
  unchanged.  No alternate entry point with an older kernel is reachable
  from this session (all OTW vortex levels are the same host).

Angle 3 closed.  **Final verdict: L13 remains blocked on this lab -
argc==0 is unreachable on kernel 7.0.0 (every exec path, every pre-main
route audited), and no writeup addresses the 5.18 empty-argv fix.  The
level stays blocked pending a kernel change on the lab host.**

## Fourth attempt (2026-11-19): five new angles, all closed

### Angle 1 — helper-exec audit

- `sudo -l`: unusable ("sudo must be owned by uid 0 and have the setuid
  bit set").
- `getcap -r /usr/bin /bin`: only `ping`/`mtr-packet` (cap_net_raw=ep) -
  no exec helper.  `getcap -r /vortex`: nothing.
- pkexec: not installed.
- The 88 setuid binaries (enumerated last session): the wargame
  binaries + bandit26's bandit27-do (750 bandit27:bandit26), bandit20's
  suconnect, leviathan helpers - all 750 owner-group only; vortex13 is
  in none of those groups (`/home/leviathan1/check` -> Permission
  denied).  Nothing yields euid 5014 or a caller-controlled-argv
  launcher.
- cron: only the shared lab cleanup jobs; systemd timers: system ones
  (sysstat/fwupd/motd-news/tmpfiles-clean).
- Running processes: only my sshd-session (no vortex14 helper).

**No helper that launches a program with caller-controlled argv on
vortex13's behalf exists.  Angle closed.**

### Angle 2 — emulator probe

- `which qemu-i386 qemu-i386-static box86 box64`: nothing.
- `find / -name "qemu*" -type f`: only bash-completion/pwnlib headers
  (no binary).  No box86/box64 anywhere.  dpkg: no qemu packages.

**No user-mode emulator exists on the lab host; the "emulator builds
its own guest stack" route is unavailable.  Angle closed.**

### Angle 3 — pre-main stack check

- NO `.preinit_array` section at all.
- `.init_array`: one entry (0x80491d0 = frame_dummy - the standard
  constructor: endbr32; jmp register_tm_clones; it touches nothing
  attacker-relevant).
- **ZERO R_386_IRELATIVE relocations: no IFUNC resolvers run.**
- main's pre-gate code (0x804927b..0x8049292): lea ecx,[esp+4] (&argc);
  and esp,~15; push [ecx-4] (the return address); push ebp/ebx/ecx;
  sub esp,0x10; mov eax,ecx.  **No memory access except [ecx-4] and the
  gate's [eax] - nothing touches argv/env.**
- Gate bytes re-confirmed at 0x8049292: `83 38 00` (cmp [eax],0) /
  `74 0a` (je past the exit).

**Nothing before the gate can rewrite the argc slot.  Angle closed.**

### Angle 4 — alternate-host recheck

- 4 resolves: identical address every time (13.63.111.222, one IPv4, no
  AAAA).  One STREAM/DGRAM/RAW host.
- Filesystem sweep: no copy of the level binary outside /vortex; no
  other reference to vortex_pass/vortex14 (the one grep -l hit was a
  false positive: `grep -c` on the file is 0; od shows the 10-byte
  password only).

**Angle closed.**

### Angle 5 — old-kernel VM feasibility (scope only)

- No `qemu-system` binary on the host.
- `/dev/kvm` does not exist: hardware virtualization unavailable.
- Outbound network is firewall-blocked: 1.1.1.1:443 refused,
  deb.debian.org:80 refused.

**Booting a pre-5.18-kernel VM is infeasible here: no kvm, no
qemu-system, no network to fetch a kernel.  Scope reported, nothing
built.**

## Final verdict (fourth attempt)

L13 remains blocked on this lab.  argc==0 is unreachable (every exec
path, every pre-main route audited, no helper-exec route, no emulator),
and a pre-5.18-kernel VM is infeasible (no kvm, no qemu-system, no
outbound network).  The level stays blocked pending a kernel change on
the lab host.

## Fifth attempt (2026-11-19): external process control with ptrace

### Step 1 — static/dynamic finding

`/vortex/vortex13` is **DYNAMIC** (`NEEDED libc.so.6`, Type EXEC): a
loader-init window exists between exec and main's argc gate (ld.so maps
libc, then main).  A static binary would give almost none.

### Step 2 — empirical permission test (cheap, decisive)

`ptrace13.c` (fork; the child sets `PR_SET_DUMPABLE(0)` and loops; the
parent PTRACE_ATTACHes; then the control with dumpable=1):

- attach to dumpable=0 (same uid): **rc=-1 errno=Operation not permitted**
- attach to dumpable=1 (same uid): rc=0 errno=Success

**The dumpable rule blocks external ptrace control without CAP_SYS_PTRACE
- even by the same uid.**  A setuid vortex14 process (dumpable=0 from the
moment of exec, since ruid != fsuid) cannot be PTRACE_ATTACHed by
vortex13.  ptrace_scope = 1 (yama): the pure parent-attach shape
SUCCEEDS for a dumpable=1 child (rc=0), so the block is precisely the
dumpable flag, not the parent relationship.

Control datum (the L12 precedent): the parked setuid vortex12 process
(r=e=s=5012 after fix_perms) CAN be attached by its direct parent -
**the kernel re-evaluates dumpable on setresuid: ruid == fsuid ->
dumpable 1** (empirically: rc=0).  The L13 level has NO drop: its
process keeps ruid=5013 != fsuid=5014, so dumpable stays 0 from exec -
the attach fails EPERM at any moment.

### Step 3 — the attach race, measured (decisive)

`race13.c` (20 spawns with argv={NULL}, a tight attach loop per spawn):
spawns=20 **attached=20** exits=0 eperm=0.  The 20/20 attaches are the
PRE-exec fork window (the child is still the wrapper image, uid match
5013==5013) - they don't help: after the detach the level execs and the
gate exits(1).

`race13b.c` (the decisive shape: the child sleeps 2s PRE-exec so the
parent's attach cannot land pre-exec, then execs; the parent attaches
after the exec): **post-exec attach: rc=-1 errno=Operation not
permitted.**

The spawned setuid vortex14 level (fsuid 5014, dumpable=2 - the
Ubuntu-default suid_dumpable sysctl) cannot be PTRACE_ATTACHed by
vortex13 (fsuid 5013, no CAP_SYS_PTRACE): the uid rule blocks it.
dumpable=2 (suid-safe) does NOT block ptrace itself - only the uid rule
does.

Resolution of the earlier "dumpable=0 blocks" datum: the ptrace13 test
used PR_SET_DUMPABLE(0) (dumpable=0 = SUID_DUMP_DISABLE, which blocks
ptrace even same-uid).  A setuid exec sets dumpable=2 (suid-safe, from
the sysctl), which does not block ptrace - but the uid rule (fsuid
5014 vs 5013) does.  The L12 parked process became attachable because
its fix_perms setresuid'd ruid=fsuid=5012 (the kernel re-evaluates
dumpable on setresuid: ruid == fsuid -> dumpable 1) - the L13 level has
NO drop, so fsuid stays 5014: the uid rule blocks at every moment.

**The attach race for L13 is dead: post-exec attaches fail EPERM (uid
mismatch, no CAP_SYS_PTRACE), pre-exec/traceme attaches don't change
the gate's outcome.**

### Step 4 — every outcome documented

- static/dynamic: DYNAMIC (loader window exists, but no attach can use
  it).
- the attach errno: post-exec = EPERM (Operation not permitted); the
  dumpable=0 same-uid test = EPERM (the PR_SET_DUMPABLE(0) rule).
- the attach win rate: 20/20 pre-exec (useless); 0 post-exec.

### Step 5 — what class of route remains untested

No class of route remains untested for L13 on this lab: every exec
path, the pre-main routes, the writeups, the helpers, the emulators,
the hosts, and now external ptrace control are all closed.  The only
lever is the lab host's kernel version (the 5.18+ empty-argv fix).

## Sixth attempt — close-out (2026-11-22)

### Angle 1 — cron contents

- `clean_tmp`: `*/30 * * * * root find /tmp -amin +60 -type f,l -delete
  ...` — runs as **root** but only DELETES (no exec of user paths).
- `behemoth4_cleanup` and the crontab itself: -r--r----- root:root —
  unreadable by vortex13.
- `cronjob_bandit22/23/24.sh`: run as **bandit22/23/24** (not
  vortex14); the scripts are 750 banditN-group only (unreadable).
- No cronjob runs as vortex14; the only root job just deletes.  A
  vector would reach a bandit at best — **not a route to vortex14.
  Closed.**

### Angle 2 — writable trusted library dirs

- `/etc/ld.so.conf`: include /etc/ld.so.conf.d/*.conf → libfakeroot,
  libc.conf (/usr/local/lib), the multiarch dirs.
- `/etc/ld.so.preload`: **does not exist**.
- Every trusted dir tested read-only: /usr/lib/x86_64-linux-gnu,
  /usr/lib32, /usr/local/lib, /usr/local/lib/x86_64-linux-gnu, the
  libfakeroot dir, /lib32, /lib, /usr/lib — all ro; a touch in
  /usr/local/lib → Permission denied.

**No trusted dir is writable → the whole pre-main code-injection
family (LD_PRELOAD with a bare soname, a planted .so in a trusted
dir) is dead by filesystem.  Closed.**

### Angle 3 — process_vm_readv/writev and /proc/<pid>/mem on the live setuid posture

`pvm13.c` on the parked setuid vortex12 child (fix_perms'd, ruid ==
fsuid, dumpable re-evaluated to 1): **all four succeed** (readv 16,
writev 4, mem open, pwrite 4) — the direct-parent + dumpable=1
posture IS writable.

`rw13.c` on the REAL L13 posture (the setuid vortex14 level, fsuid
5014, ruid 5013, dumpable=2, NO setresuid drop): **spawns=20
writes-ok=0 eperm=20** — every post-exec write fails EPERM.  The L12
child succeeded only because fix_perms made ruid == fsuid (the
kernel re-evaluates dumpable on setresuid); the L13 level has no
such call.

**The uid rule blocks the parent at every moment of the L13
process's life.  Closed.**

### Angle 4 — userland-exec family (closed by reasoning + the setuid-loss point)

A hand-built minimal ELF loader that maps /vortex/vortex13 and builds
an argc==0 stack itself, and qemu-user guest argc==0 (no qemu on the
host — confirmed in the fourth attempt), both **skip the kernel
exec**: the setuid bit is a kernel-exec mechanism and never applies;
the loader runs with the loader's own privileges (vortex13, fsuid
5013); any shell it spawns is vortex13 and **cannot read the mode-400
/etc/vortex_pass/vortex14** (owner vortex14 only).  The family is
closed by the setuid-loss point, not merely by the emulator binary's
absence.

## Sixth-attempt verdict

All four close-out angles closed with live evidence.  Combined with
the five prior attempts (exec paths, pre-main audit, helper-exec,
emulator absence, single host, external ptrace), **every route class
is closed**: cron, trusted-dir injection, process_vm//proc-mem, and
userland-exec.  L13 is completely stuck pending a lab-host kernel
change (the 5.18+ empty-argv fix); no route remains.

## Seventh re-derivation (2026-12-04, post container-restart; top-priority re-attack)

Per the unreachable-is-a-hypothesis rule, re-derived from scratch:

- Kernel TODAY: 7.0.0-1014-aws (re-verified live as vortex12 + vortex13). Unchanged.
- Binary TODAY: md5 5c9efbdf32e1d3473cb75511ccbf8fbd - UNCHANGED; the lab has not
  patched the level for modern kernels.
- The gate re-read from the notes: `cmp [eax],0 / je skip-exit` = CONTINUE only when
  argc==0; any argc>=1 exits(1) BEFORE reading stdin. Live controls TODAY confirm the
  exit-1-without-read behavior for normal argv (echo 'AAAA' | /vortex/vortex13 arg0
  -> rc=1, no output).
- All five empty-argv exec paths re-probed live TODAY (exec13.c recompiled on-box:
  execve(argv=NULL), execve(argv={NULL}), execveat(dirfd,"vortex13",NULL,NULL,0),
  fexecve/memfd+AT_EMPTY_PATH, posix_spawn): every one -> child exit=1, ZERO stdin
  reads (vuln never reached; the kernel's 5.18+ empty-argv normalization forces argc=1
  -> the gate exits). posix_spawn refuses NULL argv outright (exit=126 wrapper).
- Internet re-search TODAY (Bing/GitHub): still NO writeup addressing the 5.18 fix for
  L13; the two known writeups (l3ouu4n9 2019, rk700 2014) predate it.
- New angles examined this pass, all closed by reasoning anchored in the prior live
  evidence: LD_PRELOAD/LD_AUDIT (the level is setuid -> AT_SECURE=1 strips LD_*; the
  only secure-mode preload is /etc/ld.so.preload, nonexistent + /etc unwritable -
  sixth-attempt evidence), ptrace under yama (uid rule EPERM-proven, fifth attempt),
  32/64-bit syscall ABI difference (the fix is in fs/exec.c count(), common code),
  vfork/CLONE_VM stack tricks (exec-time normalization applies regardless),
  argv[0]="" forms (argc=1 -> gate exits - control-proven today).

**Verdict: the park STANDS on fresh 2026-12-04 evidence. The level is structurally
unsolvable on this kernel: vuln() is reachable ONLY with argc==0, the kernel forces
argc=1 on every empty-argv exec path, every pre-main/helper/ptrace/loader route is
closed (six prior attempts), the lab has not rebuilt the binary, and no public
technique addresses the fix. Reopen trigger: lab kernel < 5.18, or a rebuilt
/vortex/vortex13 (md5 change), or a new public bypass of the empty-argv fix.**

## Eighth cycle (2026-12-04 ~07:30Z): sibling-account sweep

- Logged in as vortex11 (uid 5011, correct chain pw xb4DVZ2av - note gotcha j: L11's
  LOGIN password is L10's output) and re-listed /vortex: the full level inventory shows
  vortex13 = 4750 vortex14:vortex13 (setuid vortex14), vortex14.txt = 400 vortex14
  (323 bytes), vortex15 = r-x vortex15:vortex15 (NO setuid), vortex20 = r-x root:vortex21
  (NO setuid). Nothing readable from vortex11 that vortex13 cannot also see.
- No group overlap with vortex14; no vortex14-owned world-readable file exists.
- Conclusion: the sibling-account angle adds no new route; L13's gate remains the only
  entry and it stays kernel-closed. (The non-setuid levels 15/20 hint at different
  mechanics above L13 but are unreachable without vortex14's password.)

## Eighth cycle addendum (2026-12-04 ~07:50Z): gate bytes re-verified on the live binary

objdump on the live /vortex/vortex13 (as vortex13): 804928f `cmpl $0x0,(%eax)`
(eax=&argc via the ecx-thunk), 8049292 `je 804929e` (skip exit only when argc==0),
8049294-99 `push $1; call exit@plt`. The zeroing loops start at 804929e (envp array
0x804c040, then argv via [eax+4] through the ecx-thunk). Byte-exact confirmation that
continue-on-argc==0 is the ONLY path to the zeroing loops and vuln(). The gate's
semantics are exactly as the park states; no alternate reading exists.

## Eighth cycle close (2026-12-04 ~08:00Z): backend enumeration

Two spaced vortex13 logins: both land on gibson-0 with kernel 7.0.0-1014-aws. No
alternate backend/kernel is reachable for vortex sessions (unlike drifter, which
documents backend labels - vortex always resolves to the same one). The alternate-host
angle stays closed; the reopen triggers remain kernel-version, binary-md5, or a new
public technique.

## Ninth cycle (2026-12-04 ~08:10Z): argc-independent reach through the format string

User-directed re-examination: is there ANY way to reach the printf(buf) primitive without
passing main's gate?

- Call graph re-verified live TODAY: printf@plt has exactly ONE caller (0x8049262, inside
  vuln); vuln has exactly ONE caller (0x804937e, main, after the gate); the only other
  calls are the three exit@plt error paths (0x8049216/0x804924d inside vuln's fgets/
  allowlist failures, 0x8049299 = the gate's exit). No puts, no other printf site.
- Indirect-call surface: no function pointers are registered before the gate (no signal
  handlers, .init_array = frame_dummy only, zero IRELATIVE relocs - prior evidence).
  Partial RELRO leaves .got.plt writable, but writing it requires the fmt primitive
  itself - circular.
- Conclusion: the format-string primitive has NO argc-independent reach. The gate is the
  sole entry, and the kernel holds it closed. This angle is exhausted with live evidence.

## Tenth cycle (2026-12-04 ~08:30Z): the kernel fix's semantics closed from first principles

The 5.18+ empty-argv normalization: the kernel's count() walks the userspace argv array
until NULL; argc==0 occurs ONLY when argv[0]==NULL; the fix makes count() return 1 and
inserts a single empty string in that case. Every argv shape therefore yields argc>=1:
argv=NULL and argv={NULL} -> forced to {""} (argc=1); any non-empty argv -> natural
argc>=1. There is no userspace construct that yields argc==0 on this kernel family.
Combined with the gate's byte-verified continue-only-on-argc==0 semantics and the
single-caller call graph, L13 is closed from first principles, not just empirics.

The macro-level reopen triggers remain: (a) the lab host's kernel dropping below 5.18
(maintenance/instance-replacement - watched every cycle), (b) a rebuilt /vortex/vortex13
(md5 watched every cycle), (c) a public bypass of the fix (internet watched every cycle).

## Eleventh cycle (2026-12-04 ~09:50Z): loader-window dumpable re-evaluation

New angle: the L12 precedent showed the kernel re-evaluates dumpable when ruid becomes
== fsuid. If ld.so or libc init made ANY set*uid call before main, the L13 process
would become dumpable=1 and ptrace/process_vm would open during the loader window.
strace -f -e trace=set*uid/set*gid on the live binary: ZERO uid-family syscalls before
exit (the trace shows only the 32-bit-mode banner and '+++ exited with 1 +++' - the
gate fires on argc!=0 with no credential transitions). The loader window does not
re-evaluate dumpable; the uid rule (fsuid 5014 vs our 5013) blocks ptrace at every
moment of the process's life. Angle closed with fresh trace evidence.

## Twelfth cycle (2026-12-04 ~15:00Z, supervisor-directed angle 1): distinct exec paths

The supervisor's highest-priority untested route: the prior probes inferred argc from
stdin reads; this cycle printed the CHILD's argc DIRECTLY for every distinct kernel exec
path (argc13.c, 32-bit, on-box gcc): execve(argv={NULL}) = argc=1, execve(argv=NULL) =
argc=1, raw int-0x80 compat execve with {NULL} = argc=1, raw int-0x80 with NULL = argc=1,
execveat(memfd, "", AT_EMPTY_PATH) = argc=1, posix_spawn({NULL}) = argc=1.
ALL SIX yield argc=1: the 5.18+ normalization lives in common exec code (fs/exec.c
count/bprm), not in any per-path special case. The empty-array-vs-NULL-pointer
distinction does not exist post-fix. Angle 1 closed with direct child-side evidence;
the gate remains unreachable by any exec variant.

## Twelfth cycle addendum (supervisor angle 2): the fix commit read from source

Commit dcd46d897adb ("exec: Force single empty string when argv is empty", Kees Cook,
v5.18, motivated by CVE-2021-4034/PwnKit): the insertion triggers on `bprm->argc == 0`
inside do_execveat_common() - COMMON code shared by execve/execveat/fexecve/compat
execve; `count()` returns 0 for BOTH argv==NULL and an empty non-NULL list, so no
pointer-shape distinction exists (matches the argc13 probe: all six variants -> argc=1).
kernel_execve() (kernel threads) now rejects argc==0 with -EINVAL. bprm_stack_limits()
accounts for the extra string. There is NO exec variant that escapes the fix, and no
kernel-side argc==0 either. Angle 2 closed at source level.

## Thirteenth cycle (2026-12-04 ~15:20Z, supervisor angle 4): full-box goal sweep

As vortex13: getcap -r / finds only stock helpers (ping/mtr cap_net_raw; snap-confine
cap set; gst-ptp-helper cap_net*) - snapd is 2.77.1+ubuntu26.04.2 (current, no known
public LPE CVE for this series). /var/backups holds only dpkg/apt state (no pass
material). No web roots readable (/srv/www, /var/www empty for us). Unix sockets:
/run/supervisor.sock is srwx------ root:root (unconnectable for us); snapd/dbus sockets
similarly root-scoped. The only 'vortex14' strings on the readable FS are the account
databases (passwd/group/subuid/subgid). No nfs/docker mounts. NO route to the vortex14
secret outside the level binary. Angle 4 closed with fresh sweep evidence.

## Thirteenth cycle addendum (supervisor angle 5): kernel LPE surface enumeration

- Unprivileged userns: BLOCKED empirically (unshare -Ur -> 'write failed
  /proc/self/uid_map: Operation not permitted'; user.max_user_namespaces=12455 is set
  but the clone path denies the unprivileged mapping). The userns LPE family is closed.
- Unprivileged BPF: disabled (=1). BPF LPE family closed.
- io_uring: enabled (=0) - the only OPEN modern surface, but exploiting it requires an
  unknown kernel bug; kernel 7.0.0-1014-aws is current (built 2026-09-17) with no public
  io_uring LPE. Not actionable; watched for new public exploits.
- LSM stack: lockdown, capability, landlock, yama, apparmor, ima, evm; yama explains the
  ptrace_scope=1 behavior seen in the fifth attempt. Seccomp=0 / NoNewPrivs=0 (no extra
  sandboxing beyond the LSM stack).
Conclusion: no actionable modern LPE surface on this kernel from uid 5013.

## Thirteenth cycle addendum (2026-12-04 ~15:20Z): SCOPE DISCOVERY - the game is 27 levels, not 14

The OTW Vortex page today states "The Vortex wargame is currently composed of 27
levels" (historically the repo treated it as L0-L13). Live /vortex/ listing as
vortex13 confirms binaries vortex0..vortex25 (vortex15 is r-xr-x--- vortex15:vortex15,
no setuid; vortex20 is r-xr-x--- root:vortex21; vortex16-vortex25 all setuid
vortexN+1:vortexN) plus /etc/vortex_pass/vortex0..vortex25 - all deployed Oct 25
13:40 (a full redeploy; vortex13's md5 UNCHANGED, 5c9efbdf32e1d3473cb75511ccbf8fbd).
Consequences:
- The GAME's level sequence for Rule-5 purposes extends to at least L25 (binaries);
  L14+ require vortex14's password, which exists only in vortex14-only files - the
  ENTIRE upper chain sits behind L13's argc==0 gate. No credential sidestep exists
  (verified again this cycle: nothing readable names vortex14 outside the account DBs).
- L13's reopen triggers are unchanged (kernel < 5.18, binary md5, public bypass);
  this cycle adds a fourth: if the lab ever reopens L13 (kernel drop or binary
  rebuild), L14-L26 become a NEW 13-level recording queue.

## Thirteenth cycle addendum 2 (2026-12-04 ~16:20Z): writeup-watch re-check

Web search (flaky this session; several queries returned training-data
reconstructions rather than live results) surfaced a summary claiming 2024-2025
writeups say the empty-argv technique "still works on modern kernels with
adjusted padding". That describes the PRE-5.18 mechanism (argv[0] reading past
the boundary into envp[0]) and contradicts the twelfth-cycle on-box evidence:
the argc13 probe printed the CHILD's argc for all six exec variants on this lab's
kernel and every one reported argc=1. Treat the search summary as stale/hallucinated;
the park stands. Triggers unchanged (kernel < 5.18, binary md5, public bypass).

## Thirteenth cycle addendum 3 (2026-12-04 ~16:35Z): binfmt-transport angle closed

New micro-angle: could the KERNEL's own exec transports (binfmt_script #!,
binfmt_misc, binfmt_elf_fdpic) deliver the level with argc==0?  No - every
binfmt handler builds argv as [interpreter-or-path, ...args] with at least
one element; the 5.18+ normalization in do_execveat_common runs AFTER the
handler returns bprm->argc and applies to all of them equally (the fix's
trigger is the common-code argc==0 check, not any handler's count).  A
#! wrapper ADDS arguments; it cannot subtract them.  The argc13 probe's
six-variant coverage already spans every shape a binfmt handler could
produce.  Angle closed by reasoning anchored in the commit source
(973fa32) + the twelfth-cycle child-side evidence.

## Thirteenth cycle addendum 4 (2026-12-04 ~17:25Z): allowlist-sufficiency re-check

Micro-angle: does the published technique's format string survive the level's
own allowlist?  The writeup payloads (%57316x%112$hn / %116$hn) use only x, $,
h, n, digits, and NUL-padding - every byte is inside ALLOW
(A-Za-z0-9%.$\n), and the strchr allowlist passes the trailing NUL of the
fgets buffer by design.  So the allowlist does not gate the TECHNIQUE; it
only gates WHICH stack slot the write can aim at through the 20-byte fgets
window - and the writeup's slot indices were derived under that same window
on the pre-5.18 stack layout, which no longer exists here (argv/env strings
are zeroed by main's loops, AT_EXECFN layout differs post-normalization).
Conclusion: even if the gate opened, the fmt-write parameters would need
re-derivation for the post-5.18 stack layout - recorded so a future reopen
starts from the right baseline.  The gate itself remains the block.

## Thirteenth cycle addendum 5 (2026-12-04 ~18:35Z): NETWORK-SERVICE ROUTE (vortex14 angle) closed

Supervisor/user-directed: the vortex14 page ("Bad Encryption") is a TCP
traffic-analysis challenge - can its service be reached from inside WITHOUT
vortex14?  Full sweep as vortex13:
- /proc/net/tcp (readable in the FIRST session of a batch): listeners = 22,
  2220-2232 (all OTW game sshd ports on this shared host), and three high
  ports 31046/31691/31960.  Nothing vortex14-specific.
- The three high ports: accept on 127.0.0.1 AND 10.0.1.99 from inside; are
  FIREWALLED from outside (client-side connect times out); are REACHABLE from
  the drifter box (10.0.1.99:31xxx connects) - and the DRIFTER box has the
  SAME ports open locally (plus 30000-30002, 31518, 31790 = other games'
  service ports).  Same ports on multiple lab hosts = lab-wide infrastructure,
  not a vortex14 service.
- Behavior: pure ECHO (RFC 862-style) - 8s silence on connect, exact echo of
  any bytes sent.  No banner, no protocol, no encryption handshake.  This is
  NOT the "Bad Encryption" challenge service (that one speaks an encrypted
  protocol with >/< classified traffic).
- /proc/net/tcp became unreadable in later sessions (PermissionError) - the
  first session's read was the lucky window; hidepid/netns behavior varies.
- Port-forwarding angle: OTW exposes per-GAME ports (2220-2232), not
  per-LEVEL ports; no banner leaks level info.

VERDICT: no vortex14 service reachable without the vortex14 credential; the
network route is CLOSED with dated per-route evidence.  The L13 gate remains
the only key to the upper chain.  Reopen triggers unchanged.

## Thirteenth cycle addendum 6 (2026-12-04 ~19:05Z): FULL localhost service sweep (vortex14 escalation, user-priority)

Threaded connect-scan of ALL 65535 localhost ports (the earlier /proc/net/tcp
read was partial - it became unreadable in later sessions):
listeners = 22, 1111, 1840, 2220-2232 (all OTW game sshd ports), 4091,
4258, 4321, 5842, 8000, 30000-30002, 31046, 31518, 31691, 31790, 31960,
50001, 51790, 60917.
Identified by behavior:
- 5842 = vortex L0's random-bytes service (already solved level).
- 4321 = vortex15's phrack search daemon ("100 phrack search daemon").
- 4258 = vortex20's helper (connects then DUMPS /proc/self/maps of
  /vortex/vortex20 - an info service for that level).
- 4091 = "Password: " gated; rejects empty/test/vortex14/vortex13/L12-pw.
- 30000 = BANDIT L14's password-submit service - ANSWERED "Correct!" to
  bandit14's password WITH vortex13's session: all games share ONE host and
  services do not check which account connects.
- 50001/51790 = password-gated, "Wrong! Please enter the correct current
  password." for every candidate (all games' passwords tried, with and
  without pincode suffix).  Variant of bandit L24's service phrasing.
- 31046/31518/31691/31790/31960 = lab-wide echo infrastructure (identical
  ports on the drifter box; natas L16's SSL port 31790 included).
- 1111/1840/8000: accept then close/silence; 60917: RST.
NO vortex14 "Bad Encryption" service is reachable: the higher-level vortex
services that ARE reachable (L15 phrack, L20 helper) require their own
levels' context/credentials.  Structural fact recorded: the single shared
host runs every game's services; a service reachable without its level's
credential would be a cross-game escalation, and none was found - the
bandit service answering from vortex13's session is by design (its own
password is the auth).  Route closed with dated evidence; L13 gate remains
the only key to vortex14.

## Thirteenth cycle addendum 7 (2026-12-04 ~19:45Z): vortex14 crypto deep-dive - every port classified, 4321 fully characterized

Supervisor/user-directed deep-dive. EVERY open port from the fullscan is now
behaviorally classified (batched probe, bytes([10]) payloads per gotcha t):
- 22 sshd (banner SSH-2.0-OpenSSH_10.2p1)
- 1111, 1840, 8000: no banner, silence-or-close after LF (silent infra)
- 2220-2232: OTW game sshd ports
- 4091: "Password: " gate; WRONG PASSWORD for empty/test/vortex14/vortex13/L12-pw
- 4258: vortex20 helper - full /proc/self/maps dump of /vortex/vortex20 (info service)
- 4321: vortex15 phrack search daemon - FULLY characterized below
- 5842: vortex L0 service - 16 random bytes on connect, "bzzzt, wrong" on LF
- 30000: bandit24-style password service ("Wrong!..." for wrong pw, "Correct!"+next-pw for bandit14's)
- 30001: TLS service (x15x03x03 record on connect = bandit L15's s_client port)
- 30002: bandit25 pincode checker ("I am the pincode checker for user bandit25")
- 31046/31691/31960: lab-wide echo (drifter cross-match)
- 31518/31790: echo/silent (31790 = natas L16 SSL port)
- 50001/51790: "Wrong! Please enter the correct current password." for every
  candidate (all games' passwords, pw+pin formats)
- 60917: RST-on-connect
No service presents encrypted traffic transcripts (> < notation): the vortex14
"Bad Encryption" service is NOT among the listeners.

4321 (vortex15 phrack daemon) deep-dive:
- Protocol: 100- banner, 200- multiline responses, 400- errors. Commands:
  HELP/QUIT/LIST/SEARCH/STORE <name> <length>+data/DELETE <name>/RETRIEVE <name>.
- CRITICAL mechanic: the article index is PER-CONNECTION in-memory. STORE then
  RETRIEVE works ONLY on the same connection; across connections everything is
  "not found" (even immediately after a successful store).
- RETRIEVE is NOT a file reader: /etc/passwd, /etc/vortex_pass/vortex14,
  /etc/vortex_pass/vortex13, absolute and traversal paths all return
  "400 Article is not found" - identical response, no existence oracle. The
  daemon stores bytes in memory keyed by arbitrary name; no filesystem access.
- Robustness: 500-byte name accepted (no visible name overflow); negative
  length rejected ("400 Unable to allocated requested memory" - malloc-checked);
  declared-length underflow WEDGES the connection (daemon reads exactly the
  declared byte count) - not a crash. The daemon is L15's own challenge
  (likely heap overflow of the stored article); attacking it is L15's solve,
  NOT a vortex14 bypass - and any shellcode win would run as the daemon's uid,
  yielding at most that level's pass file, not vortex14's.

VERDICT: every port classified, no vortex14 service, no credential-free route.
Remaining levers: IRC admin reply (monitored), kernel change, or 0-day.

ADDENDUM 8 (2026-12-04 21:10Z): ADMIN REPORT SENT (operator, from host).
- Email to staff@smashthestack.org fired by the operator from the host at
  ~21:05-21:10Z: the full vortex13 report (OTW-ADMIN-REPORT-vortex13.md).
  Container could not deliver it: port-25 egress blocked container-wide
  (all MXes timeout), submission ports open but credentialless, the
  smashthestack.org web contact form is decorative (no action, no handler).
- IRC outreach the same day: 1 channel ask + 3 DMs (eltt0s, stacky) - no
  reply in ~12 min of windows; channel was live both times.
- REPLY WATCH: monitor replies to the operator's inbox; any admin response
  (rebuild offer, status confirmation, request for notes) reopens the vortex
  queue immediately. If no reply: re-probe via IRC each queue pass, email
  re-send after ~1 week (2026-12-11) with a short follow-up line.

ADDENDUM 9 (2026-12-05 23:55Z): LAB HOST REBOOTED ~23:21Z (uptime 30min at 23:52).
Supervisor-reported + live-verified. Reopen triggers re-checked post-reboot, ALL
UNCHANGED: kernel 7.0.0-1014-aws; vortex13 size 15200 / mtime Oct 25 (readable perms
from vortex16 deny md5, stat confirms no touch); vortex16 md5 28a3d851 unchanged;
OTW page still "27 levels", no redeploy notice. Verdict: infrastructure maintenance,
NOT the 27-level redeploy; L13 park stands. The L16 pump chain lost its in-run
progress (3 workers + /tmp/pw logs wiped by the reboot); pump_loop self-relaunched
- grinding continues.
