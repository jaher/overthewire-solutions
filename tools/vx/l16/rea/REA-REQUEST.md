# REA decompile request — vortex15 + vortex16 (2026-12-05, for Rule-7 readable transcripts)

Supervisor: please run REA 7.0.0 + Ghidra 12.2 (linux_arm_64 engine, x86-32 target) on the
two binaries below and deliver **verbatim + readable** decompiles of the listed functions
(generic identifiers mapped to semantic names per the new transcript standard).

## Binaries (staged in this directory, pulled live from vortex.labs.overthewire.org)

### vortex15  (15068 bytes, md5 5c53e2fcf42e2ddbbf3565fa2f4efed3, /vortex/vortex15)
Level 15 "Weak Encryption". Functions to decompile: **main** (argc/argv handling:
usage, key validation A-Z, encrypt/decrypt dispatch), and whatever the disassembly
names the cipher core (expected: `cipher[i] = key[i%8] ^ (~plain[i])` loop).
Needed for: the L15 transcript's payload-construction narration (why the tar.Z magic
yields the key prefix ZQS) and the readable-RE pass.

### vortex16  (19800 bytes, md5 28a3d851d74e9192f02da438804f8b19, /vortex/vortex16)
Level 16 "The BOFH". Functions to decompile: **main** (the MD5 bit-match loop,
read(0,buf,16), count>=100 win branch, setresgid/setresuid(e,e,e), execlp),
**genkey** (/dev/urandom reads, srandom, the burn loop `i < (seed & 0x4f)`,
charset[random()%91]), and **MD5** / **MD5_Init** / **MD5_Transform** (public-domain
md5.c - confirm stock vs tampered). Needed for: the L16 transcript's vulnerability
class explanation (32-bit-seed key space vs the Hamming-distance search) and the
readable-RE pass.

## Output format
For each function: the verbatim Ghidra decompile PLUS the readable version with
semantic renames (e.g. `local_78` -> `charset`, `uVar2 & 0x4f` -> `burn_count`),
idiomatic control flow restored, security semantics annotated per step
(the same style as the vortex13 REA decompile delivered 2026-12-05).
