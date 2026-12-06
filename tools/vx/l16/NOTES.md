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
git add tools/vx/l16/NOTES.md && git commit -m "L16 clever-alternatives evaluated: none apply (secret target hash, urandom seeds, no observable outputs, non-directional oracle); pump is the mechanism; live sanity check confirms oracle works. Mechanics documented. Co-Authored-By: Claude Code <noreply@anthropic.com>" && git log --oneline -1
