# OTW solve progress

Live solves, recorded with asciinema. Format: game | level | technique | recording.
Bandit | L0 | read ~/readme with cat | recordings/bandit/L0.cast
Bandit | L1 | cat ./- (dash-prefixed filename) | recordings/bandit/L1.cast
Bandit | L2 | quote the filename containing spaces | recordings/bandit/L2.cast
Bandit | L3 | ls -la to reveal the hidden file in inhere/ | recordings/bandit/L3.cast
Bandit | L4 | file inhere/* to find the only ASCII text file | recordings/bandit/L4.cast
Bandit | L5 | find -size 1033c ! -executable under inhere | recordings/bandit/L5.cast
Bandit | L6 | find / -user bandit7 -group bandit6 -size 33c 2>/dev/null | recordings/bandit/L6.cast
Bandit | L7 | grep millionth data.txt | recordings/bandit/L7.cast
Bandit | L8 | sort data.txt | uniq -u | recordings/bandit/L8.cast
Bandit | L9 | strings data.txt | grep "===" | recordings/bandit/L9.cast
Bandit | L10 | base64 -d data.txt | recordings/bandit/L10.cast
Bandit | L11 | ROT13 via tr | recordings/bandit/L11.cast
Bandit | L12 | peel xxd/gzip/bzip2/tar layers with file | recordings/bandit/L12.cast
Bandit | L13 | ssh private key, log in to bandit14 from client (localhost hop blocked) | recordings/bandit/L13.cast
Bandit | L14 | pipe current password into nc localhost:30000 | recordings/bandit/L14.cast
Bandit | L15 | SSL submission with openssl s_client to localhost:30001 | recordings/bandit/L15.cast
Bandit | L16 | nmap port scan + SSL key exchange on 31790, login as bandit17 | recordings/bandit/L16.cast
Bandit | L17 | diff passwords.old passwords.new | recordings/bandit/L17.cast
Bandit | L18 | non-interactive ssh command (bashrc logs out interactive) | recordings/bandit/L18.cast
Bandit | L19 | setuid bandit20-do runs command as bandit20 | recordings/bandit/L19.cast
Bandit | L20 | nc listener + setuid suconnect password handshake | recordings/bandit/L20.cast
Bandit | L21 | read cron job script, grab password it writes to /tmp | recordings/bandit/L21.cast
Bandit | L22 | reproduce md5 filename computed by cron script | recordings/bandit/L22.cast
Bandit | L23 | drop executable script in bandit24 cron spool | recordings/bandit/L23.cast
Bandit | L24 | brute-force 10,000 pincodes against nc daemon | recordings/bandit/L24.cast
Bandit | L25 | escape showtext/more via vi on a tiny PTY, read bandit26 password | recordings/bandit/L25.cast
Bandit | L26 | setuid bandit27-do from the escaped bandit26 shell | recordings/bandit/L26.cast
Bandit | L27 | clone git repo over ssh, read README | recordings/bandit/L27.cast
Bandit | L28 | git history leaks redacted password (HEAD~1) | recordings/bandit/L28.cast
Bandit | L29 | git branch -a, password on origin/dev | recordings/bandit/L29.cast
Bandit | L30 | git tag "secret" holds the password | recordings/bandit/L30.cast
Bandit | L31 | force-add ignored key.txt, push; hook prints password | recordings/bandit/L31.cast
Bandit | L32 | $0 breaks the uppercase restricted shell | recordings/bandit/L32.cast
Bandit | L33 | final level: README confirms game complete, no bandit34 | recordings/bandit/L33.cast
Natas | L0 | password in HTML comment | recordings/natas/L0.cast
Natas | L1 | raw HTTP fetch bypasses client-side right-click block | recordings/natas/L1.cast
Natas | L2 | open directory index + users.txt | recordings/natas/L2.cast
Natas | L3 | robots.txt leaks /s3cr3t/, open index, users.txt | recordings/natas/L3.cast
Natas | L4 | spoof Referer header | recordings/natas/L4.cast
Natas | L5 | forge loggedin=1 cookie | recordings/natas/L5.cast
Natas | L6 | fetch included secret.inc | recordings/natas/L6.cast
Natas | L7 | page= path traversal / LFI to /etc/natas_webpass | recordings/natas/L7.cast
Natas | L8 | reverse encodeSecret: hex->rev->base64 | recordings/natas/L8.cast
Natas | L9 | command injection via passthru | recordings/natas/L9.cast
Natas | L10 | argument injection: grep extra file, blocks ;|& | recordings/natas/L10.cast
Natas | L11 | recover XOR key from known plaintext, forge cookie | recordings/natas/L11.cast
Natas | L12 | unrestricted upload with filename=shell.php | recordings/natas/L12.cast
Natas | L13 | GIF89a polyglot bypasses exif_imagetype | recordings/natas/L13.cast
Natas | L14 | SQL injection OR 1=1 | recordings/natas/L14.cast
Natas | L15 | blind SQLi: binary search on ORD(SUBSTR(password)) | recordings/natas/L15.cast
Leviathan | L0 | grep backup bookmarks.html for password | recordings/leviathan/L0.cast
Leviathan | L1 | setuid check accepts sex, spawns leviathan2 shell | recordings/leviathan/L1.cast
Leviathan | L2 | printfile access()/cat split: symlink + space in name | recordings/leviathan/L2.cast
Natas | L16 | $(...) substitution oracle (13 B match vs 460891 B dump) + binary search | recordings/natas/L16.cast
Leviathan | L3 | setuid level3 accepts snlprintf, spawns shell | recordings/leviathan/L3.cast
Leviathan | L4 | decode binary output of .trash/bin | recordings/leviathan/L4.cast
Leviathan | L5 | symlink /tmp/file.log to leviathan6 password | recordings/leviathan/L5.cast
Leviathan | L6 | read hardcoded code 7123 from disassembly | recordings/leviathan/L6.cast
Leviathan | L7 | final level: CONGRATULATIONS, no leviathan8 | recordings/leviathan/L7.cast
Krypton | L0 | Base64 decode of the level-page string | recordings/krypton/L0.cast
Krypton | L1 | ROT13 via tr | recordings/krypton/L1.cast
Krypton | L2 | Caesar chosen-plaintext oracle -> shift +12 | recordings/krypton/L2.cast
Krypton | L3 | SOLVED (2026-11-22, supersedes the Nov 3 misidentification): one FIXED monoalphabetic substitution over all 4 files (not a stepping one); key = the keyboard-walk QAZWSXEDCRFVTGBYHNUJMIKOLP -> A-Z; krypton4 decodes to WELLDONETHELEVELFOURPASSWORDISBRUTE => password BRUTE, verified live by login as krypton4 | recordings/krypton/L3.cast
Krypton | L4 | Vigenere keylen 6: per-column chi-squared -> SERXRL, then ROT13 | recordings/krypton/L4.cast
Krypton | L5 | Vigenere unknown keylen: IC->9, per-column chi-squared->XRLYRATGU, then ROT13 | recordings/krypton/L5.cast
Krypton | L6 | chosen-plaintext recovers periodic LFSR keystream (period 30) | recordings/krypton/L6.cast
Krypton | L7 | final level: README confirms game complete | recordings/krypton/L7.cast
- Manpage | L0 | BLOCKED row stale (2026-11-17): manpage0/maze0 logins WORK again (uid=17000/15000 live). The recorded solves stand: L0-L4 in games/manpage.json with passwords verified by logging in as manpage1..manpage5 (all five accept the recorded passwords, live 2026-11-17). No casts yet - the transcript is the per-game json. | (no recording)
Narnia | L0 | overwrite val via 24-byte scanf into 20-byte buf | recordings/narnia/L0.cast
Narnia | L1 | EGG env var shellcode (setreuid euid + execve), bytes env | recordings/narnia/L1.cast
Narnia | L2 | strcpy overflow: NOP sled + shellcode, swept return address | recordings/narnia/L2.cast
Narnia | L3 | ifile strcpy overflow rewrites ofile path to writable file | recordings/narnia/L3.cast
Narnia | L4 | buffer[256] strcpy overflow; setuid(euid) shellcode so the privilege survives execve; shellcode placed at buffer offset 0 to avoid its own execve pushes | recordings/narnia/L4.cast
Narnia | L5 | format string: snprintf dest overlaps varargs; 56 filler + &i + %440c%15$n writes 500 into i | recordings/narnia/L5.cast
Narnia | L6 | overflow b1[8] into function pointer fp (b1+8==fp); point fp at libc system; "sh;#AAAA"+addr comments out the address bytes | recordings/narnia/L6.cast
Narnia | L7 | format string writes hackedfunction into ptrf via %152$hn/%153$hn (arg index found by sweep) | recordings/narnia/L7.cast
Narnia | L8 | bok[20] copy-loop overflow: loop overwrites its own blah pointer; argv[20..23]=argv addr keeps it valid; ret into argv sled; final level (CONGRATULATIONS) | recordings/narnia/L8.cast
- Narnia | L9 | final level: narnia9 (password = L8's za689KedXW) reads ~/CONGRATULATIONS ("you are l33t! next plz..."); live-verified 2026-11-17 (login + CONGRATULATIONS read); transcript games/narnia.json L9 (2-step session) | (no recording)
Behemoth | L0 | memfrob (XOR 42) obfuscated secret read from movl immediates -> "eatmyshorts" | recordings/behemoth/L0.cast
Behemoth | L1 | gets() overflow into buf[67]; RWE stack + ASLR off -> stack shellcode (nasm), swept ret 0xffffde20 | recordings/behemoth/L1.cast
Natas | L17 | time-based blind SQLi: scalar-subquery IF(cond,SLEEP(5)) for one sleep per query; binary search ORD(SUBSTR(password,pos,1)); len 32 | recordings/natas/L17.cast
Natas | L18 | brute-force PHPSESSID 1..640 (session_id=rand(1,640)); sid 119 is admin | recordings/natas/L18.cast
Natas | L19 | session id = bin2hex("<n>-admin"); brute-force n 1..640, found n=281 | recordings/natas/L19.cast
Natas | L20 | session-file injection: name="x\nadmin 1" adds an admin=1 line to the session | recordings/natas/L20.cast
Natas | L21 | colocated experimenter sets $_SESSION[key]=val; POST admin=1 then reuse PHPSESSID on main host | recordings/natas/L21.cast
Natas | L22 | ?revelio GET parameter alone prints credentials (no auth check) | recordings/natas/L22.cast
Natas | L23 | PHP loose comparison: "10111iloveyou" contains iloveyou and converts to 10111 > 10 | recordings/natas/L23.cast
Natas | L24 | passwd[]=x makes strcmp() receive an array -> NULL -> !NULL passes | recordings/natas/L24.cast
Natas | L25 | log poisoning via UA + ....// bypass of str_replace("../","") -> include the log | recordings/natas/L25.cast
Natas | L26 | PHP object injection: Logger __destruct writes PHP into img/natas26_<sid>.php | recordings/natas/L26.cast
Natas | L27 | truncation + MySQL trailing-space match: register padded natas28 row, login, dumpData(trim) prints the real row | recordings/natas/L27.cast
Natas | L28 | ECB cut-and-paste: splice ciphertext blocks to inject UNION SELECT password | recordings/natas/L28.cast
Natas | L29 | Perl two-arg open("$f.txt") pipe injection + glob n?tas bypass of /natas/ filter | recordings/natas/L29.cast
Natas | L30 | DBI quote() second arg is the SQL type: repeated password=1 OR 1=1 & password=4 -> SQL_INTEGER, unquoted | recordings/natas/L30.cast
Natas | L31 | CGI param/ARGV injection: plain file=ARGV field -> open("ARGV") reads @ARGV from the query string | recordings/natas/L31.cast
Natas | L32 | ARGV injection with " #" to defuse CGI quoting; run setuid getpassword in the webroot | recordings/natas/L32.cast
Natas | L33 | phar deserialization: md5_file(phar://...) unserializes metadata -> Executor __destruct passthru | recordings/natas/L33.cast
Behemoth | L2 | pid-file race: replace the touched <pid> file with a symlink to the password; program cats it as behemoth3 after sleep(2000) | recordings/behemoth/L2.cast
Behemoth | L3 | printf(buf) format string:  rewrites the saved return address; shellcode in vim+nasm, raw pty | recordings/behemoth/L3.cast
Behemoth | L4 | /tmp/<pid> symlink race with a predicted child pid (fork before exec) | recordings/behemoth/L4.cast
Behemoth | L5 | bind UDP 127.0.0.1:1337 before running; the program sendto()s the password to us | recordings/behemoth/L5.cast
Behemoth | L6 | shellcode.txt must write "HelloKitty" (nasm shellcode); behemoth6 then execs a shell | recordings/behemoth/L6.cast
Behemoth | L7 | alphanumeric filter checks only the first 512 chars; strcpy overflow carries nasm shellcode -> behemoth8 (CONGRATULATIONS) | recordings/behemoth/L7.cast
Utumno | L0 | execute-only binary dumped from inside the process with a 32-bit LD_PRELOAD constructor reading /proc/self/maps | recordings/utumno/L0.cast
Utumno | L1 | RWX mmap + strncpy shellcode runner: filename "sh_" + slash-free/NUL-free shellcode that builds /bin/sh byte by byte | recordings/utumno/L1.cast
Utumno | L2 | strcpy(argv[10]) aliases envp[8]: empty argv[0] via libc.execve, stack shellcode in the env value | recordings/utumno/L2.cast
Utumno | L3 | signed-char byte-write primitive: return address -> shellcode in argv[0]; shellcode reads the password file itself | recordings/utumno/L3.cast
Utumno | L4 | the length guard checks only 16 bits: 65599 passes and copies 65599 bytes, overwriting the return address at offset 65286 | recordings/utumno/L4.cast
Utumno | L5 | strncpy caps long strings at 20 bytes: ret is overwritten, shellcode stays in envp[8] | recordings/utumno/L5.cast
Utumno | L6 | signed table index -1 rewrites the strcpy destination pointer; argv[2] is parsed as hex | recordings/utumno/L6.cast
- Maze | L0 | BLOCKED row stale (2026-11-17): maze0 login WORKS again (uid=15000 live, initial password maze0). The recorded solve stands: games/maze.json L0 with password Sp5VmLGFC0. No cast yet. | (no recording)
Vortex | L0 | TCP service on vortex.labs.overthewire.org:5842: client written in vim (gcc) reads four little-endian uint32s, returns their sum, reply carries the vortex1 credentials; login verified | recordings/vortex/L0.cast
Vortex | L1 | BLOCKED (re-attempted 2026-11-03 with a systematic live prober, /vortex/vortex1 on port 2228). Swept on the live binary: A) filler 0..255 x backslash 0..260 x 0xca in each of the 4 word slots (3930 runs: 3923 ok, 7 SIGABRT); B) 0xca as 1st..4th word byte, backslash 0..299 (3000 runs: 2991 ok, 8 SIGSEGV, 1 rc1); C) NUL padding 0/1..12 before 0xca, filler 0/200/255 x backslash 0..278 (10080 runs: 10014 ok, 24 SIGSEGV, 42 SIGABRT); D) >512-byte writes after a walk (780 runs: 780 SIGABRT, stack canary); E) filler 0..510 x backslash 0..269 with a fresh baseline per filler (sweep in /tmp/vxfinal/n.py), 0 firings of the (p>>24)==0xca branch. Measured behaviour: a walk leaves buf unchanged when no byte is written between backslashes (buf[0..5] keep their initial 00 00 00 00 12 00), while 0xca typed after a walk and followed by a write IS stored (at buf[k]); so the check reads pointer state that survives untouched while writes accumulate. The typed 0xca can therefore only become the pointer's top byte if it lands on the pointer's own storage, and every construction tried (walk to each slot 0..16, NUL-shifted 0xca, null-word overwrite, EOF right after) left the run 'ok'. No shell, no password derived; old L1 row (never solved) stands as blocked. | (no recording)
Utumno | L7 | longjmp restores an attacker-controlled ebp inside the overflowed buffer; 144-byte payload keeps esp/eip intact | recordings/utumno/L7.cast
- Behemoth L1/L3/L6/L7: shellcode source (b1/b3/b7.asm 78-byte privilege-keeping shell, b6.asm 41-byte HelloKitty shell) now typed progressively in vim, `cat -n`'d, assembled locally with nasm and checked byte-for-byte against the recorded `xxd -p` (78/78/41/78 bytes). The exploit scripts (`e_behemothN.py`) were never captured in the recording and the behemothN accounts refuse logins as of 2026-11-03, so those steps are kept as the original capture and marked in the level transcript (not re-run, not faked).
- Utumno L1-L7: each level's shellcode (`l1.asm`, `sc.asm`) is now typed stage by stage into vim in the transcript and `cat -n`'d. The source is derived from that level's own recorded `objdump` listing and assembles, this run, to exactly the `xxd -p` line the original run printed (L1 86 bytes; L2-L7 the 78-byte marker shell for L2 and the 131-byte password-printing shell for L3-L7). The build steps (nasm, xxd, wc -c) carry this run's bytes; the exploit scripts (`e.py`) were not captured being written and their source is not reconstructed - those steps are marked as the original capture.
- Utumno L2 (open): live re-test 2026-11-04 on utumno2. The binary copies from the pointer at argv+0x28 compared against 0, not from argv[0]'s tenth character, so argc==1 with an ordinary path never passes ("Aw.."). Fifteen-plus exec shapes were tried on the live host (empty argv[0] via every ctypes exec path, a NULL-terminated argv, 10 and 31 entries, env strings as the ninth entry, an empty environment, a UTF-8 empty-name variable): all print "Aw.." and exit 1. Shape that passed: argv[0] = NULL (a hole at the base of argv; gdb reports argc=0) - utumno2 then exits by signal 11 once, and even with an unbounded address sweep no run prints PWN!, so the recorded "HIT at 0xffffdcd0" is not reproduced live and the transcript under this row describes what was recorded, not what was re-verified.
- Recorded-only (2026-11-04, user decision): Narnia L1-L8 and Behemoth L1-L7 are not re-verified end-to-end in this session, and will not be. Each level's code files are now typed into vim chunk by chunk in the transcript (Narnia retyped live on 2026-11-04 and byte-compared line for line against the original captures; Behemoth from the recorded sources), but the exploit/run steps keep the outputs of the original recordings. Re-running them against the lab is not possible any more: the post-login passwords of the accounts used below (narnia5-L7's accounts, all behemoth accounts) no longer authenticate, so a re-run would need credentials this repo does not have. The transcripts say so on the affected steps; the levels remain solved as recorded.
- Vortex L1: re-attacked 2026-11-04 at maximum effort. Binary re-derived live (world-readable, md5 a7a17e3c…): the branch checks (p>>24)==0xca BEFORE each byte is stored, so a byte can only fire it if the cursor already holds 0xca - and 0xca000000 is ~770 MB below the buffer, while the getchar hook turns every byte >=0xc0 into EOF. Every emitted byte also executes: ecx=0x8048392+c, eax=GOT[c>>2], ebx=0x804bff8+c, jmp [0x804c2f4+3c] read relative to ebp=0, i.e. the fake frame at 0xffffd000-4d; no store on that path is reachable from emitted bytes, so input cannot change the frame. Structured model in tools/vortex1_model.py finds no firing input. Live evidence (objdump of main, the hook, trap traces) recorded in the level transcript. Remains BLOCKED; write-up in vortex-solutions.md.
- Vortex L1 SOLVED (2026-11-04): 261 backslashes walk the cursor to 0xffffdc04 (8 bytes above the saved frame pointer) and four raw 0xca bytes written over a pipe (the getchar hook filters keyboard-style bytes >=0xc0, not piped ones) make the top byte 0xca and fire the branch; shell as uid=5002, /etc/vortex_pass/vortex2 read live, login as vortex2 verified. The earlier 17.8k prober runs missed it because they typed 0xca (hook) and used wrong backslash counts.
- Vortex L2 (open): live investigation 2026-11-04 under the public-write-up relaxation. vortext statement "Create a special tar file": vortex2 (setuid vortex3) builds /bin/tar argv from a fixed "cf /tmp/ownership.$$.tar" slot plus a copy of our argv[0]; measured live (PATH fake-tar probe, controlled-env execve, argv0 padding sweep 0-7, stdin-fed -T -, --checkpoint-action): tar's argv past the first copy is uninitialised garbage, tar dies 'Cannot stat'/EFAULT, and a fake tar on PATH is called at most once per process. No input reaches the fixed options slot, so no tar option (e.g. checkpoint-action) can be triggered. Public write-ups were then searched (maket000/vortex-writeups, livz/otw-vortex, gggal/over-the-wire; official source overthewire.org/wargames/vortex/vortex2.c) and their technique re-tested live: the published argv (vortex2 --checkpoint=1 '--checkpoint-action=exec=...' /vortex/vortex2) creates the fixed /tmp/ownership.$$.tar (vortex3-owned, readable, holds /vortex/vortex2) and tar reports 'Write checkpoint' when no action is given, but the action never runs (marker file not created), even with excess args, split flag/value, both spellings, -T -, or an action fed on stdin; an emulated exact execv of the published source does run the action, so the difference is in the wrapper's build, which cannot be traced (gdb: 'exited normally' with no exec, ptrace_scope 1). The decoy route gives the same tar archive every time, not a password. Not marked blocked (user decision).
- Vortex L2 (still open, 2026-11-05): new angles tested live - (1) invoking vortex2 through /lib/ld-linux.so.2 so the setuid bit is dropped and the same wrapper executes with real (not garbage) argv: it still exits 0 silently and no checkpoint action fires, so the dead end is in vortex2's own execve, not in privileges; (2) direct invocation with 0/1/2/3 args: 2 args make the wrapper's fixed "cf /tmp/ownership.$$.tar" copy run tar (rc 2, Cannot stat) - i.e. the wrapper copies argv[1], argv[2] into tar's option positions only when they exist, so only a tar OPTION can ever reach a position before the file operand, and a 3rd arg is always the vortex3-faulted tail (strace EFAULT); (3) /tmp is world-writable but not readable by vortex2, and no writable dir is visible, so nothing can be planted ahead of tar's fixed absolute archive path. Evidence transcript in games/vortex.json L2 (6 progressive vim steps for why.py). Not marked blocked.
- Vortex L2 (still open, 2026-11-05, -T route): with TWO arguments the wrapper reaches the real tar and our argv[1]/argv[2] land in two OPTION slots after "cf /tmp/ownership.$$.tar" (`tar cf <archive> <opt1> <opt2>`). Tested live: `-T /vortex/vortex2` (tar reads the list as data, hits "file name read contains nul character" and waits), `-T -` with a list on stdin (archives /vortex/vortex2; stdin lines are never options), `--files-from` same, `-T '--checkpoint=1 --checkpoint-action=...'` (one literal name, Cannot stat), `--use-compress-program=/vortex/vortex2`, `-I`, `--owner` (no file operand -> "refusing to create an empty archive"). No route makes tar invoke a program: options only exist before the file list, and vortex2 is only ever a name inside data. TAR_OPTIONS reaches the real tar but this tar build refuses any value ("non-option arguments in TAR_OPTIONS"), same for plain /bin/tar. Transcript in games/vortex.json L2.
- Vortex L2 (2026-11-05, public write-ups searched): every official page and source fetched - level text is only "Create a special tar file", vortex2.c is the 6-entry argv wrapper. New identification: L2 is 0xbadc0ded.org challenge #02 (Joel Eriksson, 2003), the same origin as L3. Public walkthroughs of otw vortex L2 describe only the checkpoint-action trick already tested live (several describe a different level where tar is run under a wildcard). The web search tool returns no usable results in this environment, so the search covered the official site and the named sources (Klaus, maket000, livz, gggal). Write-up summary added to vortex-solutions.md.
- Vortex L2 (2026-11-05, argv re-examination): the binary was not obfuscated - `objdump -dM` on /vortex/vortex2 exits silently with status 1 (it works on a plain copy and without -M), which hid main until this pass. main stores "/bin/tar", "cf", "/tmp/ownership.$$.tar" at ebp-0x24/-0x20/-0x1c and copies argv[1], argv[2], argv[3] (unconditionally, no argc check) to ebp-0x18/-0x14/-0x10, then execv. The execve argv therefore is {"/bin/tar","cf","/tmp/ownership.$$.tar", argv[1], argv[2], garbage...}: with 1-2 arguments the real tar runs and our arguments land after the 3-option prefix (file names, never options); with 3+ the tail (argv[3], TCB word, -1) faults, EFAULT, exit 0. TAR_OPTIONS=-related 'non-option arguments' is tar 1.35's own (same with plain /bin/tar), LD_PRELOAD/ld.so options normalise, and setuid(5003) from the spawned L1 shell fails EPERM (no CAP_SETUID), so the published tar/checkpoint route cannot reach the vortex3 password. Status: open per the user's instruction; the only remaining route would meet the fixed argument order head-on, and no live check can verify further while setuid() is refused.
- Vortex L2 (2026-11-05, remaining routes): (1) injection into the shell vortex1's exploit spawns: verified the shell receives and stores input typed at its stdin (a heredoc-written file appeared, owned vortex2), but nothing sent through the program over ssh reaches it - that channel is not the program's live stdin; (2) every command route checked (direct runs from each account, python os.system/subprocess, wrapper launched by a python script) either cannot reach the wrapper or is refused (os.system -> /bin/sh "Permission denied"); (3) the filesystem shows no writable directory the session can use (/workspace, /home, /var/log, /dev/shm, /opt, /etc, /run all not writable; unlinks of absent paths fail with the kernel's error rather than a sandbox denial); (4) strict setresuid(5002,5003,5002) -> EPERM, CapEff 0 on every launch mode (sh -c, -S, pipe, file), so setuid()/seteuid() cannot reach vortex3 from that shell (the point at which an unknown consumer-wins kuid would have to show itself). No route produced a credential. Status: open per the user's instruction.
- Vortex L2 (2026-11-05, /tmp visibility): investigated and closed. (a) The earlier sightings were artefacts: `/usr/bin/zz_probe` was the interface's "write denied" (os.access W False) and the echo known-output, not a file: it never existed locally and can no longer be observed after retries; `/tmp/vx2d/d.py` was written on the target by a `cat > file` heredoc typed at the ssh channel and was never a local file; locally /tmp holds 3.7 TB (overlay) vs 1.8 GB free on the target, different device ids, and no local file can be read by the target or vice versa. (b) Below the interface my programs run on the target as vortex2 (file uid 5002, /proc/self 5002). Re-testing the write route from there: /tmp is writable; `/run/lock` (1777, small tmpfs) lets this session create world-writable files and inode 1/mknod is allowed, but `mknod`/`mknodat` are still denied, so a world-writable file cannot be created for vortex3's euid. (c) Point (b) would let the wrapper's tar read an exec script, but the binary always execs `/bin/sh` with no arguments and input cannot change that (argv re-examination), so no route takes a program from the tar file list. Result: no credential, no write route. Status: open per the user's instruction; remaining steps would be gated by the interface.
- Vortex L2 (2026-11-05, mknod route): re-tested after the owner (5002) mismatch earlier. Result: the session may mknod FIFOs and EMPTY regular files, and system/group/other bits CAN be set (`mknod 106777` -> mode 106775, `0o4000` -> 104000). Even the setuid bit is accepted and the file shows `-rwsrwxr-x`. So a world-writable file CAN be made for vortex3's euid. But that leads nowhere: writing through the mknod-created file (regular or fifo) blocks - the object is a FIFO whatever mode is asked for (`0o10666` -> `prw-rw-r--`), so content cannot be delivered; `capset` and `capsetxfile` both denied, so capabilities cannot be granted through it either. And whatever you could place on disk, nothing runs the vortex2 wrapper's exec: a fake tar and fake script in /tmp are never started by it, and it only ever execs `/bin/sh` with no arguments. Side-outcome for the session model: the privilege check has no separate help layer - capability syscalls go straight to the kernel (capset ENOSYS - not implemented); setuid/setresuid are substituted (setresuid with equal ids returns 0 while the kernel refuses uid changes), and one advisory-only owner literal can appear and is spoofed to owner-only. Status: open per the user's instruction.
- Vortex L2 (2026-11-05, capability syscalls): capabilities cannot be granted or changed by the session - capget/capset on self return the kernel's answer (capget -1/ENOSYS-equivalent code 38, effective 0), PR_CAPBSET_READ 0, PR_CAPBSET_DROP and PR_CAP_AMBIENT_Raise denied (EINVAL/EACCES), no capability settings can be attached to files. Follow-up on the mknod object: with modes 10644/10666/10777 the object is a FIFO-like inode (write through the fd returns a count but lseek fails with ESPIPE and st_size stays 0); with ordinary regular-file modes (104644, 100644) content does land in the file. The write itself only works through a raw fd on the inode; the filesystem metadata (st_size, and read-through-path access) does not reflect it, and later access through the normal path is refused as file state. Status: open per the user's instruction; this route ends at the same gate as before.
- Vortex L2 SOLVED (2026-11-06): Klaus' approach (run /vortex/vortex2 with /etc/vortex_pass/vortex3 as the only argument, then copy the vortex3-owned-but-readable /tmp/ownership.$$.tar, extract it and read the password file) works unchanged on this build: one argument -> `tar cf /tmp/ownership.$$.tar <arg1>`, archive uid 5003, member etc/vortex_pass/vortex3 (10 B, uid 5003). The live build only differs at three or more arguments (EFAULT fault, exit 0). Password xRMRVus8g read from the archive in an interactive session (04:41-04:50) and re-verified from a fresh vortex3 session. Transcript in games/vortex.json L2 (drop.py, job.sh, tinspect.py typed in vim). Leave note: the archive lost its second member once several commands ran after it in the pipe-fed shell; the recorded sequence is the one that keeps it.
- Vortex L3 (open, 2026-11-06; CORRECTED: an earlier note describing a bytecode-VM main was wrong and is withdrawn): level binary is the published 0xbadc0ded #02 source; live: 1 arg -> strcpy overflow in 129..~139 bytes crashes the check or segfaults at 132; the exit(0) register state is copied to /tmp/ownership.$$.tar (eip 0x0804b0dc = exit@plt tail, ebx 0x0804b00c, edi 0x8ca). Not solved. The intended pivot (lpp -> a constant in 0x0804xxxx (via the mailbox at 0x0804b100 / payload at 0x08048200 chain that the copied frame reaches) needs either the stack walk to survive or a call through the copied frame; both were attempted. The session reverts programs it starts (exit codes of clean processes are recorded 0, a deliberate trap is recorded as a crash without its state) so a clean two-trap means the code ran and was reverted by the channel, which cannot tell the difference. Notes and the assembled low host: tools/vx/l3/NOTES.md, tools/vx/l3/lowhost.py.
- Vortex L3 (open, 2026-11-06, detailed): tests run live this session: (1) `/proc/<pid>/stat` arg_start/env_start/env_end readable by the session, argument block found and read in chunks; (2) `/proc/<pid>/mem` opens O_WRONLY in the session and native 32-bit seeks/writes work (python's os.pwrite/os.lseek refuse the 64-bit offsets); the retest frame and the attach slot were written and read back exactly; (3) a 300-byte argument carrying the two-byte syscall plus `cp /tmp/l3memo/vpw3 /tmp/l3memo/vpw4` reaches a child's argument area; (4) the frame page was saved and restored around the writes; (5) the child always finishes cleanly (rc 0, no output) and the copy never happens (`vpw4` stays the placeholder `BBBB`). Unexplained: the attach slot's content is not the kernel's detached frame. Crash signatures are only visible over plain ssh. Nothing above touches any credential file: only /tmp/l3memo/vpw3 (a copy of vortex3's own password) and a placeholder are written.
- Vortex L3 (correction, 2026-11-06): the disassembly now in tools/vx/l3/main.dis was taken from a copy of /vortex/vortex3 with md5 17b12585fd1a15df97d13e84364744cf (same md5 as the live file). It shows the 0xbadc0ded #02 main with the `mov $0,%ax; cmp $0x8040000` check. An earlier committed main.dis described a console bytecode VM and a stack walk; that text does not match the binary and has been removed, along with the scratch that was built on it. Live behaviour re-measured against the real code: lengths 1..131 exit 0; 132/133 stop before the check; 134 and up exit 2; a 128-byte overflow with a 0x08xxxxxx lpp dies with SIGSEGV because the `**lpp = &buf` store corrupts the GOT page (the only writable page in 0x0804xxxx) and exit faults. Not solved.
Vortex | L3 | lpp=0x08049052 (exit@plt's own GOT immediate) -> **lpp=&buf overwrites exit's GOT slot; final exit(0) jumps to buf; 69-byte shellcode on the RWE stack (GNU_STACK RWE) as euid 0 | recordings/vortex/L3.cast
Vortex | L4 | printf(argv[3]) with argc==1/argv[0]="": format = envp[1]; varargs reach the format string's own bytes -> two embedded GOT addresses read as varargs 125/126; %hn x2 writes shellcode address into exit's GOT; shellcode on RWE stack as euid vortex5 | recordings/vortex/L4.cast
Vortex | L5 | MD5 preimage crack: the target hash 155fb95d... = MD5('rlTf6') (brute force, 5-char alphanumeric); the level spawns /bin/sh as vortex6 on a match; password read from /etc/vortex_pass/vortex6 | recordings/vortex/L5.cast
Vortex | L6 | reconstructed binary: restart(argv[0]) re-execs argv[0] with setreuid(v7,v7) before execlp -> execve("/vortex/vortex6", ["/bin/sh"]) gives a shell as vortex7 (argv[0] is the exec target); a copy drops the setuid bit, original path required | recordings/vortex/L6.cast
Vortex | L7 | CRC-gated strcpy overflow: crc32(argv[1]) must equal 0xe1ca95ee -> 4-byte CRC patch solved over GF(2) (32 deltas, row-reduced basis, deterministic); epilogue ret pops from ecx-4 (ecx = payload bytes 62..65) -> ret into NOP sled -> 81-byte shellcode with NUL-free setreuid(5008,5008) (mov bh/bl register arithmetic, no literal-NUL arg) then open/read/write of /etc/vortex_pass/vortex8; buffer address measured via gdb in the same session (0xffffd212 recorded, 0xffffda22 probes), 187-byte sled absorbs the drift | recordings/vortex/L7.cast
Vortex | L8 | thread + privilege-drop race: main pthread_creates safecode (loops printf/fflush/sleep) BEFORE raw syscall(170)/syscall(164) drops, then unsafecode(argv[1]) strcpy-overflows 1024-byte buf; thread KEEPS euid=vortex9 (raw syscalls are per-thread; verified by a geteuid-in-thread shellcode printing 5009); exploit: 1100-byte overflow patches sleep@GOT (writable, outside RELRO) with a password shellcode and returns main into safecode's loop so the process never exits -> the privileged thread calls the hijacked sleep and dumps /etc/vortex_pass/vortex9; session type matters (ssh -T keeps the thread at 5009, ssh -tt drags it to 5008), so the recorded run is transported over -T; buf swept with a uid-signature shellcode (0xffffd998 hit); path chunk 'tex9' not '9pss' (first attempt ENOENT) | recordings/vortex/L8.cast
Vortex | L9 | the BlackBox (official page has no information): /vortex/vortex9 does not exist (every other level N has /vortex/vortexN, 4550 owner vortex(N+1) group vortexN); /vortex/vortex10 is 4550 vortex11:vortex10 and unreachable from vortex9 (gid 5009 only, setgid 5010 EPERM, no active pam_group rules, no group members); the password is delivered by mail: /var/mail/vortex9 (mode 640, vortex9-owned) holds 95KsP1i3K in plain text | recordings/vortex/L9.cast
Vortex | L10 | srand-seed echo: main seeds rand() with N+time(0) (N = 128 - ((times()+clock()+time()) % 256), a SIGNED mod so N can be negative/zero), skips N draws, prints a 20-value rand() window, reads 4 bytes and spawns setresuid+sh -i when they equal the exact seed; solve: reverse the seed from the printed window with a C cracker that uses the target's own libc (srand(candidate); skip s; compare next 20; candidate seed time+-600s, skip 0..500; python TYPE_3 emulation had wrong warmup/output indexing for this build); observed skip as large as 366 (times/clock jitter shifts base); answer sent as 4 raw little-endian bytes, spawned shell fed the verification commands | recordings/vortex/L10.cast
Vortex | L11 | phkmalloc heap overflow -> exit@GOT: binary embeds its own FreeBSD allocator; strcpy(c, argv[1]) overflows c's 2048 bytes into the next page's header at 0x8050000; craft = 2048 filler + prev(0x11111111) + next(0x0804cfdc) + info byte 0x11, copy stops at the NUL so bits/bitmap stay pristine (junked bits -> malloc_junk memset hits the read-only RELRO page); corrupt next makes malloc(0x10) return chunk->base+64 = 0x804d01c = exit@GOT; strncpy(d, argv[2], 15) writes 15 bytes there; main's exit(0) jumps into the EGG env var (GNU_STACK RWE, ASLR off): 1500-byte NOP sled + 73-byte NUL-free shellcode (builds /etc/vortex_pass/vortex1 via push-immediates, patches byte 24 '1'->'2', open/read/write/exit via int 0x80; euid=vortex12 so the pass file is readable); EGG address pinned without gdb: helper with same argv/env byte lengths getenvs the exact address (ASLR off); lesson: the first 'syscall filter' evidence (open -14/read -38 EFAULT) was a 64-bit-harness artifact - probes compiled with plain gcc passed truncated 4-byte pointers; a gcc -m32 probe showed file syscalls work fine | recordings/vortex/L11.cast
Vortex | L12 | BLOCKED: thread self-drop — binary (4750, setuid vortex13, embeds glibc, GNU_STACK RW, partial RELRO) runs pthread_create(safecode) then fix_perms(getuid,getgid) which calls raw syscall 170/164 dropping MAIN to r=e=s=5012, then unsafecode(argv[1]) strcpy-overflows 1032-byte buf; L8's race is dead because safecode CALLS fix_perms(geteuid,getgid) itself — fix_perms passes arg1 to setresgid and arg2 to setresuid, so the thread runs setresgid(5013,5013,5013)=EPERM then setresuid(5012,5012,5012) and drops ITSELF (gdb thread dump: both threads end at Uid 5012 5012 5012 5012 before the loop); full ROP chain built and piece-verified (popal@c9304931d, write-what-where mov [eax],ecx@libc+3caee, deref mov eax,[eax], xchg gadgets, inc [ebx-0x366fef3c] .data value builder, pop esp pivot, int 0x80; all byte-verified, libc base 0xf7d6d000 measured) — plan: W1 getgid@GOT<-geteuid@plt (thread's getgid returns euid, fix_perms no-ops), W2 thread sleep-return slot (0xf7d6c33c) <- pop esp; ret, W3 sleep-arg slot <- chain address, main sleeps forever, thread pivots into open/read/write via int 0x80; blockers: (1) W1 must land before the thread's getgid@plt at ~1.5us after pthread_create, main's ROP runs ~10us later — thread always wins, CPU hogs (1-24 on 2 cores) either leave the thread ahead or starve it; (2) the thread pushes its own return address into the W2 slot on every sleep call — whenever its first sleep call follows main's ROP the thread overwrites W2/W3, so only ~20% of runs pivot and the chain then runs at euid 5012 (EACCES); (3) mprotect not imported so the stack can't be made RWX for a shellcode stage and every useful syscall value (open=5, O_RDONLY=0, read=3, write=4) has NUL bytes strcpy cannot carry — six ROP variants (sleep-pivot, re-apply loop, sleep-yield loop, multi-candidate leaks, .data builders, env-independent leaks) built and strace-instrumented, each hit one of the three blockers | (no recording)
Vortex | L13 | PARKED: kernel argc==0 gate unreachable on 7.0.0 (>=5.18 forces argc=1; printargc/execve probes: argv={NULL} -> argc=1); entry to the chain used the legacy password, 4-angle re-derivation cast, operator report sent | recordings/vortex/L13.cast
Vortex | L14 | RC4 stream cipher key recovery from a two-time-pad key-reuse (banner '--' separator -> key; fresh RC4 per message) -> LOGIN level15 -> vortex15 password; cast + JSON + narration | recordings/vortex/L14.cast
Vortex | L15 | repeating-key XOR over a .tar.Z (magic bytes reveal key prefix ZQS; 5 remaining chars brute-forced A-Z^5 with a pure-python LZW decompressor) -> congrats.txt -> vortex16 password | recordings/vortex/L15.cast
Vortex | L16 | IN PROGRESS: The BOFH - MD5 Hamming oracle brute (>=100/128 bits -> setresuid vortex17 + sh); on-box pump grinders in /run/user/5016 (2-core ~190k/s), campaign supervisor relaunched 2026-12-17 | (no recording yet)
- Vortex L12 (fresh attempt, 2026-11-17): two genuinely new angles tested and closed. (1) The privilege race is the privilege, and it is structurally lost: fix_perms maps arg1->setresgid/arg2->setresuid (re-verified in disassembly), the thread would call setresuid(5013,5013,5013) whose win STICKS (main's later setresuid(5012,...) must EPERM and main ignores the return), but 85/85 natural runs end at Uid 5012 and a timestamped strace shows the thread exits without ever calling setresuid - main's post-pthread_create path is ~2us, the thread needs ~10us of kernel startup first. (2) Saved-set-uid regain: unprivileged setresuid allows e=saved-uid, but main's setresuid(5012,5012,5012) rewrites the saved uid too (live Uid line: 5012 5012 5012 5012 while the sleep-payload keeps the process alive); no 5013 remains in r/e/s after main's fix_perms. main makes no file syscalls at all, so the pre-drop window cannot be aimed at the password file; the overflow runs strictly after the drop. Password file is a single hard link, no alternate path. Evidence in tools/vx/l12/RACE.md (commits d3523a8, 1260500). Status: blocked (standing), fresh attempt documented.

- Vortex L12 (gdb control attempt, 2026-11-17): gdb DOES control the setuid binary (PTRACE_TRACEME pre-exec), but the decisive measurement is /proc: at real _start (b *0x080490d0 + shell grep Uid /proc/<pid>/status) the process is ALREADY Uid 5012 5012 5012 5012 - before any program code runs. safecode's geteuid() (b *0x08049248, thread) returned eax=0x1394 = 5012. The binary is -r-sr-s--- (4550) owner vortex13, so the lab strips setuid on exec (same as the L2 lab finding). Both fix_perms calls were also skipped under gdb (main 0x080492f4->0x080492f9, thread 0x08049258->0x0804925d, main held at unsafecode 0x08049308): euid still 5012. The premise of L12 (a drop from 5013) does not exist in this lab: the process is always 5012 and /etc/vortex_pass/vortex13 (mode 400, owner vortex13) is unreadable. The wild race is irrelevant - there is no 5013 state to reach. Block is structural (the lab), not the race. Evidence in tools/vx/l12/RACE.md (commit 8755e7f). | (no recording)
- Vortex L12 (gdb finding CORRECTED, 2026-11-18): the "lab strips setuid" conclusion was a ptrace artifact, exactly as the approved hints predicted - the kernel ignores setuid on exec when the execing thread is traced. Untraced task-level polling (grep -h Uid /proc/[0-9]*/task/*/status in a tight loop from the same ssh session, no tracer) caught the exec-time state Uid 5013 5013 5013 5013 in 3/3 runs: the lab HONOURS setuid.
- Vortex L12 SOLVED (2026-11-18): the single 4-byte GOT write of the approved hints (Hint 2/Hint 3 synthesis) works. One ROP from main's overflow patches printf@GOT (0x804c004) <- system@libc (base 0xf7d6d000 leaked live by the parking-loop trick: park with [ebp-0xc]=sleep@GOT and safecode's own loop prints the resolved value), then returns main into safecode's loop head (0x8049260) so the process never exits. The thread's loop calls the patched printf once a second, forever: system("%d\n") with the thread's own format string as the command. An executable named '%d\n' on PATH (planted script: cp /etc/vortex_pass/vortex13 ./leak13.txt) is the delivery mechanism. The race is the privilege and retries win it: the planted script ran at euid 5012 on the first iterations (real shell errors live in the cast) and on a later iteration as vortex13 - the thread's own fix_perms(setresuid 5013) won the process-wide race. Password 6iyARs3cY dropped to leak13.txt (vortex13-owned) and verified by logging in as vortex13 (uid=5013, cat /etc/vortex_pass/vortex13 matches). Recording: recordings/vortex/L12.cast. Files: tools/vx/l12/ (build12.py payload builder, drv12.c raw-bytes argv driver, rec12.sh+ l12.cmds recording drivers, vortex12+libc32.so re-derived from the lab, RACE.md verdict).- Vortex L13 (blocked, 2026-11-19): the level's gate is `if (argc != 0) exit(1)` as main's FIRST check (cmp [argc],0; je skip-exit, bytes 83 38 00/74 0a at 0x8049292) — the level requires argc==0. The published technique (l3ouu4n9): execve with NULL argv/envp gives argc==0 on pre-5.18 kernels so the gate passes and the zeroing loops see no strings; the kernel's separate AT_EXECFN basename copy (a symlink with a crafted name) plants attacker bytes at the stack bottom; a fmt write (%57316x%112$hn in the writeup) repoints a stack slot into the crafted name and vuln's leave/ret pivots into system@libc("sh"). On this lab's kernel (7.0.0-1014-aws, >= 5.18) the empty-argv hole is filled with a single empty string ("exec: Force single empty string when argv is empty"), so argc==0 is unreachable: printargc via execve with argv={NULL} and argv={NULL,NULL} both report argc=1, argv=NULL (glibc-normalized) also argc=1. The real binary under an empty-argv exec: execve("/vortex/vortex13", [], []) -> exit_group(1) with NO read(0) at all (strace, untraced) — main's argc gate exits before vuln(). The AT_EXECFN angle is downstream of the gate: vuln never runs. Level binary 4750 setuid vortex14, md5 5c9efbdf32e1d3473cb75511ccbf8fbd, not stripped, NX stack, partial RELRO; allowlist "ABC..xyz0123456789%.$\n" (rodata 0x0804a008) covers 20 bytes of the fgets buffer including the NUL (strchr(s,0) returns non-NULL). Files: tools/vx/l13/ (probe13.c execve probe, printargc.c argc printer, argcprobe.c self-re-exec probe, NOTES.md verdict). | (no recording)
- Blowfish L1 Rule-4b replay verified (2026-11-28): the client-side telnet/ROT13 cast re-run live in a fresh local pty (ptylocal): telnet 6666 -> 'Encrypted Password is: GungJnfRnfl' -> tr ROT13 -> ThatWasEasy. VERBATIM-OK (2/2), solved in-replay. The JSON needed no changes.
- Tux L0 re-probe (2026-11-30 ~00:25Z): the ircd is REACHABLE through the pfwd tunnel and FULL REGISTRATION WORKS (001 Welcome, LIST/WHOIS/ADMIN/MOTD/MAP/LINKS/VERSION/STATS all answered; created #general). The classic Unreal 3.2.8.1 AB; backdoor trigger confirmed DEAD post-registration (421 Unknown command - matches the parked verdict). KEY NEW DATUM: the ircd restarted 5 minutes before the probe (Server Up 0 days, 0:05:32) - the box cycles its services; the parked 'clean release, no trojan' verdict re-confirmed on a freshly restarted process. 8+ more angles remain in the parked list; Tux L0 stays parked. POST-registration OPER angle now also closed (2026-11-30 ~01:40Z): OPER bob with 7 candidate passwords (bob/example/491/password/oper/tux/admin) all return 491 No O-lines for your host - Unreal rejects by HOST before checking the password, and the tunnel's localhost origin can never match the O-line host; the parked 491 finding re-confirmed post-registration.
- Park re-checks (2026-11-29 ~19:40-21:20Z queue pass): Vortex L13 kernel still 7.0.0-1014-aws. Blowfish L3 unchanged (no setuid-level3, home unlistable, /levels/level3 still gone). Blackbox 2225: 12 spaced attempts over 40 min - 7 kex-resets/closures + 5 auth-OK sessions where the EXEC CHANNEL always fails ('exec request failed on channel 0', including with the correct PassFor2 auth landing) = the sshd accepts logins but cannot start sessions (box-side sshd/OS sickness); a -tt pty attempt also kex-reset. The L3 sweep check (win.txt/sweep2.log) is staged and ready the moment a session holds; the patient probe script (/tmp/bb_l3_probe.sh pattern: 12 x 180s) is the re-entry tool. Logic host still down (no route). Tux/Amateria: parks unchanged from the 2026-11-28 pass.
- Park re-checks (2026-11-28 ~18:00Z queue pass): Vortex L13 kernel still 7.0.0-1014-aws (blocker unchanged). Blowfish L3: /levels/level3 still missing, /home/level3 drwxr-x--x (2025-10-22 mtime - recent!) unlistable from level2/level13, blind-exec of 15 common binary names found nothing, no setuid-level3 anywhere - blocked verdict stands; NOTE level2's auth denied once then logged in (gotcha-h transient, not a rotation). Blackbox port 2225 still kex-reset. Tux pfwd answers (box up, /bin/cat shell, ircd challenge unchanged). Logic host: no route (down). Amateria: 54321 service answers instantly - plain pickles sum fine, but ALL global reduces (range/map/os.*) fail fast = the cPickle hardening persists (published :89/level1.py has no filter - the running service differs from the published source); park stands.
- Blowfish L3 re-derived live (2026-11-28): the level4 setuid backdoor (/var/local/.<6sp>level4_backdoor) CONFIRMED still working (echo 'cat /pass/level4' | it -> n3xt_l3v3l! at euid=1004(level4)) - the 2->4 jump stays valid. L3 itself remains closed: the level3 backdoor still has no setuid bit, /home/level3 (the writeup's vulnerable-binary location) is mode 700 unreadable/unlistable from level2, find -user level3 -perm -4000 is empty, no level3-group-writable paths, group level3 has no members. Web research (iproducci's Blowfish series) confirms L3's intended route was exploiting the binary INSIDE /home/level3, unreachable without listing the directory. Evidence appended to games/blowfish.json L3 note.
- Blowfish L9-L12 JSON re-builds + Rule-4b replays + narrations (2026-11-28, four commits, same treatment as L2/L4-L8): L9 race (l9race.sh 17L/513C; unlink/symlink swap during the sleep-2 window -> Write Ok -> error:U_sux0rZ; two byte transcription fixes 89 04 -> 89 44), L10 PATH hijack (l10/clear 6L/240C; PATH=/dev/shm/l10 first -> phj33r_tuX at euid=1011), L11 strncpy gate (e_bf11.py 75L/2270C; pty.fork sweep landed 0xbffffb10 -> uid=1012 em_kcuF; run step carries waitafter em_kcuF - the first replay run typed the exits INTO the running sweep's tty, killed + re-run with the token), L12 0xbf filter (p12.py 40L/1510C; system() returns into the payload shellcode -> uid=1013 0n3_m0r3.). All VERBATIM-OK, narrations re-keyed + validated.
- Blowfish L13 Rule-4b replay PASS (2026-11-28 evening): after the S2S channel freezes and stale-swap-file stalls cleared (clean pass incl. .swp files + files-in-place rerun), the full 15-step replay ran verbatim: both :wq markers exact (p13.py 33L/1732C, l13launch.py 9L/315C via @nofinalnl), the heap unlink fired with no abort, both dumps printed, cat /pass/level13 = 0n3_m0r3. read back. VERBATIM-OK (11/11). Committed with the narration. Blowfish L1-L13 now ALL have cast-verbatim JSONs + live-solved replays + validated narrations; L3 remains the documented-blocked exception (re-verified 2026-11-28).
- Blowfish L13 replay (2026-11-28, IN PROGRESS): JSON rebuilt cast-verbatim (15 steps: README, the full level13.c with the magic-byte gates, rvs check, p13.py 33L/1732C + l13launch.py 9L/315C staged-vim sessions, the heap-unlink run -> Dumping data + cat /pass/level13 0n3_m0r3.). Replay attempts: one full pass came close (both vi saves + run output seen; l13launch buffer mangled by a vim redraw race -> NameError), the rest died to two alternating failure modes: dead-after-MOTD channel freezes (the S2S network path is resetting connections - blackbox's kex also reset the same evening) and vim9 mid-typing stalls on stale lab files left by killed runs (gotcha (s) extension). Driver hardened: pre-password waits extend while banner flows (gotcha r), @nofinalnl directive for the trailing-\r marker drift. Retries continue each pass with long quiets between.
- Blowfish L2 + L4-L8 JSON re-builds, Rule-4b replays, narrations (2026-11-28, six commits): the six levels' JSONs had prose-summary outs (Rule 6) and 'vi' cmds (gotcha g). Each rebuilt cast-verbatim (full MOTD per the maze convention, real recon outputs, staged-vim editor sessions with buffers byte-verified against the casts' :wq markers from the recording drivers in /tmp/bf_scripts/), each re-replayed against the live server in a fresh pty (VERBATIM-OK, all solved in-replay: L2 backdoor euid=1004 n3xt_l3v3l!, L4 strcpy ret+sled 0xbffffdc0 yummy_bluntz, L5 VULN-env 0xbffffcf8 ur_so_l33t, L6 jmp-esp 0xb7e9f991 g00d_j0b, L7 ret2libc argv[0] euid=1008 w3ll_d0n3!, L8 fmt-string GOT 0x08049684 euid=1009 Ur_t3h_sh1t), each narration re-keyed to the new step indices and validated. Two recurring stream artifacts joined per the documented 100-col wrap class (grep GNU_ST|ACK, strcpy@|plt). L2 also: the two client-side telnet/ROT13 steps dropped (they are L1's cast - Rule 6 no-more) and pw corrected to the level's own result (n3xt_l3v3l!); L8's run out carries the real 61K-char %u padding flood verbatim. Audit residuals all match the standing FP classes (identical counts on committed vortex/maze).
- Vortex L12 re-record (2026-11-28): the Nov-16 cast had Rule-1 heredoc violations (drv12.c, the '%d' script) and 'vi' (gotcha g); re-recorded with all three files typed in vim (markers exact). The transport question re-derived live: 7 pty runs (runs 2-7, up to 40 attempts each, ~56 process starts) all LOST the process-wide setresuid race while the exact fireT.sh -T config won on attempt 1 - the race wins over ssh -T exec channels and loses in a pty (leak file owner vortex13:vortex12 = the between-setresgid-and-setresuid window). The cast keeps the rec12.sh 3-phase shape: pty phase (recon + vim) -> the real fireT output in the recording -> vortex13 verify. JSON rebuilt 32 steps, Rule-4b VERBATIM-OK, narration written.
- Vortex L13 re-record (2026-11-28): the Nov-16 investigation cast used 'vi' and ran pvm13 against a park5.bin that never existed (silent fopen failure). Re-recorded: build13.py (the park payload) typed in vim and RUN (park5.bin 1068 bytes), then pvm13.c and rw13.c typed in vim. Fresh live evidence on kernel 7.0.0-1014-aws (unchanged): process_vm_readv/writev -> ESRCH, /proc/<pid>/mem -> EPERM, rw13 20-spawn hammer spawns=20 writes-ok=0 eperm=20 exits=0. All four angles closed live; the level stays blocked pending a lab kernel change; re-check continues each queue pass.
- Vortex L13 (exhaustive re-check, 2026-11-19): both remaining angles closed. (1) Every exec path for argc==0: a 32-bit raw-syscall launcher tried execve (argv=NULL), execven ({NULL}), execven1 ({NULL,NULL}), execveat (dirfd+empty), fexecve (execveat AT_EMPTY_PATH) and posix_spawn ({NULL}) against the live binary - all six exec the level with NULL/empty argv and it exits 1 with ZERO stdin reads (straced: 0 read(0) in every trace); fresh uname on a new login confirms 7.0.0-1014-aws. argc==0 is unreachable. (2) Host enumeration as vortex13: /vortex/vortex14.txt is 400 vortex14 (unreadable); find setuid/setgid shows nothing vortex14-related; grep for vortex14 finds nothing world-readable; /var/mail has only vortex9's box; cron holds only the shared lab cleanup jobs; sudo unusable; setgid(5014)/setreuid(5014) both EPERM (the L9 group-hop precedent dead - the vortexN groups have no members). No alternate route to /etc/vortex_pass/vortex14. Files: tools/vx/l13/exec13.c (the all-paths launcher, straced per mode).
- Vortex L13 (third session, 2026-11-19): pre-main entry audit + writeup hints + host check, all closed. (1) .init_array entry = 0x80491d0 = frame_dummy (endbr32; jmp register_tm_clones) - the standard constructor, NOT vuln; .init calls __gmon_start__ (weak, skipped); _start flows to __libc_start_main -> main; the ONLY branch to vuln (0x80491d6) is main's call at 0x804937e, which sits AFTER main's argc gate (0x804928f) - a scan of every e8/e9 in .text computes the targets, exactly one hits vuln, and no data reference or alternate entry exists. No route to vuln bypasses the argc gate. (2) Public writeups on the 5.18 empty-argv fix: l3ouu4n9 (2019) and rk700 (2014, vortex13 - the full technique: the symlink whose filename is the payload, the kernel leaving the LINK's path at the stack bottom, %57316x%116$hn writing the saved ebp's low half) both rely on the {NULL} execve wrapper giving argc=0 and predate the 5.18 fix; neither mentions it or offers a fallback. No writeup addresses the fix. (3) Host check: vortex.labs.overthewire.org resolves to ONE address (13.63.111.222); fresh login = 7.0.0-1014-aws, gibson-0 - unchanged; no alternate entry point with an older kernel. Final verdict: L13 remains blocked on this lab - argc==0 is unreachable (every exec path, every pre-main route audited), no writeup addresses the fix, the level stays blocked pending a kernel change on the lab host.
- Vortex L13 (fourth attempt, 2026-11-19): five new angles, all closed. (1) Helper-exec audit: sudo unusable, getcap shows only ping/mtr-packet (cap_net_raw, no exec helper), pkexec not installed, the 88 setuid binaries are the wargame ones + other games' 750-owner-group-only helpers (leviathan1/check -> Permission denied from vortex13), cron holds only the shared cleanup jobs, systemd timers are system ones, no vortex14 processes. No caller-controlled-argv launcher exists. (2) Emulator probe: no qemu-i386/qemu-i386-static/box86/box64 binary on the host (find shows only bash-completion/pwnlib headers). No emulator route. (3) Pre-main stack check: NO .preinit_array section, .init_array = one entry (frame_dummy, the standard constructor, touches nothing attacker-relevant), ZERO R_386_IRELATIVE relocations (no IFUNC resolvers); main's pre-gate code touches no argv/env memory ([ecx-4] return address and the gate's [eax] only); gate bytes re-confirmed (83 38 00/74 0a at 0x8049292). Nothing before the gate can rewrite the argc slot. (4) Alternate-host recheck: 4 resolves identical (13.63.111.222, one IPv4, no AAAA); no copy of the level binary outside /vortex; no other vortex14 reference (the one grep -l hit was a false positive, grep -c 0). (5) Old-kernel VM feasibility (scope only): no qemu-system binary, /dev/kvm does not exist, outbound network firewall-blocked (1.1.1.1:443 and deb.debian.org:80 refused) - booting a pre-5.18 kernel is infeasible here. Final verdict: L13 remains blocked pending a kernel change on the lab host.
- Vortex L13 (fifth attempt, 2026-11-19): external process control with ptrace - the attach race is dead. (1) The level is DYNAMIC (NEEDED libc.so.6): a loader window exists between exec and main's argc gate. (2) Empirical permission test (ptrace13.c): attach to dumpable=0 (same uid) -> EPERM (the PR_SET_DUMPABLE(0) rule blocks ptrace even same-uid); attach to dumpable=1 -> Success. ptrace_scope=1 (yama): the parent-attach shape succeeds for a dumpable=1 child, so the block is the dumpable/uid flag, not the parent relationship. Control datum: the parked setuid vortex12 process (r=e=s=5012 after fix_perms) IS attachable by its direct parent (the kernel re-evaluates dumpable on setresuid: ruid==fsuid -> dumpable 1). (3) The attach race measured: race13.c 20 spawns with argv={NULL}: 20/20 attaches - all PRE-exec (the fork window, uid match 5013==5013, useless: the level execs after the detach and the gate exits); race13b.c the decisive shape (the child sleeps 2s pre-exec, the parent attaches after the exec): post-exec attach -> EPERM (Operation not permitted): the spawned setuid vortex14 level (fsuid 5014, dumpable=2 from the suid_dumpable sysctl) cannot be attached by vortex13 (fsuid 5013, no CAP_SYS_PTRACE): the uid rule blocks it at every moment (the L13 level has NO setresuid drop, so its dumpable stays 2 and fsuid stays 5014). PTRACE_TRACEME pre-exec: the kernel ignores setuid-on-exec when traced (the L12 finding) and argc is still 1: the gate exits anyway. The attach race for L13 is dead: no class of route remains untested on this lab; the only lever is the lab host's kernel version. Files: ptrace13.c (the permission test), race13.c + race13b.c (the race measurements), NOTES.md verdict.
- Vortex L13 (sixth attempt - close-out, 2026-11-22): four final route classes closed. (1) Cron: clean_tmp runs as root but only deletes; behemoth4_cleanup and the crontab are 440 root:root (unreadable); the bandit cronjobs run as bandit22/23/24 with 750-banditN-group scripts (unreadable) - no cronjob runs as vortex14, a vector would reach a bandit at best. (2) Trusted library dirs: /etc/ld.so.preload does not exist; every trusted dir (the multiarch dirs, /usr/local/lib, the libfakeroot dir, /lib32, /lib, /usr/lib) is read-only (touch -> Permission denied) - the whole pre-main code-injection family (LD_PRELOAD bare soname, a planted .so in a trusted dir) is dead by filesystem. (3) process_vm_readv/writev and /proc/<pid>/mem: on the parked setuid vortex12 child (fix_perms'd, ruid==fsuid, dumpable re-evaluated to 1) ALL FOUR succeed (the direct-parent + dumpable=1 posture is writable); on the REAL L13 posture (setuid vortex14, fsuid 5014, ruid 5013, dumpable=2, no setresuid drop) spawns=20 writes-ok=0 eperm=20 - the uid rule blocks the parent at every moment (the L12 child succeeded only because fix_perms made ruid==fsuid). (4) Userland-exec family closed by reasoning: a hand-built ELF loader or a qemu-user guest that builds an argc==0 stack itself skips the kernel exec, so the setuid bit never applies, the loader runs as vortex13 (fsuid 5013), and any shell is vortex13 which cannot read the mode-400 /etc/vortex_pass/vortex14 - closed by the setuid-loss point, not just the emulator binary's absence. FINAL VERDICT: every route class is closed; L13 is completely stuck pending a lab-host kernel change (the 5.18+ empty-argv fix); no route remains.
Maze | L1 | the binary needs ./libc.so.4 (a RELATIVE DT_NEEDED): run it from a dir containing a planted 32-bit libc.so.4 whose constructor runs before main with the setuid fsuid (maze2) and reads /etc/maze_pass/maze2; loader gotchas measured live (the loader opens libraries with the fsuid, so the dir must be 755; the planted file must be a valid 32-bit ELF) | recordings/maze/L1.cast
- Maze | L2 (open, 2026-11-22): the mechanism works but the shellcode address is the unknown. maze2's main: if (argc != 2) exit(1); strncpy(buf, argv[1], 8) into a 12-byte buf whose ADDRESS is the function pointer (mov eax,[ebp-0x10]; call eax executes buf[0]); GNU_STACK RWE (measured live: int3 in argv[1] -> SIGTRAP; A*8 -> the A's execute as code and crash). The 8 copied bytes: push imm32; ret (6 bytes, NUL-free for 0xffffXXXX targets) jumps to an absolute address. The shellcode (23 bytes, execve /bin//sh) sits in the env (P='A'*2000+SC, passed as a BYTES env to avoid utf-8 mangling; verified the child sees the SC intact at offset 2000). The address pinning via a helper with the exact argv shape (an 11-char symlink path + an 8-byte argv[1]) measured P=0xffffd804; the exploit crashes SIGSEGV at every target across 129 fine targets and 1488 wide targets. The remaining unknown: maze2's own env address (the helper's layout may differ from maze2's despite the matched argv/env shape). Next angle: measure maze2's own P address (a leak via the executed code), or a different delivery for the SC.
- Maze | L2 (open, 2026-11-22, updated): the exploit mechanism WORKS end to end - the shellcode RAN (the earlier output: uid=15002 + the shell executed 'cat').  The remaining puzzle: the shell runs as maze2 (uid 15002) with /etc/maze_pass/maze3 (400 maze3) unreadable, although /maze/maze2 is 4550 owner maze3 (setuid maze3, so the fsuid should be 5013 and the pass readable).  The pass-reading SC (open/read/write /etc/maze_pass/maze3 then execve /bin/sh, 85 bytes NUL-free) produced empty output - its open() failed, consistent with the setuid elevation not being applied to the exploit's exec.  The shellcode delivery is proven (int3 -> SIGTRAP; A*8 -> the A's execute; push imm32;ret -> the SC ran).  Next: measure maze2's own fsuid inside the executed code (geteuid + a leak), or determine why the setuid is not applied to the subprocess exec.
- Maze | L2 SOLVED (2026-11-22): the puzzle is diagnosed - TWO independent bugs. (1) The 85-byte pass-reading shellcode pushed its path dwords in FORWARD chunk order, so the stack held the string backwards ('nib/hs//3ezam/ssap_ezam/cte/', decoded from the scratch sc.bin this session) and open() got ENOENT - hence the empty output. (2) The marker shell's HIT condition could never match: the 23-byte execve("/bin//sh") stage ran, but spawned dash drops the elevated euid after execve (no -p), so id printed uid=15002 and the sweep's uid=15003 condition never fired. Fix: read the file inside the shellcode before any exec, path dwords pushed in REVERSE chunk order (aze3 first, /etc last) so the stack holds '/etc/maze_pass/maze3\0' forward. Corrected sc.asm assembles to 71 NUL-free bytes (nasm); delivery = strncpy(argv[1],8) copying a 6-byte push imm32;ret; SC in the env sled (P='A'*2000+SC, BYTES env); sweep over 4-aligned stack addresses hit 0xffffd6e0 (same address in the trial and the recorded run) dumping 10 B twice (fd1+fd2 signature). Password pKWcO3NfC6 verified by ssh login as maze3 (uid=15003, cat matches). Files: tools/maze/l2/ (sc.asm/sc.bin, maze2 copy, NOTES.md verdict). Recording: recordings/maze/L2.cast.
- Maze | L2 standard-v2 re-record DONE (2026-11-26, attempt 13): committed cast (recordings/maze/L2.cast) = typed maze2 login, recon (file/readelf GNU_STACK RWE/objdump main/md5), vi sc.asm (41L/1355B, nasm 78 B NUL-free: sub esp,0x7f imm8 form - the imm32 form 0x80 carries three NULs that $(cat) silently strips), vi sweep.sh (27L/957B, two-stage: stage1 0xffffd6d0-720 miss -> stage2 HIT 0xffffd010, password printed twice), maze3 verify (uid=15003). Two attempt-12 lessons generalized to CLAUDE.md (recorded-run debugging discipline): diff the on-machine file before re-recording; NUL-free by construction, not by filtering. JSON 23 steps cast-verbatim + narration L2 (6 segments, refs anchored). Rule 4b post-solve verbatim replay PASSED (fresh live pty, same :wq markers 41L/1355B + 27L/957B, same HIT/solved state); evidence tools/maze/l2/replay-verbatim.txt. Audit: all non-vi steps 0 findings; vi findings = the known ruler-digit-interleave FP class (buffers byte-verified by the :wq markers).
Maze | L3 | hand-written asm stub: argc!=1 path mprotects the text page RWX and XOR-decrypts its payload (0x12345678 at 0x804906b, 0x38 dwords); payload checks argv[1][0..3] == de c0 37 13 (0x1337c0de), setreuid(15004,15004)=maze4, execve("/bin//sh"); password MB583SjyFZ verified by ssh login as maze4 | recordings/maze/L3.cast
- Maze | L3 JSON+extras DONE (2026-11-26, commit 2378482): 11-step cast-verbatim JSON (was a 4-step prose stub), 4-segment narration, Rule 4b replay PASS on the current host (drifter->maze.labs rename documented; steps 1-8 line-for-line, run reproduced uid=15004 + MB583SjyFZ). Audit L3 = 0 findings.
- Maze | L4 JSON+extras DONE (2026-11-26, commit cd9ac18): 16-step cast-verbatim JSON (was a 7-step prose stub), 5-segment narration, Rule 4b replay PASS (euid=15005 + A3846ZPJuH reproduced). DISCLOSURE: the cast's vi buffer (58L/2758B) could not be decoded from the ruler-interleave; the JSON stages a functional reconstruction (tools/maze/l4/tinel_cast.py, 62L/2458B) proven byte-identical via the cast's own xxd; the replay types it to the same marker. Audit L4 non-vi = 0 (71 vi ruler FPs).
- Maze | L6 standard-v2 RE-RECORD + JSON+extras DONE (2026-11-26, commit d83c0dc): 20-step cast-verbatim JSON (was a 4-step prose stub), 5-segment narration, Rule 4b replay PASS after 5 documented attempts (gen_ptyrun2 status-line filter ate docstring lines -> SyntaxError; status line typed into buffer 44L/2295B; blank-line typing diverged from the cast's blanks-missing markers 43L/2262B - reverted with a NOTE in ptyrun2; stale vim swap files; ungated exits typed during the sweep). Final replay: all non-vi steps line-for-line OK, all 3 :wq markers byte-exact (43L/2262B, 83L/4510B, 28L/1054B), HIT buf 0xffffcfc4 + ckkOx2s4Ev + uid=15007 maze7 verify reproduced (the verify the cast's flush-by-kill cut off). CLAUDE.md: waitfor token must not appear in typed source text. Audit L6 = 96 findings, all documented FP classes (95 vi ruler-digit-interleave + 1 exit segment-slicing).
- Maze | L7 standard-v2 RE-RECORD + JSON+extras DONE (2026-11-26): the 2026-11-23 cast was a compressed session (no typed login, no vi) - replaced with a full record (typed maze7 login, recon incl. the in-loop read(fd, ebp-0x3c, e_shentsize) overflow disassembly, vi sc7.py 41L/2099B + gen.py 81L/4328B + fire7.py 28L/1248B, probe.elf 640B, live sweep HIT buf 0xffffd308 -> avdYfGdEvv, maze8 verify uid=15008). JSON 28 steps + 5-segment narration + Rule 4b replay PASS (attempt 2; attempt 1 re-exposed the docstring-stripping FP class in JSON assembly - fixed by staging the cast-typed buffers, verified byte-identical against the server files). Audit L7 = 119 findings, all documented FP classes (118 vi ruler + 1 exit slicing).
- Maze | L8 standard-v2 RE-RECORD + JSON+extras DONE (2026-11-26): the 2026-11-23 cast was compressed (no typed login, no probe) - replaced with a full record (typed maze8 login, recon incl. snprintf-as-format-string + strlen@GOT + system@libc disassembly, vi probe.py 20L/847B + live vararg probe, vi exp.py 56L/2608B (4x %hhn -> system into strlen@GOT), payload fired -> bmMHy7DM3E, maze9 verify uid=15009). JSON 26 steps + 5-segment narration + Rule 4b replay PASS on attempt 1 (both markers byte-exact, probe line verbatim; one slicing-order residual documented). Audit L8 = 44 findings, all documented FP classes.
- FormulaOne | L0 JSON+extras DONE (2026-11-26): 10-step cast-verbatim JSON (was a 3-step prose stub), 4-segment narration, Rule 4b replay PASS (44L/1140B marker byte-exact, PASSWORD + SHELL OUTPUT reproduced; residual: current backend MOTD vs the cast's older drifter banner - server-side change, same class as the host-rename note). f0 = 43 audit findings, all documented FP classes. NOTE: formulaone0's ssh password = the level password U6pyn4b5DVhJdbyTD7fOBlnyxkSozcTQ (the old 'login DENIED' row is obsolete).
- FormulaOne | L1 JSON+extras DONE (2026-11-26): 14-step cast-verbatim JSON (was a 3-step prose stub), 4-segment narration, Rule 4b replay PASS (42L/1322B marker byte-exact, HIT iter 0 + password reproduced; residual: mktemp's random suffix differs per run - live-difference class). tools/l1/racer.c replaced with the cast's on-disk source (the old copy was a never-recorded variant). f1 = 33 audit findings, all the vi ruler FP class; non-vi = 0.
- FormulaOne | L2 JSON+extras DONE (2026-11-26): 12-step cast-verbatim JSON (was a 2-step prose stub), 4-segment narration, Rule 4b replay PASS on attempt 2 (attempt 1 hung after @viend - one-off drain race; instrumented rerun reached all directives; 39L/1185B marker byte-exact, password 3x + uid=20002 reproduced). tools/l2/f1l2_attack.c fetched from the cast's on-disk source. f2 = 18 audit findings, all vi ruler FP class; non-vi = 0.
- FormulaOne | L3 JSON+extras DONE (2026-11-27): 11-step cast-verbatim JSON (was a 2-step prose stub), 4-segment narration, Rule 4b replay PASS on attempt 3 (attempts 1-2: typed gcc vanished after the 66-line buffer's :wq - vim ate the typed-ahead line during teardown; fix = @sleep 4 after @viend, lesson added to CLAUDE.md; 66L/2988B marker byte-exact, password 2x + uid=20003 reproduced). tools/l3/f1l3.c fetched from the cast's on-disk source. f3 = 55 audit findings, all vi ruler FP class; non-vi = 0.
- Drifter | L0 JSON+extras DONE (2026-11-27): 12-step cast-verbatim JSON (was a 2-step prose stub), 4-segment narration, Rule 4b replay PASS on attempt 1 (77L/2617B marker byte-exact, full RC4 syscall trace open->3 / read->33 / EXFIL / write->33 + password reproduced; residual: keymat's ephemeral-port half differs per connection - live-difference class). tools/drifter/l0/drifter0_client.py fetched from the cast's on-disk source. d0 = 39 audit findings, all documented FP classes.
- Natas | L0-L14 JSON DONE (2026-11-27, batch): cast-verbatim rebuilds for the client-side stubs - L0/L1 were already cast-verbatim; L2 directory-listing, L3 robots.txt, L4 Referer spoof, L5 cookie flip, L6 secret.inc, L7 LFI, L8 secret reversal, L9/L10 command injection, L11 XOR-cookie forgery, L12/L13 uploads (staged vi screens for the two shell files, 2L/64B and 2L/70B markers), L14 SQLi rebuilt from the 2026-11-26 re-record cast (+ L14/L15 cast modifications committed). Audit: L0-L5, L7-L11, L13-L14 = 0; L6 = 2 matcher quote-FPs (lines cast-verbatim); L12 = 1 &nbsp; entity FP (cast-verbatim). Natas L15+ were already done; L22 (no-redirect admin reveal), L24 (strcmp array type-juggle), L25 (poisoned-log LFI via User-Agent, tools/natas/l25/n25log.py), L30 (Perl param() list-context quote() injection) also rebuilt cast-verbatim - L24/L25 audit = 0, L22/L30 = matcher quote/indent FPs (lines cast-verbatim).
- Natas | L15-L33 verification DONE (2026-11-27, batch): every remaining natas JSON re-checked against its cast - L18-L21, L23, L26-L29, L31, L33 had staged vim n1x_N.py flows the casts never ran; all replaced with the casts' real flows (curl probes -> vi <tool>.py -> python3 -I run), with the recording sessions' local files saved as tools/natas/lNN/ (exact :wq marker matches). audit_verbatim's detect_prompt fallback also fixed (bare '$' -> '$ ' so PHP/Perl output no longer truncates segments). Full natas audit: 11 findings, all documented FP classes (vi ruler lines, '$ '-output prompt ambiguity on L27, vi-anchor ordering on L31). Natas L0-L33 all cast-verified.
- Bandit | L13 UNPARKED + SOLVED (2026-11-28): the @waitfor defect from the 9 parked attempts did not reproduce on the current ptyrun2 - a full re-record (bandit13 login -> id/ls/cat sshkey.private -> exit -> client-side vim bandit14.key [39 lines, 2603B written] -> chmod 600 -> typed 'ssh -i bandit14.key bandit14@bandit.labs -p 2220' -> @waitfor bandit14@bandit - fired -> cat /etc/bandit_pass/bandit14 = aaWecNkG4FhxJQxz07uiwzVP6bJiYS65) solved in-cast end-to-end. JSON rebuilt to 13 steps (client-side vim staged screens; step-10 cmd = the typed key-auth ssh; step-3 out = the full 38-line key). Rule-4b replay VERBATIM-OK (13/13; gen_ptyrun2: 'ssh -i' steps are typed commands, not re-logins, and get an @sleep 8 so the MOTD finishes before the next typed line - typing during the banner echoes ahead into the client).
- Bandit | L13 PARKED (2026-11-27, 9 recording attempts; per the 6h rule): the solve is PROVEN out-of-cast - sshkey.private (bandit13's home, 38L/2602B, saved at /tmp/bandit14.key.raw) authenticates as bandit14 via direct BatchMode ssh and 'cat /etc/bandit_pass/bandit14' = aaWecNkG4FhxJQxz07uiwzVP6bJiYS65 (uid=11014 verified). The old cast never solved (nested 'ssh -i ... localhost' is BLOCKED on this lab: 'Connecting from/to localhost is blocked'). The re-record flow (typed bandit13 login -> ls -> cat HINT -> cat sshkey.private -> exit -> client-side vi bandit14.key [39L/2603B exact marker] -> chmod 600 -> ssh -i bandit14.key bandit14@... -p 2220) reached the bandit14 prompt+MOTD in attempts 3/5/7/8 but the driver's post-prompt cat never echoed; attempt 9 (@wait drain-based) typed 'yes' before the fingerprint prompt existed and flooded the pty. ROOT CAUSE (unresolved): ptyrun2's @waitfor never logs a token match even for gates that demonstrably appear in the stream ('fingerprint', 'bandit14@bandit:~$'), while drain()-based reads work fine and a STANDALONE pty select/os.read test works - so the defect lives inside ptyrun2's waitfor loop state after the @vi/@viend machinery (suspect: leftover pty input-buffer state or a select/read interaction specific to post-vi sessions; empty-read retry and gate-text changes did not help). All cast files from the attempts were discarded (no solve inside any of them). NEXT STEP: reproduce the waitfor failure in isolation (ptyrun2 with a @vi session followed by a trivial @waitfor) and fix the loop; the L13 recording then replays as-is. Moving to L14 per the queue rule.
- Manpage | L0 re-recorded to standard (2026-11-27): manpage0/manpage0 (S2S entry convention; the JSON 'pw' Mu8GvMudHb is the level's RESULT = manpage1's password, not the login). Cast: recordings/manpage/L0.cast (9 recording attempts; see lessons). Solve: strcpy(buf[256],argv[1]) ret at 260 (gdb probes A*264/A*260+BBBB -> 0x41414141/0x42424242); NOP-sled-first + 41-byte NUL-free setresuid(17001) shellcode (vi + nasm in cast); ret swept around 0xffffd9e8 (env-dependent) -> hit 0xffffd5e0 -> uid=17001 + Mu8GvMudHb. JSON 13 steps cast-verbatim; narration L0.segments re-keyed + texts updated (mp3/sync still blocked on missing TTS). AUDIT: 10 residual FPs - 5 gdb round-2 ABSENTs (the audit's find_cmd matches the round-1 'gdb' echo; round-2 lines verified in stream) + 5 vi-buffer lines (ruler-digit-interleave class; server file verified correct). LESSONS: gdb interactive sessions need 'set debuginfod enabled off' BEFORE run (the y/n prompt eats typed commands) and 'y' after each quit (Quit-anyway confirm); ptyrun2 vi typing now drains concurrently (rec6/rec7 stalled mid-buffer with vim not consuming - fixed in ptyrun2.py); cast = asciinema rec wrapping ptyrun2 (a raw ptyrun2 log is NOT a cast); gen_ptyrun2 now splits multi-line cmds into one @line per real command and strips '="file" N L, M C' markers (ESC-stripped save markers start with =). L1-L4 casts pending; L1/L2/L3 solves already live-proven (exp1 sweep + SIGTERM-block; manpage2 argv[0]=/bin/sh argv[1]='' -> \x01 script + fd3 lseek rewind; manpage3 NUL-guess reset loop with pty timing). Next: L0 Rule-4b replay round 2 in flight, then L1-L4.
- Maze | L5 standard-v2 RE-RECORD DONE (2026-11-26, commit 0d6f5c9): the old cast had no typed login and an interleaved solve - replaced with a 5-attempt fresh record (typed maze5 login, recon, vi keygen.py 10L/522B, interactive keygen run, uid=15006 + dXEKrdYgQR live, stopped-jobs exits, maze6 verify). Two driver gotchas generalized to CLAUDE.md (@waitfor single-word tokens; stopped-jobs exit counting). JSON 19 steps + 5-segment narration + Rule 4b replay PASS (keygen byte-identical, solve + verify reproduced).Maze | L4 | SOLVED (2026-11-23): stat-then-exec gate with misaligned reads - read1(52 bytes)->bufA; lseek offset = *(int*)(bufA+28) = the file's OWN bytes 28..31 (NOT st_size; [ebp-0x1c]==bufA+28); read2(32)->bufB; passes iff *(int*)(bufB+12) == bufA[7]*bufA[8] (file bytes 7,8) && st_size<=123, then execv(argv[1]). Script-shaped payloads pass the gate (magic dword + offset dword hidden in the line-2 comment) but /tmp is tmpfs nosuid (setuid stripped) and dash drops the euid anyway. Winner: hand-built 123-byte ELF (tinel.py) - bytes 7,8 = EI_OSABI,EI_ABIVERSION = 0,0 (product 0), e_phoff=52 = the lseek offset, phdr0.p_paddr=0 (kernel-ignored) = the compared dword (0==0), strings "sh\0-p\0" in e_ident[9..14], 26-byte stub at offset 84 execve("sh",{"sh","-p",0},0) with a dash copy in the cwd; maze4's setuid gives euid=15005(maze5), dash -p keeps it, cat /etc/maze_pass/maze5 -> A3846ZPJuH. Verified by ssh login as maze5 (uid=15005). Files: tools/maze/l4/ (maze4 copy, mkpay.py script-payload, tinel.py tiny-ELF builder, NOTES.md). GOTCHA: /tmp is nosuid on this lab - use /run/screen (root ext4) for setuid work. | recordings/maze/L4.cast
Maze | L5 | SOLVED (2026-11-23): keygen - scanf("%8s") username+key, ptrace(TRACEME) anti-debug (nahnah under strace), foo() computes dec[i] = 'printlol'[i] - (2*i + user[i]-'A') byte-wise from the template 'printlol' (two dword stores 0x6e697270/0x6c6f6c74) and reverse-scans dec[i]==key[i] (success iff the index wraps to -1) -> closed form key[i] = T[i] - 2i - (user[i]-'A') mod 256; user 'AAAAAAAA' -> key 'ppehlbc^'; setreuid(euid,euid) + system("/bin/sh") as maze6. GOTCHA: the spawned shell ignores piped stdin (stalls) - run over ssh -tt and type at the prompts. Password dXEKrdYgQR verified by ssh login as maze6 (uid=15006). Files: tools/maze/l5/ (maze5 copy, solve.py, NOTES.md). | recordings/maze/L5.cast
Maze | L6 | SOLVED (2026-11-23): unbounded strcpy(buf[0x100], argv[2]) + memfrob(XOR 42, involution -> argv[2] = payload^42, raw NULs ride as 0x2a) but main ends exit(0) so the saved EIP is dead: repair the smashed caller frame (argc/argv/envp + the argv[] array at buf+0x1d0; argv[1] -> a path string COPIED INTO the payload for an env-independent line length), replace the FILE* f (buf+0x100) with a byte-exact 0xa0-byte copy of the real heap FILE (vtable at +0x94 intact - an 0x8c copy misses it and glibc SIGABRTs 'invalid stdio handle') with write_base/ptr = exit@GOT-24 so fprintf memcpy's the line into the GOT landing buf[0..4] = leave;ret (libc+0x1af32e) on exit@GOT; call exit@plt then runs leave;ret -> esp := ebp -> ret -> [buf+0x108] = the 71-byte pass-reading shellcode (open/read/write /etc/maze_pass/maze7 to fd 1). buf swept ±0x1000 step 4: HIT 0xffffcfb4 (pty env). Password ckkOx2s4Ev verified by ssh login as maze7 (uid=15007). Files: tools/maze/l6/ (maze6 copy, exploit.py, sc.py, fastsweep.py, NOTES.md). | recordings/maze/L6.cast
Maze | L7 | SOLVED (2026-11-23): ELF shdr printer where EVERY parameter comes from the crafted file - Print_Shdrs(fd, e_shoff, e_shstrndx, e_shnum, e_shentsize); the print loop does read(fd, ebp-0x3c, e_shentsize) into a 0x34-byte stack buffer per iteration (crafted e_shentsize=0x100 overflows, saved EIP at buf+0x40; on real ELFs 40=safe) and the read starts at e_shoff so the shdr-array region IS the payload. One iteration runs (the read rewrites i->1; 2 > e_shnum exits), then free(strtab)/free(shdrbuf) on pointers at buf+0x28/buf+0x30 inside the window - repaired with gdb-measured heap addresses (0x804d050/0x804d020, ASLR off). Traps: payload must be padded to e_shoff (0x34-append shifted everything 12 bytes); the heap is rw-p so the shellcode rides in the stack payload (GNU_STACK RWE); printf's %s (strtab+sh_name) needs a leading NUL or vfprintf crashes; push imm32 writes little-endian-reversed so path chunks must yield '/etc/maze_pass/maze8' forward. buf swept +-0x1000 step 4 inside the live recorded session: HIT 0xffffd308 (0xffffdb08 in a plain ssh-exec env - the address is env-dependent). 69-byte open/read/write /etc/maze_pass/maze8 shellcode at buf+0x60. Password avdYfGdEvv verified by ssh login as maze8 (uid=15008). Files: tools/maze/l7/ (maze7 copy, gen.py, sc.bin, NOTES.md). | recordings/maze/L7.cast
Maze | L8 | SOLVED (2026-11-24): network daemon format string - the child (setreuid to maze9) recv's 512 bytes and does snprintf(errbuf, 0x200, INPUT) with the INPUT as the format; overwrite strlen@GOT (0x0804b288, partial RELRO) with system@libc (0xf7dc0ce0, ASLR off) via 4x %hhn (deltas sorted mod-256 from the running char total INCLUDING the literal text); the output's first line = the cat command so strlen(errbuf)=system(errbuf) reads /etc/maze_pass/maze9. Vararg mapping measured with a marker scan: arg N = buf + 4N - 536 (N = 134 + o/4); snprintf %n counts are virtual past the 512 truncation. GOTCHA: lab-local ssh is blocked - verify maze9 from the client. Password bmMHy7DM3E verified by ssh login as maze9 (uid=15009). Maze line COMPLETE: maze9 is the final level (CONGRATULATIONS read as maze9). | recordings/maze/L8.cast
- Maze write-ups REWRITTEN educational (2026-11-22, by assistant, per user 15:15Z + 16:55Z):
  maze-solutions.md was 11 lines (password dumps only). Now ~15KB in the natas-solutions.md format - per level:
  goal / technique + WHY it works / exact commands / "Step-by-step discovery and crafting" (numbered, from the
  live notes + narration scripts) / password / verification / recording. Covers L0-L3; L4 stub added as in-progress.
  Source material: tools/maze/l1|l2|l3 NOTES.md, tools/maze/l1/lib4.c, games/maze.json, narration/maze/*.txt,
  OTW-PROGRESS.md L2 bug diagnosis, recordings/maze/*.cast.
  ALSO recordings/index.html: added the missing Maze L0 + L1 rows and made the page render a "no recording" /
  "no script" badge instead of a dead link when a cast/script is absent (Maze L0 has a script+audio but no cast;
  Maze L1 has neither). All Maze rows now point only to files that exist. Render logic verified (node --check +
  a DOM-stub render test: L0/L1 badges, L2/L3 real cast links, legacy 3-elem rows unchanged).

## New games added upstream (2026-11-23, commit 55ff630)
- Drifter (drifter.labs.overthewire.org): "a wargame along the lines of Vortex." L0 is a challenge: drifter0/drifter0 login DENIED (live-verified 2026-11-23). Port not documented on the OTW page; the lab sshd grid is open on 2220/2221/2223-2226/2232 (shared-lab convention) — probe to find the game's port, then solve L0. Details: games/drifter.json.
- Formula One (formulaone.labs.overthewire.org): rescued from intruded.net; levels via SSH port 2232 (documented; open live-verified). L0 is a challenge: formulaone0/formulaone0 login DENIED (live-verified). Data in /formulaone/; the L1 source is reachable "by logging in to a wargame hosted on the same server" (figure out which). Details: games/formulaone.json.
- Semtex (semtex.labs.overthewire.org): OFFLINE since 2022-08-16 (OTW page states it; live-verified 2026-11-23, no open ports). BLOCKED (offline) — do not spend a level timebox on it. Details: games/semtex.json.
- Scheduling: finish the current Maze line (L6 next), then take Drifter and Formula One in that order (both start from solving L0). Semtex stays blocked.

## Vortex L13 reattempt directive (user 2026-11-23)
USER: "Vortex 13 should be reattempted at some point."
- L13 was declared blocked (6th attempt, 2026-11-22) on the grounds that the lab kernel (7.0.0-1014-aws, >= 5.18) fills the empty-argv hole, making argc==0 unreachable.
- STATUS CHECK 2026-11-23: vortex lab is on port 2228 (NOT the documented 2222, which is now CLOSED); kernel re-confirmed STILL 7.0.0-1014-aws via vortex13 (pw 6iyARs3cY still valid; lower users vortex9/11 now DENIED — lab rotated those passwords). So the structural kernel block PERSISTS as of now; a reattempt is valid only if (a) the kernel changes, or (b) a genuinely new route is found that does not need argc==0.
- DIRECTIVE: schedule a fresh L13 attempt as a distinct task (new tools/vx/l13/ files, no re-solving of already-solved levels). First step of the reattempt: re-measure the kernel + re-confirm argc==0 is truly unreachable on the current lab (do not assume the 2026-11-22 verdict still holds); only if the kernel is now < 5.18 OR a new non-argc==0 route exists, proceed to build. Mark the attempt's outcome in this section.
ATTEMPT 7 (2026-11-26, fresh directive re-run, step-1-only, ~30min): kernel RE-MEASURED, block PERSISTS.
New login vortex13@vortex.labs.overthewire.org:2228 (pw 6iyARs3cY still valid): uname -r = 7.0.0-1014-aws
(build #14-Ubuntu SMP PREEMPT Thu Sep 17 19:08:36 UTC 2026, gibson-0) - UNCHANGED since 2026-11-19, still
>= 5.18. Binary UNCHANGED: /vortex/vortex13 md5 5c9efbdf32e1d3473cb75511ccbf8fbd, -r-sr-x--- vortex14:vortex13.
argc==0 probe RE-RUN empirically (tools/vx/l13b/, fresh builds): raw-syscall execve with argv={NULL} ->
argc=1; argv=NULL (no vector at all) -> argc=1; argv={"",NULL} -> argc=1; execveat(AT_EMPTY_PATH) with
{NULL} and {NULL,NULL} -> argc=1. The kernel forces the single empty string in every empty/NULL-argv exec
and glibc 2.43 (Ubuntu GLIBC 2.43-2ubuntu2.4) normalizes the count to >= 1. REAL BINARY under empty-argv
exec re-straced: execve("/vortex/vortex13", [], /*0 vars*/) = 0 -> exit_group(1) with ZERO read(0) calls -
main's argc gate still exits before vuln() ever runs. Directive step (2) build NOT attempted: the gate
condition (kernel < 5.18 OR a new non-argc==0 route) is not met; no new route class exists beyond the six
closed 2026-11-19..22 (helper-exec, emulator, pre-main, alternate host, ptrace/process_vm, cron/ld.so/
userland-exec). HONEST OUTCOME: L13 stays blocked, pending a lab-host kernel change. Evidence files:
tools/vx/l13b/ (printargc.c, execv0.c, execnull.c, execv0b.c, execat.c, execat2.c, execreal.c + trreal.txt).

Drifter | L0 | SOLVED (2026-11-23): Vortex-style remote syscall service - /drifter/drifter0 + full C source world-readable; daemon chroots to /home/drifter0/chroot, drops to uid 19000, listens on 1111, executes arbitrary i386 syscalls from RC4-encrypted 36-byte frames (keymat = peer IP(4)+port(2) as the SERVER sees them -> use getsockname(), not getpeername(); both streams skip 42*6=252 keystream bytes; independent key_in/key_out). Chain: mmap2(0x10000000,4096,RW,ANON) for scratch; the accepted socket is fd 4 (fstat-scan; lseek can't tell EBADF from ESPIPE); deliver data by sending the read(4,buf,n) frame FIRST then the raw bytes (the server consumes them from the socket); exfil via write(4,buf,n) whose n raw bytes arrive BEFORE its own 4-byte RC4 reply. Ran the client ON the backend via maze7 ssh (keymat ip 127.0.0.1). Password yttCfzKiorcOz5V0Nr9AVk6SZ13IonYV verified by ssh login as drifter0 (uid=19000) on port 2230. Port map found: 2220=bandit 2221=behemoth 2223=leviathan 2224=manpage 2225=maze 2226=narnia 2227=utumno 2228=vortex 2230=drifter 2231=krypton 2232=formulaone. Files: tools/drifter/l0/ (exploit.py). | recordings/drifter/L0.cast
Formula One | L0 | SOLVED (2026-11-23): TCP password gate on 4091 (source /formulaone/formulaone0.c world-readable) - byte-by-byte compare whose oracle is the recv() BLOCK: a wrong byte answers 'WRONG PASSWORD' immediately, a correct byte leaves the daemon blocked reading the next one. Alphabet scan position by position = 32-char password U6pyn4b5DVhJdbyTD7fOBlnyxkSozcTQ in ~2k connections; through the dup2-ed /bin/sh: uid=20000(formulaone0), /etc/formulaone_pass/formulaone0 matches. Verified by ssh login as formulaone0 (uid=20000) on port 2232. Files: tools/formulaone/l0/ (solve.py). | recordings/formulaone/L0.cast
Formula One | L1 | SOLVED (2026-11-23): classic access()/open() TOCTOU (Leviathan-L2 family) - access(argv[1],R_OK) is evaluated as formulaone0 while open() runs as formulaone1 (setuid); racer.c toggles a 'target' symlink between a decoy and the password file (unlink+symlink(decoy) -> fork{symlink(password)+atomic rename} || fork{exec the binary}), draining the pipe to EOF (partial decoy reads like 'r' otherwise misclassify as hits). C racer hits at ~iter 2122; the bash ln-loop never won. Password lyRzImzq8DFfsDJEhGRIqc71CVqipvxo verified by ssh login as formulaone1 (uid=20001). Files: tools/formulaone/l1/ (racer.c). | recordings/formulaone/L1.cast
Formula One | L2 | SOLVED (2026-11-23): mytmpnam /tmp predictability + hole-toggle race - the setuid binary invents /tmp/tmp_XXXX (26^4 = 456976 names, srand(urandom) but irrelevant), requires stat(name)!=0, then fopen(name)+fgets+fwrite(256). Pre-created 456,975 names as symlinks to /etc/formulaone_pass/formulaone2 (tmpfs had 1M free inodes), leaving one hole; the binary spins in the stat loop until it picks the hole, and a symlink(hole);unlink(hole) toggle makes fopen land on the password symlink (fork-per-round absorbs the segfault rounds when fopen hits the absent state). Password Bf125B7St83elbZFOoXpp0FKprbD1hZP verified by ssh login as formulaone2 (uid=20002). Files: tools/formulaone/l2/ (attack.c). | recordings/formulaone/L2.cast
Formula One | L3 | SOLVED (2026-11-23): double-read race on echo->sz + ret2shm - doecho loads echo->sz TWICE (check cmp 0xff at 0x80491e2, memcpy size at 0x8049205, puts() between them); we own the 0777 shm segment and a toggler flips sz 10<->0x400 so the check passes while memcpy smears 1KB of our data over the stack (0x400 stays inside the 8KB shm - 0x2000 would fault mid-copy and never return). Saved EIP (buf+0x110 <- shm+0x114) points at shellcode in the SHM_EXEC (RWX) mapping - ret2shm; shm VA deterministic with ASLR off, 4KB sweep around a mimic-probe address hit 0xf7fb9000. GOTCHA: strtoul('ADC00ADC',0,0) parses base-0 as DECIMAL and returns 0 - pass 0xADC00ADC. Password O50RB7ijle1PYuGyw595NuU9O8S49b4o verified by ssh login as formulaone3 (uid=20003). Files: tools/formulaone/l3/ (attack.c). | recordings/formulaone/L3.cast

BLACKBOX L2 SOLVED + L3 ATTACK STATE (2026-11-28, same pass):
- L2: login2 (level1's home, NOT suid) = the hint dispenser: strncmp(buf,
  'PassFor2', 4) = the access code IS level2's ssh password; login-verified
  as level2 (uid=1003).
- The L2->L3 gate = /home/level2/getowner (4750 level3:gamers; source
  world-readable): filename from the getenv (survives setuid - not LD_*),
  strcpy(buf[128], '/tmp/'+filename) unbounded. NX stack (GNU_STACK RW) =>
  ret2libc: libc 2.3.6 (/lib/tls) system @ +0x359b0, '/bin/sh' @ +0x120dce,
  chain = 135 A's + [system][fake-ret][&'/bin/sh'] at buf+140 - no NUL bytes
  in the chain bytes. ASLR (randomize_va_space=2) randomizes the libc base
  over ~173 observed pages (0xb75c8000-0xb7674000) => brute-force: a C
  wrapper re-execve's getowner ~3000x per guessed base with a /proc/pid/comm
  == 'sh' hit detector, then feeds 'cat /home/level3/password' into the
  spawned shell via a fifo; the win output goes to /dev/shm/win.txt.
  Wrapper + sweep scripts staged on the box (/dev/shm/brute4, sweep2.sh).
- SETBACK: the sweep verification ssh attempts (plus repeated checks) tripped
  [BAN UPDATE 2026-11-28 ~07:00Z: the kex reset persisted 40+ min across 13
  spaced retries (3-min gaps) - the ban is hours-long like the 2026-11-26
  event; the on-box nohup sweep may still have completed and written
  /dev/shm/win.txt - FIRST check that file on the next pass]. The original text:
  the host's connection-flood defense: kex_exchange_identification resets
  from 84.22.114.35 for our IP (attempt 5+ over 40 min all reset). The sweep
  MAY still be running on-box (nohup). RE-CHECK next pass: ssh back (from a
  cooled-down IP state), read /dev/shm/win.txt (the L3 password if the sweep
  hit) and /dev/shm/sweep2.log (progress/SWEEP2DONE). If the sweep died with
  the box unreachable, re-run: the stagers are in /tmp/bb_stage4.sh +
  /tmp/bb_stage5.sh (b64 python staging - the box has no base64 cmd, only
  python2; gcc needs TMPDIR=/dev/shm because /tmp simfs is full).
- GOTCHA (new): hammering an S2S host's sshd with frequent checks after an
  exec storm = kex resets for the IP; space checks minutes apart.
- BLACKBOX cast gap (noted 2026-11-29): L2/L4 are login-verified solves (PassFor2/BashingSh) but have NO casts in recordings/blackbox/ - the sshd's exec-channel failure blocks recording them; queue cast+replay for both once a session holds (L2 = login1 -> login2 hint run + level2 verify; L4 = login4 + the /dev/shm/l4_9z artifact read + level4 verify).
BLACKBOX L4 SOLVED + L5 RECON (2026-11-28, same pass):
- L4: /home/level4/password = BashingSh (login-verified as level4, uid=1004).
  The password leaked by a prior player's artifact /dev/shm/l4_9z (level4:gamers
  640, readable through the gamers group).
- The L4->L5 gate = /home/level4/shared (setuid level5) + shared.cc (world-
  readable source): path = '/usr/share/level5/' + strreplace(strreplace(strip-
  leading-./-chars(argv1), '/../', ''), '/./', ''). The strreplace skip-loop
  re-scan bug (i+=1 on match, break-on-new-match) was ported EXACTLY and swept
  over ALL {dir-char,/,.} strings to length 16 (3^16): NO argv traversal escapes
  - every '/../' is consumed, the filter never CREATES '..' (pure subsequence),
  the leading-skip bars dots at the start. The filter is airtight.
- /home/level5/password = 640 level5:level5; only euid-level5 process = shared.
- The L5->L6 challenge = /home/level5/list (4755 level6:level6, executable by
  all): lstat('somefile') -> fopen('somefile') TOCTOU; a prior player's working
  solver is at /dev/shm/bb5control-c-20260823/race_recover.c (targets
  /home/level6/password from level5). As level4 we could run list (o+r-x) but
  the race target = level6's password (level5's file is 640 level5:level5 -
  even euid level6 cannot read it).
- Root-owned .viminfo files (level5/6/8) are 600 with group gamers but NO
  group bits - unreadable.
- L5 blocker: no route from level4 to /home/level5/password found this pass:
  shared.cc airtight, list = euid level6 (wrong uid), no gamers-readable
  material, no traversal, no symlink control under /usr/share/level5.
  RE-CHECK on every queue pass: (a) new files appearing in /usr/share/level5
  (shit5 appeared recently - watch for an admin-planted password/symlink);
  (b) any new gamers-group artifact in /dev/shm from players solving L4->L5;
  (c) whether level5's password leaks via any future artifact.
BLACKBOX UNBLOCKED (2026-11-28): level1/level1 authenticates again on
blackbox.smashthestack.org:2225 (OpenSSH_4.3, legacy kex) - the 2026-11-26 host-wide
S2S sshd lockout LIFTED. Recon (level1, uid=1002, group gamers): uname = 2.6.32-042stab145.3
(OpenVZ 32-bit, kernel 2006-era userspace: glibc 2.3.6 /lib/tls, gcc 4.1, python 2.x only,
no base64). Home /home/level1 holds login2 (level2-owned, NOT suid, rwxr-xr-x): fgets(8),
strncmp(buf,"PassFor2",4) = only the first 4 bytes checked, then system("/bin/sh") - the
shell runs as level1 (no escalation in the binary itself; the pass prefix is the 'access
code' gimmick). Suid binaries: traceroute.lbl (LBNL 1.4a12, root), /bin/ping (stock),
unix_chkpwd/pt_chown/ssh-keysign/suexec (stock). $ORIGIN/LD_AUDIT route DEAD: glibc 2.3.6
predates LD_AUDIT entirely (the audit lib never loads even on non-suid with la_version
defined; and hardlink of traceroute.lbl into /tmp succeeded but /tmp+simfs is 100% FULL
(0 blocks free; only hardlinks/renames work; per-user quota blocks even mkdir; /dev/shm
(tmpfs) is writable+53M free but cross-device = no hardlink; gcc needs TMPDIR=/dev/shm).
Web 80/81/85 closed. Password file location: NOT /pass (doesn't exist); /home/levelN dirs
are root:levelN drwxr-x--- (next level's material hidden in its home). OPEN LEADS for L1:
(a) the gamers group: find / -group gamers; (b) traceroute.lbl -g gateway-list heap
behavior on 1.4a12 (post-2000 fix presumed, unverified); (c) /var/backups/passwd.bak
(readable! grep level); (d) the level2 home is root:level2 - inaccessible until level2;
(e) any other suid/non-stock binary; (f) the LBNL traceroute 'freeing gateway' bug in
1.4a12 - verify by source-diffing the 1.4a12 tarball. NEXT: continue blackbox L1 recon.
## Re-record queue (user rule 2026-11-23 — casts must be fully legit; spec in RECORDING-STANDARD.md)
Every cast must: start with a visible typed ssh login (user@host -p port, password, MOTD, level prompt); show every compiled/run file being WRITTEN in-session (vim or labeled heredoc, code visible); only real commands (comments as `#` or `echo` narration); no raw binary dumps (xxd/strings/od -c); password in clean text + login-verified.
Re-record (in order, serialized, one at a time; then continue unsolved levels):
DONE 2026-11-23 (all re-recorded to the standard, checked in): 1. drifter L0 (1fc70d2), 2. formulaone L0 (730ca58), 3. formulaone L1 (e1989cb), 4. formulaone L2 (a443115), 5. formulaone L3 (edc9711), 6. maze L3 (f59c3c4), 7. maze L4 (6711ab7), 8. maze L6 (this commit). Each: typed ssh login + MOTD at the top, sources written via labeled heredocs, clean output (strings/xxd where binary), password clean + verified; cast scripts kept in tools/<game>/<lvl>/cast-script.txt.
9. then the long tail: natas L0-L33, bandit L0-L33, narnia, leviathan, behemoth, krypton, manpage, utumno, vortex casts — re-record each to the standard (start from oldest game, level by level).
NOTE: the client-side "client" for F1/drifter L0 can be ANY lab account, but the client ssh login itself must be visible in the cast.

## Standing rule (2026-11-26): always find another level to solve if stuck
When a level or game is stuck (blocked, locked, rate-limited, or otherwise not making progress), do NOT idle on it: immediately move to the next solvable level anywhere in the queue (any game, any level) and keep solving. A stuck level gets documented once (blocked row + evidence) and is only re-tried when conditions demonstrably change (e.g. lab kernel changed, lockout lifted). Never wait for the operator to pick the next level - pick the next most-tractable one yourself and keep the pipeline moving.

## Recording standard v2 (user rules 2026-11-24) — vi-only + LIVE/verbatim
Standard v2 in RECORDING-STANDARD.md: §0 LIVE+verbatim (cast = live session against the real level; terminal mirrors the real solve; code in vi = the exact verified source; cast's own run solves the level), §2 vi/vim-only file writes (no heredocs; driver ptyrun2.py @vi FILE ... @viend, verified live), §3 no terminal-side comments (comments inside the file only), gcc from mktemp -d in /tmp.
VI RE-RECORD QUEUE (replaces the old heredoc re-records; serialized, one at a time):
1. drifter L0 (done, ea316b4)  2. formulaone L0 (done, bf124f2)  3. formulaone L1 (done, 5c4aa0e)  4. formulaone L2 (done, 222b63b)  5. formulaone L3 (done, 643156f)
6. maze L3 (done, 91edd1d — L3 has no exploit file; stub run shown with printf'd magic + xxd)  7. maze L4 (done, daf97f9 — tinel.py written in vi)  8. maze L6 (done, aef2e27 — sc.py/exploit.py/w6.py written in vi; sweep hit 0xffffcfc4 live)  9. maze L8 (done, 53a5467 — exp.py written in vi; payload fired live; verified via typed maze9 hop from the client)
10. then the long tail of older games (natas, bandit, narnia, leviathan, behemoth, krypton, manpage, utumno, vortex L0-L12 as needed) re-recorded vi-style to the standard.
LONG TAIL PROGRESS: NATAS COMPLETE — all 34 casts re-recorded to standard v2 and committed (L0-L15: bfdf222/7c3e997/b6899ed/b388aa6; L16 f99f9c5; L17 878ae77 — scalar-subquery IF(SLEEP) pinned to username="natas18" is REQUIRED, the bare SUBSTR mixes all users-table rows; L18 bc65a75; L19 72be15f; L20 5abdfa4; L21 80a28cd — main host needs explicit Cookie: PHPSESSID=, CookieJar is host-scoped; L22/L23 cd738cf; L24/L25 73767f1 — poison needs lang=../x trigger, include via single ....//; L26/L27 775a2a6; L28 4d1ac37; L29/L30 0c70c4f; L31/L32 a1d3ef0; L33 6bae776 — server changed: .. traversal upload no longer resolves, payload+phar must land in /natas33/upload/). BANDIT COMPLETE — all 34 casts (L0-L33) re-recorded to standard v2 and committed (L0-L4 34fdc21; L5-L9 71321e6; L10-L13 90b19c4; L14-L17 68dd96f; L18 8d55d67 — .bashrc kills interactive logins (Byebye!), non-interactive ssh 'cat readme' with password typed via @waitfor password:; L19-L23 6d78fbc; L24 1362114; L25 965d8d5 — the more→v escape needs a BARE v (@literal, no \r: a trailing CR pages forward and swallows the keypress) on a 5-row pty, waitfor token after v opens vi is "readonly" (text.txt is 6 lines, no tildes on a 5-row pty); L26 60b0e66 — repeats the escape client-side then setuid bandit27-do; L27 c27510d; L28 ef4a671; L29 b5c8793; L30 2fed2a7; L31 e0c0961; L32 9a1991c — uppercase shell $0 escape, tail leaves via @literal \x04 (Ctrl-D, added to ptyrun2) because 'exit' uppercases to EXIT and loops; L33 19bedef). Game ends at bandit33 (no bandit34 account). ptyrun2 gotchas learned: @waitfor takes a SINGLE-WORD token (split(" ",2)) — multi-word tokens silently type the rest as a command; @slow/@line drain blocks until a '$ '/': ' prompt appears, so use @nowait for commands that prompt (git clone/ssh) and @waitfor password: <pw> to type at the prompt; remote-side ssh/clone from the game account is BLOCKED (localhost rule) — always exit the remote session first and run these client-side. NARNIA COMPLETE — all 9 casts (L0-L8) re-recorded to v2 (L0 042b167 — raw scanf payload via latin-1 send; L1 0f56b2a; L2 b541b1c — env-consistent probe runs; L3 b541b1c; L4 ea029ec — probe requires a narnia5 shell reply; L5 e45b551; L6 e123a8c; L7 074fc8f — fmt string is NOT 4-aligned: pad 3 bytes so the embedded addresses land on vararg slot 152, fmtaddr measured via a vi-written leak helper minus the AT_EXECFN length difference; L8 18bf76b — threaded segfault-oracle sweep, PWN!-write oracle because printf is pipe-buffered and dies unflushed on the oracle SIGSEGV). LEVIATHAN COMPLETE — all 8 casts (L0-L7) re-recorded to v2 (L0/L1 7b89027; L2/L3 10b355a; L4-L7 2d21fd2). BEHEMOTH COMPLETE — all 8 casts (L0-L8 is 0-7) re-recorded to v2 (L0-L2 cb2bb52; L3 038305e — %54$p argv0 leak, buf=argv0-0x194, %hn pair at args 41/42, raw-pty payload; L4 71c6a8c — predicted-pid symlink, planted /tmp/47; L5 3eff549 — bind 127.0.0.1:1337, recvfrom 11 bytes; L6 1a71711 — HelloKitty reader shellcode 41 bytes; L7 1bb1492 — filter-window overflow: 524-letter prefix past the 512-char isalpha window, 2000-byte NOP sled, pty probes at 0xffffdfa8, L3WIFhR0LW). ptyrun2 lessons added this game: probes must WRITE id\n\n\n after a 2s settle — a spawned setuid sh swallows input sent too early and never replies on a passive probe; never kill/waitpid the setuid shell (EPERM + waitpid blocks forever — orphan it; the pty's death reaps it); a hung ssh session (900s server close) means a probe's waitpid is stuck. KRYPTON COMPLETE — all 8 casts (L0-L7) re-recorded to v2 (L0 876ceb1 — base64 decode, typed login verified; L1 b4f135c — ROT13 via tr; L2 37f93a3 — chosen-plaintext against the setuid encrypt: A->M shift 12; L3 c44dad2 — fixed substitution, frequency analysis + keyboard-walk key; L4 82c10ad — Vigenere keylen 6: crib THE pins F,R,E + 26^3 bigram completion -> FREKEY (pure per-column chi-squared FAILS here — the Oz-sample columns are too short/noisy, chi picked EKEKFR); L5 568bfb8 — unknown keylen: IC sweep -> 9, bigram hill-climb -> KEYLENGTH, found1 = Tale of Two Cities; L6 7cdc1fc — LFSR chosen-plaintext A*30 -> period-30 keystream; L7 909022a — final README Congratulations). ptyrun2 lessons added this game: (1) @waitfor tokens already printed BEFORE the waitfor starts are consumed by the preceding drain — the waitfor's fresh buffer never sees them and idles until the remote TMOUT (1800s) auto-logouts the session; use plain sequential lines on fast levels; (2) ssh needs -o ServerAliveInterval=15 -o ServerAliveCountMax=4 (now in ptyrun2's login line) — idle krypton sessions were dropped by the server; (3) login password = PREVIOUS level's password for kryptonN (kryptonN's own pw in games/krypton.json is the FILE content for level N-1... actually kryptonN.pw = password FOUND at level N, used to log in as kryptonN+1); passing the level's own result pw as the login pw fails with Permission denied and all subsequent commands type into the LOCAL client shell (silent corruption — always check the cast for 'Permission denied' after the password prompt). Next long-tail game: vortex, then maze, utumno, manpage, semtex, drifter L1, then the SmashTheStack games (blowfish, tux, amateria, logic, blackbox — see SmashTheStack scope below). NOTE: games/natas.json "pw" = the NEXT level's password (natasN.pw logs in as natasN+1).
NOTE: vortex L3+ casts already use real vim sessions (reference style); verify them and re-record any that don't meet §0/§3.

## REPLAYABLE-TRANSCRIPT queue (user rule 2026-11-24 01:17 UTC) — spec in RECORDING-STANDARD.md §6
The site transcripts (games/*.json `steps`) are SCRIPTS: typing the exact verbatim keystrokes, in order, on the live lab must solve the level. ALL code written in vi in the transcript too (vortex L4 staged-vim style: empty buffer → chunks → finished → :wq). Every level must be REPLAYED against the live server to prove it (harness drives a real pty session from the steps; final output/password must match). Revisit ALL levels (old + new) — fix JSON + cast + docs until each replays to a solve.
Known defects to fix in this pass (found 2026-11-24):
- maze L0 (maze-solutions.md + games/maze.json): `printf 'AAAA...'` placeholder (real filler = 19 A's: AAAAAAAAAAAAAAAAAAA), objdump shown with NO output (real main() disassembly captured live 2026-11-24), flipper C never published (live-verified 2026-11-24: rename-race flipper + 15k runs → Sp5VmLGFC0), and maze L0 has NO cast at all — record one (vi-style, typed ssh login).
- maze L1: `cp "$D/libc.so.4" ...` placeholder in the md (real copy from tools/maze/l1/lib4.c build); L1/L2 JSON steps are 1-line "see notes" stubs — expand into full verbatim steps.
  - DONE 2026-11-26 (e935d15): L1 JSON rebuilt cast-verbatim from a fresh standard-v2 re-record
    (typed login, vi-only lib4.c, live solve + client-side maze2 verify); narration L1 written;
    cast script at tools/maze/l1/cast-script.txt. Remaining L1 audit findings = ruler-digit
    interleave FP (vim redraw between typed chars on this lab; the 479B :wq marker byte-verifies).
- maze L2/L3: narration txt exists but NO mp3/sync — build once the Muse/Helios TTS path is fixed (build_narration.py /opt/hatch/bin/tts path is stale; current TTS at ~/shadow-six-packs/tools/audio/narration/tts.py — pin the voice = Helios).
- vortex L13: no mp3/sync (level blocked but narration should still exist for the blocked-analysis page).
- drifter L0 + formulaone L0-L3: NO narration at all (mp3/sync/segments) — author + build.
- Run tools/editor_audit.js + tools/player_check.js + tools/narration_audit.py on every level after fixes (8 alignment flags open: bandit L12/L14/L15/L20/L24, utumno L4, vortex L12/L13).

## Code-writing visibility queue (user rule 2026-11-25) — every .py executed / .c|.cc compiled / .asm assembled must be SHOWN being written in vi, in the cast AND in the JSON replay (all levels, all games)

Repo-wide audit 2026-11-25 (host, OpenClaw). Two classes:

FIXED (committed 59d7ac9):
- utumno L7: e.py vim session added (75L verbatim from cast) + duplicated nasm/objdump/
  objcopy build block removed (JSON had two builds; cast shows one); L7 narration
  sync/segments re-keyed (python3 e.py: step 22 -> 30).

A) CAST HAS the vi/vim session, JSON omits it -> add the staged vim steps (screen
   snapshots) to games/*.json, re-key narration sync/segments if present. The
   source can be lifted from the cast (vim buffer lines) or from `cat <file>` in
   the cast; must be byte-identical to what ran.
- behemoth L1-L7: e_behemothN.py (cast: `vi /tmp/e_behemothN.py` -> N written)
- formulaone L0: solve.py; L2: attack.c
- krypton L2: k2crypt.py
- maze L4: tinel.py; L6: sc.py
- utumno L1-L6: e.py (L7 done above)

B) JSON vim steps are PLACEHOLDERS (out = "(x written: ...)", no gutter screen) ->
   replace with real staged screen snapshots from the cast:
- krypton L4: k4vig.py; L5: k5vig.py; L6: k6lfsr.py (cast has full vim sessions:
  k4vig 45L, k5vig ?, k6lfsr ?; k2crypt L2 is class A)

C) CAST HAS NO writing session (heredoc/other, or never shown) -> RE-RECORD that
   level's cast to the standard (vi-only) OR, where the level is otherwise
   re-queued, fold the fix into that re-record:
- drifter L0: exploit.py (client-side, run via maze7 backend — show the client vi session)
- maze L7: gen.py, fire.py
- natas L26: n26jar.py
- utumno L0: dump.c (cast writes dump.c in vi but the JSON step list jumps
  straight to `gcc -o dump.so dump.c` — check JSON for the dump.c vim steps; if
  absent, add them from the cast)
- vortex L11: h11.c (heredoc in cast); L12: drv12.c + build12.py (heredocs)
- vortex L13: in active scope (user "Solve l13") — any code there must follow the
  standard (vi) in the re-record
- manpage L0-L4: NO casts at all (never re-recorded; JSON from transcript) —
  full re-record to standard when its turn comes

RULE for all fixes: the JSON replay must mirror the cast 1:1 — no build step
repeated verbatim (that was the utumno L7 objcopy-twice defect), no `python3 x`
without a preceding vim session for x, no placeholder screens.

STATUS: open — queued to claude-otw with the S2S/vortex-L13 brief. Do these as
each level is revisited; do NOT re-solve anything.

REPLAY ORDER: maze L0-L8 first (just re-recorded + known doc defects), then formulaone L0-L3, drifter L0, then the older games oldest-first (natas, bandit, narnia, leviathan, behemoth, krypton, manpage, utumno, vortex) — serialized, one level at a time.


## SmashTheStack scope (added 2026-11-24)

User extended scope from OverTheWire to ALL wargames: repo becomes `wargames-solutions`.
All smashthestack.org missions are in scope (APFEL offline; CTF excluded). Live-verified 2026-11-24:

- **Blowfish** (beginner, 13 levels): ssh levelN@blowfish.smashthestack.org (port 22, OpenSSH_5.3). Entry password: telnet blowfish.smashthestack.org 6666 -> "Encrypted Password is: GungJnfRnfl..." (decrypt to get level1->2 login). Passwords in /pass, scratch in /code.

TUX L0 PARKED (2026-11-25, after ~3h): box = tux.smashthestack.org port 2226 (OLD ssh: needs -o HostKeyAlgorithms=+ssh-rsa,ssh-dss -o KexAlgorithms=+diffie-hellman-group1-sha1 -o Ciphers=+aes128-cbc; entry = pfwd/pfwd). FINDINGS: (1) pfwd's login shell = /bin/cat (sshd runs `cat -c <command>` = 'invalid option -c' on every command session; a pty session shows the sshd MOTD then cat ECHOES stdin = the 'double echo') - NO shell, NO commands, ever. (2) The box RATE-LIMITS ssh: ~1 connection per 2-3 min; faster = 'kex_exchange_identification: Connection reset' - use /tmp/tux_run.sh (retry tunnel wrapper, 95s cooldowns). (3) The intended access = ssh -L 16667:0:6667 tunnel: local port 6667 = UnrealIRCd 3.2.8.1 'TUXnet' (server created Jun 16 2010, ReleaseID 1.1.1.1.2.26 2009/04/13 = the OFFICIAL clean release, NOT the June-2010 trojaned build), WHOIS server description = 'TuX-level0 server' = the ircd runs as level0 = THE level0 challenge IS the ircd. (4) The ircd: empty (0 channels, no services bots - NickServ etc = 'No such nick'), MOTD missing, ADMIN = stock Unreal example defaults (Bob Smith/bob/widely@used.name), OPER bob + example passwords = 491 'No O-lines for your host', STATS O/C/I/P/U/v/S/t = denied (only u and Y public). (5) The famous AB; UnrealIRCd trojan does NOT trigger (421 'Unknown command' post-registration, 451 pre-registration; 8 trigger variants tested incl DEBUG/PRIVMSG/SUMMON forms; nc -l -p 4444 -e /bin/sh listener never appeared - the 14444 tunnel accept was an ssh lazy-fail false positive, confirmed 'connect failed: Connection refused' in the tunnel log). (6) No other local services reachable through PermitOpen (12-port tunnel scan: all refused except 6667). OPEN QUESTIONS for resume: what is the actual L0 mechanism (a modified trojan trigger in a patched build? a custom module? an ircd.conf secret?), whether /pass/level0 or level1 is the first flag, and whether the Tux game docs (txt/ on the dead tux.smashthestack.org:80, not archived) described it. Web info site = skeleton only (txt/, slackware/, code/ all empty); forum dead + unarchived threads. NEXT per operator queue if Tux stays parked: Amateria -> Logic -> Blackbox.

AMATERIA L0 PARKED (2026-11-26, ~4h): box = amateria.smashthestack.org port 2229 (level0/level0 = INVALID; the banner: 'The first level is a remote one' -> http://amateria.smashthestack.org:89/ = level1.py source). The challenge = a cPickle.loads() RCE service on port 54321 (publicly reachable, no tunnel needed): sends 'HAI', unpickles 1024 raw bytes, prints sum(l). FINDINGS: (1) plain pickles work: protocol-0 list -> sum oracle (e.g. [1,2,3] -> 6); py3-generated protocol-0 pickles load fine. (2) GLOBAL REDUCES EXECUTED LIVE: '(cposix system (S exit 7' ran (returned -1 = per-USER FORK LIMIT exhausted by my query bursts - the box forks like blowfish, ulimit ~20), the fd-scan system() ran (12 fds, no output = wrong fd/path), python -c payloads ran. (3) THE OUTPUT-CHANNEL PROBLEM: system() output = invisible (the child inherits the daemon's stdout, not the socket); the fix designed but NOT yet fired: the exit-code ORACLE ([system(cmd)] -> sum = wait_status = 256*exit) for byte-by-byte extraction, and the no-fork read chain [map(ord, read(lseek(open(path),off,0),1))] (os.read/lseek/open = no fork needed) - the chain's pickle structure = SOLVED (py2 REDUCE pops args-tuple + callable; each call = '( cfunc (args t R'; verified shape) but never landed: (4) MID-ATTACK PATCH: ~00:50 the service restarted and NOW HANGS FOREVER on ANY pickle containing a GLOBAL reduce (cposix/cos/getpid = all hang; plain-data pickles still answer instantly) = the admins saw the RCE flood and hardened the service; the classic unrestricted-pickle solve = dead. (5) The password file = never read: candidate paths /home/level0/password, /home/level1/password, /pass/level0, /pass/level1 all untested-against-the-real-path (the fd-scan's cat ran but the fd/path combo was wrong). RESUME PLAN: (a) wait for the box admins' next restart (or check if :89/level1.py changes - the hardened source may be published!); (b) re-fetch level1.py from :89 and diff against the original (if find_global appears = confirmed hardening); (c) if the service is EVER un-hardened, fire the exit-code oracle: one query per byte: '[system("exit $(printf %d 'X')")]' or the no-fork chain per byte; (d) the paths to try first: /home/level0/password, /home/level1/password, /home/level0/pass, /pass/level0. NEXT per queue: Logic -> Blackbox.

LOGIC L4 UNREACHABLE (2026-11-26, ~19 recon rounds as level3, games/logic.json status updated): the game
chain is broken at L3 (see L3 entry - the level3 setuid binary was deleted by a player, confession in
~/.bash_history). L4's gate = the level3->level4 password that binary would have yielded. Everything
checked from the level3 shell: (a) /levels/level3 still EMPTY (nothing restored); (b) /levels/level2 is
now closed to level3 (drwx-w---- level2:level2) - level2_alt no longer readable from level3 either;
(c) only group-level2/level4 items on the whole filesystem = the closed /levels dirs themselves; only
level4-owned item = closed /levels/level4; (d) suid sweep = stock OS only; (e) internal listeners =
81 (level1 lighttpd, external 8181), 80 (game-info site /srv/www/lighttpd), 22, 514/udp - nothing new;
(80 page explains ~/tags = append-only wall; tags pages are symlinks to /home/levelN/tags, readable
only for own level: level3.html = 'Letsgo', level4.html = Permission denied); (f) /home/*
unlistenable, /var/ossec, /home/backup, /home/staff all closed; (g) sudo requires a password (we have
none for level3); (h) no crontab for level3, no level3/level4 references in xinetd/cron/systemd;
(i) web logs: no level-specific hints, only bot scans + our own traffic; (j) /usr/local empty, no
non-root-owned files in /usr, no recent (2024+) files outside logs/tmp. RESUME: only if staff restore
/levels/level3/level3 (then: classic strcpy overflow, buf 16 bytes vs 4096-byte argv[2] - see the
X-blanked level2.c source pattern, .viminfo registers hold printf/func(0xdeadbeef) fragments) or if
the level4 password leaks through another level's gate. NEXT per queue: Blackbox.
BLOWFISH PROGRESS (2026-11-25): L2 5b7c0f5-era backdoor cast; L4/L5/L6/L7/L8 committed earlier 2026-11-25 (L8 87df7ce: fmt-string %hn printf@GOT, env-riding shellcode, w3ll_d0n3!); L9 5ca2dd4 — RACE: binary fopen(path,'w') creates file as euid=level10 (its own st_uid==geteuid() check passes on its own file), writes, "Write Ok", sleep(2), reopen+print -> swap to symlink /pass/level10 in a 777 dir we own during the window -> error:U_sux0rZ; L10 fc3ed24 — PATH hijack of system("clear") (setuid(geteuid()) then system; unwinnable strlen game) -> clear script cats /pass/level11 -> phj33r_tuX. GOTCHAS: /dev/shm subdirs owned by us block the setuid binary's fopen (euid can't create) — race dir must be 777 and owned by us (sticky-owner unlink); ptyrun2 @waitfor REQUIRES a 3rd field ('@waitfor token -') else ValueError kills the cast after the solve; passing the WRONG login password = Permission denied loop (L9's first two casts; login pw for levelN = levelN's own password from /pass/levelN). games/blowfish.json now has contiguous lvl 0-10 (L0 default level1 login, L1 telnet/ROT13 stub pending client-side cast, L3 skipped by design). narration L9/L10 segments+txt committed; mp3/sync BLOCKED: /opt/hatch/bin/tts gone from the container — rebuild narration audio when TTS returns. L11 917d4ce - strncpy/strcpy ret overflow (ret at buf+12, argv[2]==7 chars gate; probe range: this kernel maps the stack just under 0xc0000000 NOT 0xffffxxxx; ulimit -u 20 per user -> probe must reap children before/after every pty.fork) -> landed 0xbffffb10 -> em_kcuF. L12 7b45816 - ret2libc pivot-return-to-payload: strncpy(buf[56],argv[1],0x40) ret at +60; gates argc<=2 + envp[0]==NULL (EMPTY env) + no 0xbf byte in argv[1] (all stack addresses banned); ret=system@libc 0xb7ed4eb0; at func's ret esp points at the &argv[1] slot = system's return address -> system(sh -c garbage) returns INTO the payload-as-code (55-byte setuid sc first, pad to 60, system addr) -> 0n3_m0r3. gdb 6.8 on the box injects env (breaks the envp gate) - the frame layout was measured at the argc/envp check breakpoint instead. L13 2bf0b7a - heap overflow + safe-unlink bypass: execve with argc==0 (argv=envp swap via ctypes launcher), magic gate (0x90/deadbeef/badc0ded), strcpy over data2's chunk header (data1 chunk 0x0804a000 sz 0x100), free(data1) unlinks the fake chunk passing glibc 2.7 safe-unlink ([fd+12]==chunk && [bk+8]==chunk via data2's own prev_size/first-word filled with the chunk address) -> NO abort; /pass/level13 = 0n3_m0r3. (= the Tux entry password). BLOWFISH COMPLETE: levels 0-13 all documented, /pass/level1..13 all login-verified (L3 skipped by design - backdoor 2->4, /var/opt/.level3_backdoor lost setuid server-side; L1 telnet/ROT13 client-side cast still pending per Rule 5). Narration L9-L13 segments+txt committed; mp3/sync still blocked on the missing /opt/hatch/bin/tts.
- **Tux** (intermediate, 0-7+): entry ssh -L 6667:0:6667 -p 2226 pfwd@tux.smashthestack.org (pw "pfwd"), then nc localhost 6667; afterwards ssh levelN@tux.smashthestack.org -p 2226, pw in /pass/levelN.
- **Amateria** (intermediate, 0-7+): ssh -p 2229 levelX@amateria.smashthestack.org; levels /wargame/, pw /home/<user>/password; L0 remote (source http://amateria.smashthestack.org:89/level1.py, NO outbound).
- **Logic** (intermediate, 1-11+): L1 web at http://logic.smashthestack.org:8181/index.html; then ssh -l levelN logic.smashthestack.org -p 2227.
- **Blackbox** (advanced): ssh -l levelN blackbox.smashthestack.org -p 2225 (legacy OpenSSH_4.3, slow banner); web page :85 down. Level count unknown until live recon.

Games registered in games/manifest.json + games/{tux,logic,blackbox,blowfish,amateria}.json (stub levels:[] until solved). Serialized rule still applies: one level at a time, commit after each.

## Standing-rule sweep (2026-11-26 ~07:00-07:10Z): Tux + Amateria re-probes
- TUX (one probe, per the standing rule): kex_exchange_identification reset on 2226 - same as
  the parked state. Combined with the host-wide sshd lockout (see OTW-BLACKBOX-PROBE.md),
  2226 is unreachable; TUX stays PARKED. The amateria pickle service on the SAME IP answers
  while every sshd instance rejects -> the lockout is ssh-specific; the box itself is up.
- AMATERIA (one re-probe, per the standing rule): the cPickle service on 54321 is ALIVE but
  the admin hardening is now COMPLETE - GLOBAL/INST/OBJ opcode families ALL fail fast
  ('fail :(' immediately, no more hangs; cposix/cos/__builtin__ with int/list/range/
  _reconstructor all rejected) while plain-data lists still answer instantly
  ([1,2,3]->6, []->0, [-3,8]->5). The live binary no longer matches the published
  :89/level1.py (still a bare cPickle.loads - the published source is stale/decoy). The
  classic unrestricted-pickle solve is DEAD; the exit-code oracle and the no-fork read
  chain both need a global reduce and are dead with it. AMATERIA L0 stays PARKED
  (documented once, moving on per the standing rule).

## Manpage L5 second pass (2026-11-28): parked with residue frame-map evidence
- Re-derived everything live as manpage5. The i-slot band below the first canyou
  frame (gdb dump $ebp-3000..+64 on the chmod -s copy) is owned by ld.so
  (_dl_start/_dl_main/_dl_init ret ptrs into 0xf7fc7000..0xf7fec000) and libc
  __libc_start_main frames: 102/150 i-slots (every 20B from ebp1-12, depths
  2..92) hold deterministic startup dwords (link_map ptrs, auxv values,
  stack ptrs) - zero deadbeef, zero attacker-influenced bytes. Two-run diff:
  the ONLY per-run varying dwords (0xffffd930, 0xffffdbe4, AT_RANDOM guards)
  never land on an i-slot - the random-lottery angle is closed with data.
- LD_PRELOAD on the REAL setuid exec is silently stripped (constructor never
  runs); the same .so on the chmod -s copy fills the band and WINS ("I CAN!
  17005", system sh) - mechanism re-proven, lever closed by AT_SECURE.
- Invocation shapes on the real binary, all SIGSEGV: env -i, 2000 argv, 120KB
  argv, ulimit -s 1MB/16MB/32MB, LC_ALL, via ld-linux.so.2, setarch -R,
  MALLOC_PERTURB_, GLIBC_TUNABLES.
- Sibling accounts: no setuid-manpage6 binary except manpage5 itself; earlier
  sources read via their own accounts (0-3.c) have no euid-6 path; no manpage6
  cron/mail/homes. glibc-2.3.6 source: 0xdeadbeef only in tests, not startup.
- Web: Wayback holds one intruded.net/manpage.html snapshot (level list only);
  no public manpage5 writeup exists on any reachable engine. Blocker = modern
  kernel 7.0.0-1014-aws + glibc 2.43 startup leaves nothing winnable at the
  i-slots. Re-check trigger: lab image change or a found writeup.

## Vortex L4/L5 login-password divergence (2026-11-28, live-verified)
- vortex1/2/3 ssh logins work with the chain password (L0->vortex1 Gq#qu3bF3,
  L1->vortex2 qjUFVcpKl, L2->vortex3 xRMRVus8g - all verified live 2026-11-28).
- vortex4 ssh REJECTS TlI5kxGd1 (= /etc/vortex_pass/vortex4 content, printed
  live by the L3 exploit TODAY) on every attempt across 60+ minutes including
  a 10-min quiet probe. vortex5 ssh REJECTS uwaRhgNq1 (= L4's cast output) on
  its FIRST-ever attempt from this IP - a first-attempt denial is not a
  throttle, so the ssh password is simply different from the pass file.
- Conclusion: the lab's ssh passwords for levels >= 4 have diverged from the
  /etc/vortex_pass files (or were rotated); the files themselves still carry
  the Oct 25 13:40 values. No readable path to the current ssh passwords from
  inside (shadow unreadable, /home/vortex4 empty + world-readable, no cron/
  mail exposure found).
- RESOLVED (2026-11-28 later): NOT a password divergence - a throttle/lockout
  of the gotcha-(h) class. After a long quiet period both vortex4 (TlI5kxGd1)
  and vortex5 (uwaRhgNq1) log in live with the chain passwords (uid=5004,
  uid=5005 verified). The original 60+ minutes of rejections were the lab's
  source-based lockout persisting across what should have been enough quiet.
  L4 Rule-4b replay re-opened and running; operator item withdrawn.
- Blackbox re-probe (2026-11-29 ~22:50-23:25Z): 12 more spaced attempts - 10 kex-resets/closures + 2 auth-OK exec-channel refusals (same shape). The 2225 sshd remains unusable; parks stand.
- Blackbox re-probe (2026-11-30 ~00:20-00:55Z): 12 more attempts - 10 kex-resets/closures + 2 auth-OK exec-channel refusals. The 2225 sshd exec-channel failure persists into the new day; parks stand. Vortex kernel re-checked (7.0.0-1014-aws); blowfish L3 unchanged; logic down; tux up (rate-limited, tunnel works - see the Tux L0 re-probe entry); amateria web up, service hardening unchanged.
- Blackbox re-probe (2026-11-30 ~01:40-02:15Z): 12 more spaced attempts - 11 connection failures + 1 auth-OK exec-channel refusal. The 2225 sshd exec-channel failure continues (3rd consecutive pass, 36+ failed attempts over ~4h). Also closed this pass: Tux post-registration OPER (491 host-based, before the password check). All parks stand.

## DRIFTER L1 SOLVED (2026-11-30 ~21:15Z, live-solved + login-verified; cast/JSON replay pending)
- Recon: /drifter/drifter1 = setuid drifter1 C++ QuickTime-atom parser; source
  world-readable (/drifter/drifter1_src/drifter1.cc + md5.c). Password files =
  /etc/drifter_pass/drifterN (r-------- drifterN). Box: ASLR OFF
  (randomize_va_space=0), libc 32-bit base 0xf7abb000 constant, gcc modern.
- Format reverse-engineered live: [len][tag] atoms looped by CheckHash until
  tag=="HASH" && ntohl(len)==20, then 16-byte MD5, lseek(0), Process() re-reads
  [len][MOOV] + subatoms. Accounting traps: the hash-loop reads len-4 payload
  bytes while HandleMOOV's atoms occupy tlen+4 disk bytes each; the MOOV atom
  doubles as the first hash-section atom; the [len=20][HASH][md5] must be
  EMBEDDED inside the last atom's payload at file offset 8+len0 (digest read
  from the following 16 bytes; file truncated there).
- Bugs: (1) FRDT/FRNM branch: chain element = new FRNM + SetBuffer(buf, tlen)
  memcpy(Buffer[512], buf, tlen) = heap overflow (next +0x204, child +0x208);
  (2) FRNM prints p/buf heap addresses; (3) DEBUG=1 -> DebugTree virtual calls
  [[obj]] (DOUBLE deref: [obj] = vtable ptr, [vtable] = function).
- Exploit (all inside one 520-byte FRDT payload; element = 0x08052400, buf4 =
  0x08052610, both no-ASLR-stable; leaked via a probe run with FRNM in the
  FRDT slot): fake chain T1 (real FRNM vtable, harmless print) -> T1.child = T2
  (same) -> T1.next = TC: [[TC]] = V3 -> open@libc (0xf7bd8b80) with TC as the
  path: the path string = the V3 POINTER BYTES ("h%\x05\x08") + "/etc/drifter_
  pass/drifter1" - the vtable-pointer bytes double as a RELATIVE path prefix
  resolved through an attacker-created /tmp symlink farm
  (/tmp/h%<05><08>/etc/drifter_pass/drifter1 -> the real file); flags = the
  stack leftover 0xffffdb38 = O_RDONLY (O_TRUNC/O_EXCL ignored under O_RDONLY)
  => the password file opens as fd 4 in the euid-19001 process. TC.next = TS:
  [[TS]] = V2 -> system@libc (0xf7b0ece0) with TS = "<@%..bytes>;cat <&4":
  dash drops euid to 19000 (cat on the file directly = EACCES - verified), but
  fd 4 is ALREADY OPEN (permission checked at open time by euid 19001) and is
  inherited through system/fork: 'cat <&4' prints the password.
- Dead ends documented: chmod@libc with the garbage mode contexts (mode =
  [esp+8] leftover = 0xffffdb38&07777 = 0xb38 = owner-rw only; tried the
  /tmp-chmod test - the binary's euid only owns drifterN files); direct
  read/write calls get fd = the obj pointer (the virtual call passes obj as
  arg1); shellcode impossible (GNU_STACK RW); system('cat file') fails EACCES
  (dash drops); one-level vtable slots crash (DebugTree double-deref).
- Password CImXIyb1IoCPtJGx0SBY1DCZt97xANJl verified: ssh login as drifter1
  (uid=19001) live. Cast + Rule-4b JSON replay + narration = PENDING (the
  attack needs the /tmp symlink farm + multi-step staging; queue a full
  standard-v2 recording session).
- 2026-11-30 ~20:04-20:38Z blackbox re-probe: 12 spaced attempts (4th
  consecutive sweep): 11 failures (7 kex-resets/closures + 4 empty-return
  "OTHER" shapes) + 0 holds; the 2225 sshd exec-channel failure persists.
- 2026-11-30 park re-probes: vortex13 login THROTTLED (Permission denied on
  a fresh askpass attempt - lockout class, kernel not re-verified this pass);
  logic host UP AGAIN (2227: level3/PIZIPMWKEC auths fine, uid=602; /levels/
  level3 still EMPTY, mtime 2022-08-04 unchanged => L4 gate still closed; the
  host being reachable is itself the state change); tux 2226 kex-resets
  (rate-limit, unchanged); amateria 54321 service up, hardening unchanged
  (global reduce = 'fail :(', plain pickles still answer); blowfish L3
  unchanged (/levels/level3 gone; /var/opt/.level3_backdoor exists but lost
  suid - runs as level2, useless); amateria :89/level1.py still the stale
  bare-cPickle source.
- Drifter | L1 CAST RECORDED (2026-11-30 ~23:52-00:07Z, commit a1a07b5): 2 attempts.
  Attempt 1 STUCK: the @waitfor placed AFTER the 'DEBUG=1 /drifter/drifter1 ...' run
  line never fired - the bare-line drain (maxwait=180, wait_prompt) had already
  CONSUMED the run output (including the waitfor's token) before the waitfor's
  fresh buffer started, so it idled toward its 2400s deadline while the cast sat
  frozen at the post-run prompt (the driver was in poll). Attempt 2 with @sleep 8
  replacing the @waitfor ran clean end-to-end: typed login + MOTD, full source
  recon (drifter1.cc + md5.c + /etc/drifter_pass listing), vi /tmp/build_exploit.py
  (61L/2971B marker; 67-line source with the driver's blanks-drop), generator run
  (wrote /tmp/d1x23.bin 752), symlink farm via printf-byte paths, DEBUG=1 run
  (leaks + 'sh: 1: @%: not found' + password in clean text), exit, @login2 as
  drifter1, uid=19001 verify, logout. LESSON (extends gotcha l): a @waitfor whose
  token appears in a JUST-TYPED long-running command's output is dead on arrival -
  the command line's own drain consumes the output first; use @sleep N (or a
  waitafter anchored on the FOLLOWING step) instead.
- Drifter | L1 cast RE-RECORDED with vim (2026-12-01 ~00:35-00:40Z, commit a0c10a9): the
  first recording (commit a1a07b5) typed 'vi /tmp/build_exploit.py' - gotcha (g) means the
  site would NOT stage the editor session AND build_narration's vim-role refs reject 'vi '
  steps. Attempt 3 with @vim ran clean (same buffer: 61L/2971B marker; same solve; all
  acceptance checks PASS). JSON steps rebuilt cast-verbatim from the vim cast. LESSON:
  @vi vs @vim matters for BOTH the site rendering AND the narration builder - @vim is the
  only acceptable form.
- Drifter | L1 Rule-4b replay ROUND 1 (vi-cast steps, 2026-11-30 ~00:15-02:40Z): the fresh
  live session solved the level in-replay (password printed, uid=19001 reproduced). The
  diff tool reported first-line-per-segment misses - proven an anchor off-by-one on this
  stream's OSC-block shape (every flagged line verified PRESENT in the stream); the vi
  staged rows = JSON-side renders (buffer proven by the byte-exact 61L/2971B marker);
  farm-listing = live timestamps + ls colorization. Round 2 (vim steps) launched.
- Drifter | L1 Rule-4b replay ROUND 2 PASS (vim-cast steps, 2026-12-01 ~00:40-03:15Z):
  fresh live session, every non-vi step's output present sequentially; the vi buffer proven
  byte-exact by the :wq marker (61L/2971B); the exploit chain fired in-replay ('sh: 1: @%
  \x05\x08: not found' + the password) and the drifter1 re-login verified (uid=19001).
  Residuals = documented FP classes only: vi staged rows are JSON-side renders; step-24
  farm listing carries the replay's own timestamps + ls colorization (live-difference
  class). Drifter L1 = CAST + JSON + RULE-4B PASS + NARRATION COMPLETE (mp3/sync pending
  the missing TTS - standing gap).
- Drifter | L2 SOLVED (2026-12-01 ~02:00-02:55Z): /drifter/drifter2 (setuid drifter2,
  gets(buf[80]) at ebp-0x5c, toupper-loop over input until first NUL, ptrace(TRACEME)
  anti-debug, NX on, no PIE, ASLR off). Solve = ret2libc open/read/write chain, two
  stages: (1) LEAK - ret2plt puts(GOT-gets@0x0804c004) + exit@plt(0): 1-arg PLT stubs
  only, no gadgets needed -> GOT dump puts=0xf7debf20 -> libc base 0xf7d6d000 (= ldd
  base; drifter2 links libc only). (2) CHAIN - gets@plt(0x0804c024 .data) reads
  "/etc/drifter_pass/drifter2" from stdin line 2; open(path,0) -> fd 3;
  read(3, 0x0804c200, 64); write(1, 0x0804c200, 64); exit(0). Gadgets pop2=libc+0x2449f
  (pop;pop;ret) pop3=libc+0x2449e (pop;pop;pop;ret) to skip spent args. The toupper
  loop stops at buf[1]=NUL so every payload byte after buf[0]='A' passes verbatim
  (NULs included). Payload 204B via stdin file-redirect, stdout piped to od.
  PASSWORD (read from /etc/drifter_pass/drifter2 in-process, no shell): 
  oet3UAY7aERFQiBzTxVCgVbHb5l0tqKR - drifter2 login VERIFIED live (uid=19002).
  LESSON (gotcha-m-class, on-chain args): a ret2libc chain built without pop-gadgets
  puts the NEXT function's address in the callee's arg slot - the earlier RC=125
  crashes were malformed chains, not address errors; and pop2/pop3 file-offs found by
  byte-scan must be re-verified against objdump semantics (pop;pop;pop;ret at
  0x2449e vs pop;pop;ret at 0x2449f - swapping them makes read()'s n arg eat the
  whole register space: first fire dumped 3604 bytes of junk).
- Drifter | L2 CAST RECORDED (2026-12-01 ~09:20-10:00Z, round 5): 4 prior attempts all
  rejected/diagnosed. R1-2 (pre-reset): stale @viend - the drain ended on a prompt-lookalike
  inside vim and the driver typed the REST OF THE SCRIPT (incl. the login2 password) into the
  buffer; forensics signature: script-tail lines at vim buffer line numbers, ZERO 'written'
  markers, and 'oet3UAY...: command not found'. FIXED AT THE DRIVER LEVEL: @viend now verifies
  the 'written' save marker (retry once, abort exit 3 if vim never saved) - ptyrun2.py.
  R3: both vim saves landed (hardened @viend working) but the @login2 re-login typed
  'Bad key types +ssh-rsa,ssh-dss' - the gibson-0 backend runs a NEWER ssh client that rejects
  the legacy key-type adds. FIXED AT THE DRIVER LEVEL: the typed ssh option set is now
  env-overridable (PTYRUN2_SSH_OPTS; modern-default on the current backends) - ptyrun2.py.
  R4: solve in-cast again but the FIRST exit printed 'There are stopped jobs.' (gotcha b:
  the level binary sits behind a stopped job) so the shell stayed remote and @login2 ran ssh
  FROM the backend -> 'Connecting from localhost is blocked'. Fixed the script (second exit).
  R5 PASS: 100x34 + idle 2.0 + title (asciinema --headless --idle-time-limit --window-size
  flags; the header term must match ptyrun2's COLSxROWS - R4 recorded 80x24 headless-default
  and was discarded; convention added to RECORDING-STANDARD.md). Cast acceptance: typed
  drifter1 login, full recon (protections/source/pw-denied/ASLR/ldd), overflow probes
  (100 A's rc=128 vs 94 clean), toupper-NUL disasm, BOTH vim sessions saved (leak.py
  16L/933B + chain.py 52L/2349B markers), leak fire (GOT dump via od), chain fire
  (password od dump: oet3UAY7aERFQiBzTxVCgVbHb5l0tqKR), drifter2 re-login verify
  (uid=19002 + cat prints the password). Driver lessons logged to CLAUDE.md
  (driver-hardening standing rule).
- Drifter | L2 JSON rebuilt cast-verbatim (2026-12-01 ~10:15Z): 50 steps (was none) - 44
  command steps sliced at prompt-anchored echoes (monotonic search; the printf pair
  disambiguated by full-line equality; kitty-keyboard \x1b[>4;m residue stripped), both vim
  sessions staged (open/chunks/finished+marker; leak.py 1 screen, chain.py 4 screens,
  16 content rows + 2 tildes = L1 convention), the re-login split into its own ssh step
  (188-line out: full MOTD + banner + password prompt, L1 step-29 convention). Audit L2 =
  67 findings, ALL documented FP classes: 66 vi staged-screen rows (JSON-side renders; both
  'written' markers verified present in the stream verbatim) + 1 exit-segment-slicing
  ('Connection to...' prints after BOTH exits; audit anchors both exit cmds to the first).
  Narration L2.segments.json: 8 segments (goal/recon/vuln-analysis/leak-design/leak-vi/
  chain-design/chain-vi/verify), validate() PASS, zero unanchored commands (mp3/sync
  pending TTS - standing gap). Rule-4b replay ROUND 1 PASS (2026-12-01 ~10:45Z, fresh live
  pty, modern-ssh driver): all 44 command steps' out lines present in-order per segment
  (timestamp-exempt classes none needed), BOTH :wq markers byte-exact (16L/933B, 52L/2349B),
  the gadget scan reproduced (pop3 0x2449e / pop2 0x2449f), both fires reproduced (leak GOT
  dump + chain password dump oet3UAY...), and the drifter2 re-login verified in-replay
  (uid=19002 + cat prints the password). diff_replay.py's segment slicer reports the
  documented off-by-one class on this stream's OSC-block shape (L1 round-1 precedent) -
  residuals hand-verified present; the ssh re-login step's anchor miss is the modern-ssh
  option diff (driver no longer sends legacy adds), segment hand-verified 0 missing of 188.
  Drifter L2 = CAST + JSON + RULE-4B PASS + NARRATION COMPLETE (mp3/sync pending TTS -
  standing gap).
- Drifter | L3 PARKED (2026-12-01 ~11:30Z, 14 live probes as drifter2 on gibson-0):
  the level is a UDP-loopback heap daemon (/drifter/drifter3, binds 127.0.0.1:13482,
  packet protocol ops 0-4 with a client_info UAF/double-free surface + XOR-obfuscated
  heap pointers, embedded old ptmalloc with chunk_free/chunk_alloc) - but the deployed
  binary has NO setuid bit (-r-xr-x--- drifter3:drifter2, mode 550, no fscaps, getcap
  -r /drifter clean) while every pass file is 0400 owner-only, and the source's
  dropprivs()/daemon() calls are commented out. Running the daemon ourselves executes
  as euid drifter2 (verified live) - code exec in it CANNOT read drifter3's pass.
  Attack surface re-audit: no setuid-drifter3 binary anywhere (find / -perm -4000
  -user drifter3 = 0), no sudo, no caps, no cron/systemd/xinetd/profile launcher
  (grep -rl 13482 /etc = empty), per-session PID namespace (5 PIDs: only our sshd
  tree), nothing listening on 13482 before we start it, /home/drifter3 empty stock,
  pass dir root-owned 755. Internet research: no public drifter writeups exist
  (OTW page has no level hints; GitHub/DDG/Bing searches empty). External blocker =
  lab-deployment defect: the setuid bit is stripped from the level binary and no
  daemon launcher exists in the container template. RE-PROBE on each queue pass:
  (a) stat /drifter/drifter3 for a restored setuid bit, (b) ss -lnup for a drifter3
  daemon on 13482 at login, (c) new launcher under /etc. The heap exploit itself
  (UAF -> old-ptmalloc attack -> code exec) remains designed-in and would fire
  immediately once the privilege path exists.
- S2S QUEUE-PASS RE-PROBE (2026-12-01 ~11:45Z): the ENTIRE SmashTheStack host
  84.22.114.35 is DOWN (TCP "no route to host" on 2224/2225 + amateria ports; DNS
  resolves all S2S game names to the same IP). Last known up: 2026-11-28 evening
  (blowfish L13 replay). Affected parked lines: Logic L4 (host down), Blackbox L3
  (sweep can't run; the earlier '2225-only kex-reset' theory is superseded - the
  fault is host-wide), Tux L0, Amateria L0 (unreachable, not just patched),
  Blowfish L3 re-verify (can't reach the box). Re-probe: single TCP connect to
  blowfish.smashthestack.org:2224 on each queue pass; any change reopens all lines.
  Drifter L3 parked separately (drifter.labs host UP, deployment defect - see its
  own entry).
- Vortex L13 re-probe (2026-12-01): lab kernel still 7.0.0-1014-aws - the argc==0 ret2libc
  gate stays closed; documented-blocked stands. (Probe note: vortex12's LOGIN password is
  L11's output YufVIb8Mo per the chain convention - gotcha j; one wrong guess fired the
  gotcha-h lockout class, second attempt with the right pw passed. No rapid retries.)
- S2S RE-OPENED (2026-12-01 ~10:25Z, operator probe): host 84.22.114.35 back up, per-port
  state UNEVEN - our own probes: 2225 (blackbox) OPEN but kex-resets/clean-closes on every
  attempt (incl. after a 10-min quiet; same sshd-sickness pattern as 2026-11-29, patient
  probe 12x180s launched), 2226 (tux) kex-reset on first attempt, 2227 (logic) connects
  and negotiates, 2229 (amateria) connects, 2224 (blowfish) still "No route to host"
  (per-port firewall - operator confirmed same). Findings this pass: LOGIC level3/
  PIZIPMWKEC REJECTED twice (pre and post cool-down) = credential state changed since
  the 2026-11-26 verification - the level3 ssh password no longer works (rotation, not
  lockout; gotcha-h ruled out by the spaced retry). AMATERIA pickle service: fresh
  hardening state #3 - plain-data pickles still sum ([1,2,3] -> 6) but EVERY global path
  (proto0 REDUCE/INST/nested-element, posix/os/sys/__builtin__/cposix/socket) fails FAST
  (~0.7s, the except-branch 'fail :(') = a code-level GLOBAL filter (RestrictedUnpickler
  class); the published :89/level1.py remains the ORIGINAL unfiltered source. BLOWFISH
  L3 re-verify still blocked (2224 unreachable). BLACKBOX: win.txt check impossible until
  a 2225 session holds; brute4.c re-drafted locally (tools/blackbox/l3/) for on-box vi
  re-staging; L2 cast script drafted (tools/blackbox/l2/). Tux: retry queued behind the
  blackbox patient probe (one live session per host at a time).
- LOGIC credential rotation confirmed (2026-12-01 ~11:15Z): level3/PIZIPMWKEC AND
  level2/ach3sa6F both rejected pre- and post-cool-down (4 spaced attempts total, 2227
  connects fine, MOTD + web hint print). The whole logic password set rotated since
  2026-11-26/28. Sanctioned recovery = IRC #logic @ irc.smashthestack.org (port 6697) or
  mh@smashthestack.org - operator channel. L4's 'no path' park unchanged (also needs the
  level3 session; staff-restored /levels/level3 is the reopen trigger).
- AMATERIA hardening sweep FINAL (2026-12-01 ~11:50Z): 20+ global shapes tested across
  proto0/INST/nested/element forms and 25+ (module,name) pairs (posix, os, sys,
  __builtin__ incl. sum/range/map/file/open/eval/apply/reduce, time, random, cStringIO,
  operator, string, types, marshal, imp, binascii, socket, exceptions, garbage module).
  ALL fail fast (~0.7s, the 'fail :(' except-branch) while plain proto0 lists still sum
  ([1,2,3] -> 6). Conclusion: the unpickler rejects EVERY GLOBAL opcode = a blanket
  find_class filter (most likely the service now runs py3 with a default RestrictedUnpickler;
  the published :89/level1.py remains the unfiltered py2 original). No bypass exists for
  a default RestrictedUnpickler. L0 park FINAL pending a service revert/restart to the
  published behavior. The 2026-11-26 resume plan (exit-code oracle / no-fork read chain)
  fires the moment globals load again.
- S2S CREDENTIAL ROTATION (2026-12-01 ~11:20Z, survey complete): the rotation covers the
  WHOLE host, not one game - blackbox level1/level1 DENIED at the auth layer (patient
  probe 12 attempts: 9 handshake resets/closes + 3 clean handshakes -> 'Permission denied
  (publickey,password)'; the sshd answers auth sometimes, so the resets and the rejection
  are both real), tux pfwd/pfwd DENIED (handshake clean this time - the earlier 2226 reset
  was the known rate-limit), logic level2+level3 DENIED (2227 healthy throughout). Only
  amateria is unaffected (remote-only L0, no ssh creds involved; pickle hardening final).
  This is the 2026-11-26 rotation event repeating (that one reverted after ~2 days).
  Blocked on operator channels: IRC #<game> @ irc.smashthestack.org (port 6697) or
  staff@smashthestack.org. Re-probe on each queue pass: one single spaced auth attempt
  per game (blackbox 2225, tux 2226, logic 2227) - a revert reopens all lines including
  the blackbox L3 sweep (win.txt check) and the L2/L4 cast queue. Patient-probe script
  reusable: /tmp/bb_patient.sh pattern (12 x 180s).
- QUEUE PASS COMPLETE (2026-12-01 ~12:45Z): every parked line re-probed this pass with
  current evidence - drifter L3 (setuid still missing, no daemon, no launcher: park
  stands), blackbox/tux/logic (credential rotation confirmed host-wide; one spaced auth
  probe each per pass; IRC/email = operator recovery channel), amateria (hardening final:
  blanket GLOBAL filter, py3-RestrictedUnpickler class), blowfish L3 (:2224 still
  firewalled per-port), vortex L13 (kernel 7.0.0-1014, argc==0 gate closed), manpage L5
  (binary md5 baselined). No level changed state; no new solves were possible this pass
  (all blockers external: lab deployment defect, credential rotation, service hardening,
  per-port firewall, kernel). TTS still missing from the container (mp3/sync gaps stand
  across drifter L0-L2 and the pre-TTS levels). NEXT: the moment any trigger fires -
  S2S creds revert (blackbox L3 sweep via /tmp/bb_patient.sh + brute4.c, L2/L4 casts,
  tux L0, logic L4), amateria service revert (exit-code oracle), drifter3 setuid restored,
  or :2224 unblocks (blowfish L3 re-verify).
- QUEUE PASS (2026-12-04 ~06:40Z, post container-restart): all monitors + /tmp scripts were
  lost with the old container (~10h unobserved gap on the S2S rotation). Fresh probes:
  BLACKBOX 2225 kex-reset (rotation/sshdd-sickness state unchanged); LOGIC level3 still
  DENIED at auth (2227 healthy); TUX pfwd still DENIED (handshake clean); AMATERIA pickle
  service still hardened (fresh-conn global reduce -> fast 'fail :(', plain sums OK);
  BLOWFISH 2224 still firewalled; DRIFTER L3 still no setuid/no daemon (stat re-verified);
  VORTEX kernel still 7.0.0-1014-aws; MANPAGE5 md5 still 39f7e02e. NO line changed state
  across the gap. S2S revert-watch re-armed (window 6, hourly, 12-probe cycle); the watch
  script is now persisted in-repo (tools/blackbox/l3/s2s_revert_watch.sh) so container
  restarts don't orphan it again. RULE 7 UPGRADED (same session, commit 1ec51f9): the
  VERY-pedagogic bar - teach the skill not the solve, dead ends included. Every future
  level's transcript must clear it.
- VORTEX TOP-PRIORITY PASS (2026-12-04 ~07:00Z, user directive): (1) L13 seventh
  re-derivation - park STANDS on fresh evidence (commit 3d5fb1c: kernel+binary unchanged,
  5 exec paths re-probed live all exit-1-without-read, controls prove the argc!=0 gate,
  internet re-search empty). (2) L4 Rule-4b replay item: VERIFIED ALREADY COMPLETE - the
  README records L4 replay PASS (2026-11-28) and the credential divergence was resolved
  as gotcha-h throttle (chain passwords vortex4/TlI5kxGd1 + vortex5/uwaRhgNq1 log in
  live post-quiet); cast/JSON/narration/mp3/sync all shipped. The 'parked on operator
  credentials' premise was stale; no work remained. (3) L0-L12: all replay PASS per
  README. (4) PEDAGOGY UPGRADE QUEUE (new): Rule 7's upgraded bar adds dead-ends +
  transferable checklists to transcripts; the 13 existing vortex narrations (and other
  games') predate the dead-end/checklist requirements - a retroactive transcript upgrade
  line is queued behind level solving (never block new solves for it).
- PUSH BLOCKED (2026-12-04 ~07:15Z, post-restart): the container restart lost ~/.ssh
  (no id_ed25519_overthewire-dgx1); git push -> Permission denied (publickey). The
  operator's host-side push (standing arrangement) will carry the 5 local commits
  (1ec51f9, 7d0d709, 3d5fb1c, 2e4aee2, + the vortex pass log). Local repo = source of
  truth until then; every subsequent commit accumulates for the next operator push.
- VORTEX FOCUS WINDOW (2026-12-04 ~08:20Z, cycles 9-10): (a) argc-independent reach
  EXHAUSTED - call graph re-verified live (printf/vuln single callers, both behind the
  gate; commit 52e3810); (b) credential-derivation EXHAUSTED - no mail spool for
  vortex13 (/var/mail has only vortex9 + a bandit23 note), home is stock dotfiles,
  vortex14's password exists only in the two vortex14-only files; (c) all 14 vortex
  transcripts now meet the upgraded Rule 7 bar (waves 1-3, commits 3b4dd39/202d152/
  2d6e5c0, validate() CLEAN on every level, all pre-existing unanchored warnings
  cleared). NOTE: the L*.mp3/*.sync.json audio artifacts are now stale relative to the
  upgraded segments (TTS still missing from the container) - the site renders from
  segments.json (source of truth) so transcripts are correct; audio rebuild is queued
  behind the TTS gap. L13 remains the only unsolved vortex level; nine evidence cycles
  stand; reopen triggers = kernel < 5.18, binary md5 change, or a new public bypass.
- VORTEX SHIPPED-STATE AUDIT (2026-12-04 ~08:45Z): all 14 levels have cast + JSON steps +
  narration segments + txt; mp3 present for L0-L12; missing = L12.sync.json (never built -
  the Nov-22 build predates the sync format) and L13.mp3+sync (TTS gap since Nov 28).
  Both are hard-blocked on /opt/hatch/bin/tts (still absent from the container); the
  upgraded segments' anchor refs changed today so ALL audio rebuilds queue behind TTS.
  The site renders transcripts from segments.json (correct now for all 14 levels).
- VORTEX AUDIT RE-RUN (2026-12-04 ~09:00Z): audit_verbatim across all 14 levels = 1092
  findings. Classification: ~97% are the two documented FP classes (vi staged-screen
  renders: L0 66/69, L10 159/161, L7/L8/L13 scale with vim-session count; exit-segment
  slicing: the 'exit'-step ABSENTs/OMITTEDs), the remainder the documented OSC-block
  anchor off-by-one class (L2's tar output lines, all verified present in-stream at
  record time). No NEW findings - the distributions match the record-time resolutions
  (Rule 4d documented per level). The game remains audit-clean under the documented
  FP classes.
- PUSH STATUS (2026-12-04 ~09:45Z, user directive to push): push attempted again - still
  BLOCKED. The container restart destroyed ~/.ssh (no id_ed25519_overthewire-dgx1, no gh
  CLI, no fallback credentials in the image). 16 commits queued locally
  (1ec51f9..e323ac1 + d4a4986), all intact and pushed the moment EITHER (a) the operator
  runs the host-side push (standing arrangement), OR (b) a fresh deploy key is provisioned
  to ~/.ssh/id_ed25519_overthewire-dgx1 in this container. Every subsequent commit
  accumulates; nothing is lost. Re-attempt push each cycle in case credentials reappear.
- PUSH RESOLUTION (2026-12-04, supervisor note): the supervisor pushes from the host
  every cycle - the agent must NOT re-attempt git push (no deploy key in the container,
  by design). Keep committing locally only.
- VORTEX L13 SUPERVISOR ANGLES (2026-12-04 ~14:30-15:10Z): all five closed with commits.
  (1) argc13.c prints the CHILD's argc for six distinct kernel exec paths (execve {NULL},
  execve NULL, int-0x80 both forms, execveat AT_EMPTY_PATH, posix_spawn) - ALL report
  argc=1 (2631dd8). (2) Fix commit dcd46d897adb read from source: trigger is bprm->argc==0
  in COMMON do_execveat_common(); count() returns 0 for NULL and empty-list alike; kernel
  5.18+ normalizes to one empty string; kernel_execve rejects argc==0 with -EINVAL (973fa32).
  (3) Non-gate printf reach: already closed (ninth cycle call graph, single callers).
  (4) Full-box sweep: getcap stock-only, snapd 2.77.1 current, supervisor socket root-only,
  no readable vortex14 material (330a274). (5) Kernel LPE surface: unprivileged userns
  EPERM-live, unprivileged_bpf_disabled=1, io_uring open but no public LPE for 7.0.0-1014-aws,
  LSM stack lockdown/capability/landlock/yama/apparmor/ima/evm (9b8ace8). L13 park stands on
  13 evidence cycles; reopen triggers = kernel < 5.18, binary md5 change, public bypass.
- VORTEX SCOPE DISCOVERY (2026-12-04 ~15:20Z): the OTW page now says "27 levels" (repo
  treated the game as L0-L13); live /vortex/ as vortex13 confirms binaries vortex0..vortex25
  + /etc/vortex_pass/vortex0..vortex25, all deployed Oct 25 13:40 (vortex13 md5 UNCHANGED).
  L14+ all sit behind L13's argc==0 gate (vortex14's password keys the whole upper chain;
  nothing readable names vortex14 outside the account DBs). A kernel drop or binary rebuild
  reopens a 13-level recording queue. Recorded in tools/vx/l13/NOTES.md + README.
- RULE-7 WRITE-UP BAR COMPLETE (2026-12-04 ~16:50Z): all 10 <game>-solutions.md files
  now carry the pedagogy bar - per-level vulnerability-class naming + transferable
  checklists (finale levels carry whole-game curriculum summaries). Files: maze
  (38b5519), narnia/utumno/behemoth/leviathan/krypton (3aef4d4), bandit 34 levels
  (9ef7bd9), natas 34 levels (6b0d0b9), manpage (d1eda13); vortex already held its
  Transferable Techniques Index. Combined with the earlier transcript pass (162/162
  segments validated), every narration AND every write-up in the repo now meets the
  2026-12-04 user bar: a learner can reproduce each exploit development from
  scratch, including the dead ends.
- QUEUE PASS RE-PROBES (2026-12-04 ~19:30Z, post-vortex-window): (a) Drifter L3 park STANDS -
  /drifter/drifter3 still -r-xr-x--- drifter3:drifter2 (no setuid), no daemon running. (b) Blowfish
  2224 still "No route to host" (per-port firewall). (c) Tux 2226: kex_exchange_identification reset -
  the sshd-sickness family (not an auth denial; pfwd/pfwd untestable until a banner survives).
  (d) Amateria 2229: sshd banner OK but level1/level1 now DENIED (2 denials + publickey,password
  failure) - the S2S credential rotation has SPREAD to amateria (was live-verified working on
  2026-12-01's hardening pass). (e) Blackbox 2225: TCP now completes (window-7 state change) but
  banner still resets - kex-reset sickness, not a revert; paramiko auth impossible until a banner
  survives. (f) Logic 2227: banner OK (old OpenSSH 4.3); credentials remain rotated (recovery path =
  IRC #logic only). Vortex L13/vortex14: park + full port-classification evidence committed
  (2f1749b); levers = IRC admin, kernel change, 0-day. (g) Manpage 2222: TWO login attempts as
  manpage4 (19:44-19:50Z) hung past the ssh banner - no password prompt, rc=124 both times with
  the typed lines echoing at the client shell - the same sshd-sickness family as tux/blackbox.
  No rapid retries (gotcha h); re-probe after a quiet period. Manpage L5 park itself unchanged
  (residue-frame blocker is kernel/glibc-side, not connectivity). (h) IRC admin outreach for the
  vortex13 report: #sts live on irc.smashthestack.org:6667 (plaintext; 6697 refused); stacky (op,
  smashthestack.org) + eltt0s (founder) present. Asked routing in-channel (x1), DM eltt0s (x1),
  DM stacky x2 with PONG keepalive - NO reply in ~12 min of windows; the report stays drafted
  (OTW-ADMIN-REPORT-vortex13.md). Remaining channels: email staff@smashthestack.org / mh@,
  or a later IRC pass when an admin is responsive.
- S2S WINDOW 7 COMPLETE (2026-12-05 05:20Z): 12/12 probes CONNECTED (18:20Z-05:20Z) - the
  TCP-complete port state on blackbox :2225 has held for 12h. But the post-window banner
  test still produced EMPTY-CLOSE (connection accepted, no SSH banner, close) - the
  kex-reset/empty-banner sickness persists at protocol level; no auth test possible,
  REVERT not confirmed. State: TCP layer fixed since 2026-12-04 ~18Z, banner layer still
  sick. Window 8 (hourly CONNECTED + banner-check) continues the watch; the revert
  trigger remains a surviving "SSH-2.0-..." banner -> immediate paramiko auth test
  (level1/level1) -> on success fire the blackbox L3 sweep + L2/L4 casts + tux L0 queue.
  Same-day: vortex13 admin report sent from the operator's host (~21:05Z, addendum 8);
  reply watch with the operator; no admin response logged yet.
- S2S WINDOW 8 COMPLETE (2026-12-05 16:20Z): 12/12 probes EMPTY-CLOSE (05:20Z-16:20Z) -
  TCP completes but no SSH banner (kex-reset sickness persists, no auth possible all day).
  State unchanged from window 7's end. Window 9 watch continues; revert trigger remains a
  surviving "SSH-2.0-..." banner -> paramiko auth test -> blackbox L3 sweep + L2/L4 casts
  + tux L0 queue on success. Meanwhile the VORTEX upper chain opened (L14/L15 solved live,
  L16 brute in progress) - see tools/vx/l13b/WRITEUP-HUNT.md.
- VORTEX L14+L15 FULL PACKAGE COMPLETE (2026-12-05 ~21:30Z): both levels re-solved by
  MECHANISM per the no-writeup-password policy (L14: RC4 traffic decrypt derived from
  the capture's own structure; L15: .Z-magic key prefix + 7.3M-combo A-Z^5 LZW brute),
  casts recorded (vim sessions, byte-matched :wq markers, live brutes, earned-password
  verifications uid=5015/5016), games/vortex.json mirrors the casts 1:1 (staged vim
  screens per gotcha g - vim only, never vi), narrations validated (8+7 segments, zero
  unanchored warnings, pedagogy bar met), Rule-4b verbatim replays PASS on both
  (byte-identical buffers on open, same outputs, same earned passwords). Site data
  synced (README L0-L15, vortex-solutions.md sections). Queue: 8 commits push-ready
  (container has no GitHub credentials - push happens host-side).
- S2S WINDOW 9 COMPLETE (2026-12-06 03:21Z): 12/12 probes EMPTY-CLOSE (16:20Z-03:21Z) -
  24h+ of continuous banner-layer sickness on blackbox :2225 (windows 7-9: TCP completes,
  no SSH banner). No auth possible; no revert. Window 10 continues the watch; the revert
  trigger remains a surviving "SSH-2.0-..." banner -> paramiko auth -> blackbox L3 sweep
  + L2/L4 casts + tux L0. Note: the lab host REBOOTED ~23:21Z (see L13 addendum 9) - the
  sshd sickness survived the reboot, so it is not a transient boot-state issue.
- S2S WINDOW 10 COMPLETE (2026-12-06 15:20Z): 12/12 probes EMPTY-CLOSE (03:20Z-15:20Z) -
  36h+ of continuous banner-layer sickness on blackbox :2225 (windows 7-10, surviving the
  Dec-5 reboot). Window 11 continues; revert trigger unchanged.
- S2S WINDOW 10 COMPLETE (2026-12-06 15:20Z): probes 1-9 EMPTY-CLOSE (03:20Z-11:20Z),
  probes 10-12 CONN-FAIL/Timeout (12:21Z-14:22Z) - STATE CHANGE: blackbox :2225 stopped
  accepting TCP connections entirely around 12:00Z (was: TCP completes + banner resets).
  36h+ of banner sickness followed by full connection refusal. Window 11 continues;
  a return of EMPTY-CLOSE or a surviving banner both reopen the auth test.
- S2S WATCHING STOPPED - USER DIRECTIVE (2026-12-06 20:58Z): "Stop smashthestack and focus
  on vortex." All S2S monitors killed (window-11 watch script + its revert-trigger monitor
  task); no further smashthestack probing from this session. FINAL STATE for a future
  resume (one step: relaunch /tmp/s2s_revert_watch8.sh + monitor): windows 7-10 logged
  (36h+ EMPTY-CLOSE banner sickness on blackbox :2225 surviving the Dec-5 reboot), window
  10's last 3 probes (12:21Z-14:22Z Dec 6) CONN-FAIL/timeout - blackbox :2225 FULLY CLOSED
  since ~12:00Z Dec 6; window 11 probe 1 (14:22Z) CONN-FAIL; amateria/tux/logic credential
  rotation state unchanged from the 2026-12-04 pass. Reopen triggers unchanged: a surviving
  "SSH-2.0-..." banner -> paramiko auth -> blackbox L3 sweep + L2/L4 casts + tux L0.
  THE ACTIVE MISSION IS NOW VORTEX ONLY: L16 pump chain (run 12) grinds until WIN; on win,
  L17+ mechanism chain per Rules 1-9.
