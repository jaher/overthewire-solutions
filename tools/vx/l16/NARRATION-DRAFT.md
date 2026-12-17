# L16 narration draft (fill numbers/password/sync from the real cast post-win)
S0 goal: Vortex level sixteen, "The BOFH". Name the class UP FRONT: this is not a
  memory bug - it is a BRUTE-FORCE-ORACLE level. The binary holds a random
  16-char key, MD5s it, and lets us submit 16-byte guesses, telling each time
  how many of the 128 hash BITS match. 100 bits right -> it drops to a vortex17
  shell. Teach the math: a 128-bit hash with a 100-bit acceptance threshold is
  NOT a 2^128 search - the expected number of guesses is about 2^34.09, roughly
  18.3 billion (P(Bin(128,0.5)>=100)=5.48e-11, 6.36 sigma above the mean of 64),
  because any guess independently matches each bit with probability one half;
  at ~190k guesses/s aggregate that is ~18.5 h median.
S1 recon: the filesystem forensics. ls -ld of /tmp, /dev/shm, /var/tmp, $HOME,
  /run/user/5016 - read the permission strings aloud: /tmp lost its o+X in the
  Dec-7 hardening (drwxrwx-wt: we can create... no - w without x cannot even
  create), shm and var-tmp are root-only, home is read-only. /run/user/5016 is
  the systemd per-user directory: mode 700, owned by us, on a tmpfs - the one
  place we can compile and execute. LESSON: on a hardened grid, the writable-
  AND-executable surface is itself a recon target.
S2 binary analysis: objdump of genkey and main. genkey: open /dev/urandom, read
  s1, srandom(s1), read s2 SAME buffer, burn random() (s2 & 0x4f = 0..79)
  times, then 16 chars of charset[random()%91]. main: hash_a=MD5(key); read(0,
  buf,16) must return EXACTLY 16; hash_b=MD5(buf); count = bits-equal over 128;
  >=100 -> write "WON!", setresgid+setresuid(e,e,e), execlp("sh"). Miss: the
  count goes to stdout+stderr and the loop reads again - SAME key all process
  life. The oracle leaks the EXACT count, and the key never rotates: that is
  the design flaw that makes a persistent grinder profitable.
S3 dead ends (the part a clean solve never shows): host-side grind impossible
  (target hash never leaves the process); time-seed impossible (urandom);
  glibc-state recovery impossible (outputs never observable); oracle is
  non-directional (exact count, but each guess is independent - no gradient to
  climb); burn count secretly doubles the space. Verdict: the pump brute IS the
  mechanism; every clever alternative was evaluated and closed with evidence.
S4 exploit design + vi session: g16.c in vi on the machine. Byte-level design
  choices, each with its WHY: (a) guess pool 0x01-0x08 + 0x80-0xff - NUL-free,
  newline-free, metachar-free so the post-win shell can safely consume the
  flooded backlog as not-found noise; (b) the win/miss reply is unambiguous:
  a count is at most 128 so its 4th byte is 0x00/0x01, while "WON!" ends in
  0x21; (c) drain thread eats count replies (pipe bandwidth) and sniffs WON!;
  (d) the password cannot be exfiltrated to a file - the win shell runs as
  vortex17 which can write nowhere vortex16 can read - so the grinder pumps the
  shell's stdout back through the pty; the password is printed twice because
  one in-flight drain read can eat a chunk.
S5 build + launch + watcher: gcc in /run/user/5016; FOUR grinders (independent
  keys = four parallel lottery tickets); a watcher loop heartbeats each log's
  last line every 60s (rate evidence: quote the real progress numbers) and
  breaks only when GRIND-PW-DONE appears, then cats the winner. The tmux dead
  end: tmux exists on the box but dies with the systemd user scope at logout -
  verified live - so the honest shape is ONE persistent channel.
S6 the win: the real numbers - total guesses, elapsed, rate - and the password
  on screen. uid=5017.
S7 verification + checklist: fresh ssh as vortex17 with the earned password,
  id shows uid 5017. Transferable checklist: (1) quantify the oracle's
  acceptance math before grinding; (2) count the parallel-ticket budget; (3)
  make every guess byte inert to the shell you hope to spawn; (4) decide the
  exfil channel BEFORE the win (uid boundaries); (5) keep rate telemetry so
  the expected-time estimate stays honest; (6) clean teardown (kill grinders,
  clear logs). 
