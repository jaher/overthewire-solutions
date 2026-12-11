#!/usr/bin/env python3
"""ptyrun2: like ptyrun, but the cast OPENS WITH THE TYPED SSH LOGIN.
Usage: ptyrun2.py HOST PORT USER PASS CMDFILE [COLSxROWS]
The pty starts a plain bash; the first typed line is `ssh user@host -p PORT`
(visible), the password is typed at ssh's prompt (hidden by ssh but the prompt
shows), the MOTD/banner prints, then CMDFILE's commands run on the remote."""
import os, pty, sys, select, time, termios, struct, fcntl

host, port, user, pw, cmdfile = sys.argv[1:6]
typeblanks_collect = False
size = sys.argv[6] if len(sys.argv) > 6 else "100x34"
cols, rows = (int(x) for x in size.split("x"))


# The typed ssh option set: some lab backends (gibson-0) run a newer ssh that
# rejects HostKeyAlgorithms=+ssh-rsa,ssh-dss ("Bad key types", drifter L2 round 3),
# so the legacy adds are an env override (PTYRUN2_SSH_OPTS) - default keeps them
# for backends that still need them.
_SSH_OPTS_DEF = "-o HostKeyAlgorithms=+ssh-rsa,ssh-dss -o KexAlgorithms=+diffie-hellman-group1-sha1,diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1"
_SSH_OPTS = os.environ.get("PTYRUN2_SSH_OPTS", _SSH_OPTS_DEF)
SSH_OPTS = _SSH_OPTS   # the f-string placeholder name

cmds = []
for line in open(cmdfile, encoding="latin-1"):
    line = line.rstrip("\n")
    # NOTE: blank cmdfile lines are dropped everywhere - INCLUDING inside
    # @vi blocks. That is the historical cast behavior: the casts' own
    # drivers dropped blank buffer lines the same way, so the :wq markers
    # in the casts (e.g. maze L6 sc.py 43L/2262B for a 45-line source)
    # already reflect blanks-missing saves. Keeping blanks here would make
    # replays save 46L/2265B and DIVERGE from the cast's marker.
    # Exception: after a "@typeblanks" directive, blank lines inside the
    # next @vim/@vi block are typed into the buffer (vortex L5 re-record:
    # the cast's crack5.py saved 29L/924B WITH its 4 blank lines).
    if line.strip() == "@typeblanks":
        typeblanks_collect = True
        continue
    if line.strip() == "@typeblanks-off":
        typeblanks_collect = False
        continue
    if not line.strip() or line.lstrip().startswith("#cmd"):
        if typeblanks_collect and not line.strip():
            cmds.append("")
        continue
    cmds.append(line)

env = dict(os.environ)
env["PATH"] = "/home/claude/bin:" + env.get("PATH", "")   # vi/vim live here

pid, fd = pty.fork()
if pid == 0:
    os.execvpe("bash", ["bash", "--noprofile", "--norc"], env)

fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", rows, cols, 0, 0))

def drain(idle=0.6, maxwait=180.0, wait_prompt=True):
    out = b""
    last = time.time()
    start = time.time()
    while time.time() - start < maxwait:
        r, _, _ = select.select([fd], [], [], 0.1)
        if r:
            try:
                chunk = os.read(fd, 65536)
            except OSError:
                break
            if not chunk:
                break
            out += chunk
            sys.stdout.write(chunk.decode("utf-8", "replace"))
            sys.stdout.flush()
            last = time.time()
            if wait_prompt and out.rstrip().endswith((b"$ ", b"# ", b">>", b">> ", b"$", b"#")):
                break
        elif not wait_prompt and time.time() - last > idle:
            break
    return out

def send(s):
    os.write(fd, s.encode("latin-1"))   # cmdfile is latin-1: bytes pass through 1:1

# start in the local (client) shell
drain(maxwait=3, wait_prompt=False)
send("export PS1='client$ '\r")
time.sleep(0.4)
drain(maxwait=2, wait_prompt=False)

# THE TYPED SSH LOGIN (visible in the cast)
send(f"ssh -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=15 -o ServerAliveCountMax=4 {SSH_OPTS} {user}@{host} -p {port}\r")
# wait for the password prompt (watch for 'password')
buf = b""
deadline = time.time() + 30
last_data = time.time()
while time.time() < deadline and time.time() - last_data < 45:
    r, _, _ = select.select([fd], [], [], 0.2)
    if not r:
        continue
    try:
        chunk = os.read(fd, 65536)
    except OSError:
        break
    if not chunk:
        break
    buf += chunk
    last_data = time.time()
    deadline = max(deadline, time.time() + 30)  # banner still flowing: keep waiting
    sys.stdout.write(chunk.decode("utf-8", "replace"))
    sys.stdout.flush()
    if b"password:" in buf:
        break
time.sleep(0.4)
send(pw + "\r")
# wait for the remote prompt
drain(idle=1.0, maxwait=25, wait_prompt=True)

in_vim = False
typeblanks = False
vi_skip_final_nl = False
for line in cmds:
    if line == "@typeblanks":
        typeblanks = True
        continue
    if line == "@typeblanks-off":
        typeblanks = False
        continue
    if line == "@nofinalnl":
        vi_skip_final_nl = True
        continue
    if in_vim and not line.startswith("@"):
        if line == "" and typeblanks:
            # blank buffer line (kept by @typeblanks): just the newline
            send("\r"); time.sleep(0.35)
            continue
        # inside vi: type the line char-by-char into insert mode (\r = newline in buffer).
        # Drain WHILE typing (non-blocking select before each char): vim's redraws must
        # never fill the pty output buffer - a full buffer stalls the whole session
        # (manpage L0 rec6/rec7: vim stopped consuming/echoing mid-buffer).
        import select as _sel
        lead = len(line) - len(line.lstrip())
        for idx, ch in enumerate(line):
            r, _, _ = _sel.select([fd], [], [], 0)
            if r:
                try:
                    chunk = os.read(fd, 65536)
                    if chunk:
                        sys.stdout.write(chunk.decode("utf-8", "replace"))
                        sys.stdout.flush()
                except OSError:
                    pass
            send(ch)
            time.sleep(0.02)                # let vim finish its redraw (vim9 redraws the ruler
            if idx + 1 == lead:             # between chars at a faster pace - mangles the buffer)
                time.sleep(0.08)            # settle after the leading indent
        # The trailing \r creates an empty cursor line 10 that vim writes on
        # :wq - a session that edited a pre-existing file down to N lines shows
        # "N L" without it (blowfish L13's l13launch.py: cast 9L/315C, replay
        # typed 10L/316C). A "@nofinalnl" directive before the LAST buffer line
        # omits this final \r so the buffer ends exactly at that line.
        if vi_skip_final_nl:
            vi_skip_final_nl = False
        else:
            send("\r")
        time.sleep(0.5)
        continue
    if line.startswith("@viend"):
        # exit insert mode, write+quit, back to shell - and VERIFY the save
        # marker. A failed :wq leaves vim in insert mode and the driver then
        # types the REST OF THE SCRIPT into the buffer (drifter L2 rounds 1-2:
        # chain.py's session swallowed the tail incl. the login2 password,
        # zero 'written' markers in the whole cast). The drain's prompt
        # lookalikes cannot distinguish a saved session from a stuck one;
        # the 'written' marker can.
        def _vi_save_verify():
            buf = b""
            deadline = time.time() + 25
            last = time.time()
            while time.time() < deadline and time.time() - last < 10:
                r, _, _ = select.select([fd], [], [], 0.2)
                if r:
                    try:
                        chunk = os.read(fd, 65536)
                    except OSError:
                        return buf, True
                    if not chunk:
                        return buf, True
                    buf += chunk
                    last = time.time()
                    sys.stdout.write(chunk.decode("utf-8", "replace"))
                    sys.stdout.flush()
                    if b"written\r" in buf or b"written\n" in buf or b"written" in buf and b'"' in buf:
                        return buf, True
                # gotcha (d): vim teardown after a large :wq emits nothing -
                # keep waiting rather than retrying during a normal settle
            return buf, False
        send("\x1b"); time.sleep(0.4)
        send(":wq\r")
        buf, ok = _vi_save_verify()
        if not ok:
            # one retry: ESC (out of any mode) + :wq again, then re-verify
            send("\x1b"); time.sleep(0.4)
            send(":wq\r")
            buf2, ok = _vi_save_verify()
            buf += buf2
        if not ok:
            sys.stderr.write("\n@@@ ptyrun2: :wq save marker NOT seen - vim never saved; ABORTING (typing on would corrupt the session)\n")
            sys.stderr.flush()
            try: os.close(fd)
            except OSError: pass
            os.waitpid(pid, os.WNOHANG)
            sys.exit(3)
        in_vim = False
        vi_skip_final_nl = False   # a dangling flag must not skip the NEXT session's first \r
        drain(idle=1.0, maxwait=30, wait_prompt=True)
        continue
    if line.startswith("@vim "):
        # "@vim FILE": same editor flow but types "vim FILE" - the site's
        # vimFileOf regex stages only /^vim\s/ commands (CLAUDE.md gotcha g).
        path = line[5:].strip()
        send("vim " + path + "\r")
        out = drain(idle=1.2, maxwait=20, wait_prompt=False)
        if b"Press ENTER" in out:
            send("\r"); drain(idle=0.6, maxwait=5, wait_prompt=False)
        send("\x1b"); time.sleep(0.3)
        send(":set noai nocin nosi indentexpr= formatoptions=\r"); time.sleep(0.6)
        send("ggdG"); time.sleep(0.5)
        send("i"); time.sleep(0.8)
        in_vim = True
        continue
    if line.startswith("@vi "):
        # open vi on FILE, wait for editor, enter insert mode
        path = line[4:].strip()
        send("vi " + path + "\r")
        out = drain(idle=1.2, maxwait=20, wait_prompt=False)
        if b"Press ENTER" in out:
            send("\r"); drain(idle=0.6, maxwait=5, wait_prompt=False)
        send("\x1b"); time.sleep(0.3)      # ensure normal mode
        send(":set noai nocin nosi indentexpr= formatoptions=\r"); time.sleep(0.6)
        send("ggdG"); time.sleep(0.5)       # clear the buffer
        send("i"); time.sleep(0.8)
        in_vim = True
        continue
    if line.startswith("@sleep "):
        time.sleep(float(line.split()[1]))
        continue
    if line.startswith("@literal "):
        text = line[len("@literal "):]
        text = text.replace("\\x1b", "\x1b").replace("\\t", "\t").replace("\\r", "\r").replace("\\x04", "\x04")
        send(text)
        time.sleep(0.25)
        continue
    if line == "@sshtyped":
        # typed ssh from the CURRENT shell (client$ after a logout): same
        # credential flow as @login2 but no shell-context assumption.
        # Drain FIRST: the preceding @line exit's idle-drain can end before
        # 'logout'/'Connection closed' arrive - typing then lands in the
        # DYING ssh's raw-mode tty, which eats it silently (no echo), the
        # 30s password deadline expires, and the password gets typed at the
        # client prompt (vortex L9 replay run 1). Waiting out the teardown
        # makes the send land at a live bash prompt.
        drain(idle=0.8, maxwait=10, wait_prompt=False)
        l2u, l2p = os.environ["PTYRUN2_LOGIN2"].split(":", 1)
        send(f"ssh -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=15 -o ServerAliveCountMax=4 {SSH_OPTS} {l2u}@{host} -p {port}\r")
        buf2 = b""
        deadline = time.time() + 30
        last_data = time.time()
        while time.time() < deadline and time.time() - last_data < 45:
            r, _, _ = select.select([fd], [], [], 0.2)
            if r:
                try:
                    chunk = os.read(fd, 65536)
                except OSError:
                    break
                if not chunk:
                    break
                buf2 += chunk
                last_data = time.time()
                deadline = max(deadline, time.time() + 30)  # banner still flowing
                sys.stdout.write(chunk.decode("utf-8", "replace"))
                sys.stdout.flush()
                if b"password:" in buf2:
                    break
        time.sleep(0.4)
        send(l2p + "\r")
        drain(idle=1.0, maxwait=25, wait_prompt=True)
        continue
    if line == "@login2":
        # mid-cast re-login to a second account (vortex L3+: exit -> new ssh).
        # Credentials come from PTYRUN2_LOGIN2="user:pw" (same host/port).
        # Same teardown-drain as @sshtyped: wait out the old connection's
        # logout/Connection-closed before typing the new ssh line.
        drain(idle=0.8, maxwait=10, wait_prompt=False)
        l2u, l2p = os.environ["PTYRUN2_LOGIN2"].split(":", 1)
        send(f"ssh -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=15 -o ServerAliveCountMax=4 {SSH_OPTS} {l2u}@{host} -p {port}\r")
        buf2 = b""
        deadline = time.time() + 30
        last_data = time.time()
        while time.time() < deadline and time.time() - last_data < 45:
            r, _, _ = select.select([fd], [], [], 0.2)
            if r:
                try:
                    chunk = os.read(fd, 65536)
                except OSError:
                    break
                if not chunk:
                    break
                buf2 += chunk
                last_data = time.time()
                deadline = max(deadline, time.time() + 30)  # banner still flowing
                sys.stdout.write(chunk.decode("utf-8", "replace"))
                sys.stdout.flush()
                if b"password:" in buf2:
                    break
        time.sleep(0.4)
        send(l2p + "\r")
        drain(idle=1.0, maxwait=25, wait_prompt=True)
        continue
    if line == "@line":
        send("\r")
        time.sleep(0.35)
        continue
    if line.startswith("@line "):
        send(line[len("@line "):] + "\r")
        # wait for the prompt before typing the next command: a blind sleep
        # types ahead into long-running commands (sleep 4, cracks) and the
        # outputs interleave wrong (vortex L6 replay: five commands typed
        # ahead through a 4-second sleep)
        drain(idle=0.6, maxwait=300.0, wait_prompt=False)
        continue
    if line.startswith("@nowait "):
        send(line[len("@nowait "):] + "\n")
        time.sleep(0.35)
        continue
    if line.startswith("@waitlong "):
        # "@waitlong <seconds> <token> <text-to-send-after>" - waitfor with a
        # custom deadline (multi-hour brute/grind steps exceed the 2400s
        # @waitfor cap; vortex L16 pump: median win ~2h+)
        parts = line.split(" ", 3)
        deadline = time.time() + float(parts[1])
        token, rest = parts[2], parts[3]
        buf = b""
        while time.time() < deadline:
            r, _, _ = select.select([fd], [], [], 0.2)
            if r:
                try:
                    chunk = os.read(fd, 65536)
                except OSError:
                    break
                if not chunk:
                    break
                buf += chunk
                sys.stdout.write(chunk.decode("utf-8", "replace"))
                sys.stdout.flush()
                if token.encode() in buf:
                    break
        time.sleep(0.4)
        if rest and rest != "-":
            for ch in rest:
                send(ch)
                time.sleep(0.06)
            send("\r")
        continue
    if line.startswith("@waitfor "):
        # "@waitfor <token> <text-to-send-after>" - wait until token appears
        _, token, rest = line.split(" ", 2)
        buf = b""
        deadline = time.time() + 2400   # long waits (behemoth2 sleeps 2000s)
        while time.time() < deadline:
            r, _, _ = select.select([fd], [], [], 0.2)
            if r:
                try:
                    chunk = os.read(fd, 65536)
                except OSError:
                    break
                if not chunk:
                    break
                buf += chunk
                sys.stdout.write(chunk.decode("utf-8", "replace"))
                sys.stdout.flush()
                if token.encode() in buf:
                    break
        time.sleep(0.4)
        if rest and rest != "-":
            # char-by-char with settle delays: a single bulk write into a
            # congested pty drops bytes under the lab's throttling (vortex
            # L5 replay: 'rlTf6' arrived as 't:74' -> Incorrect password)
            for ch in rest:
                send(ch)
                time.sleep(0.06)
            send("\r")
        continue
    if line.startswith("@wait "):
        n, rest = line[len("@wait "):].split(" ", 1)
        send(rest + "\n")
        drain(maxwait=float(n))
        continue
    if line.startswith("@slow "):
        # type slowly, char by char (for pasted code blocks)
        _, rest = line.split(" ", 1)
        for ch in rest:
            send(ch)
            time.sleep(0.004)
        send("\r")
        drain(maxwait=120.0)
        continue
    send(line + "\n")
    drain(maxwait=180.0)

# leave the remote shell, then the client shell
send("exit\r")
drain(idle=0.5, maxwait=10)
send("exit\r")
drain(idle=0.5, maxwait=10)
try:
    os.waitpid(pid, 0)
except ChildProcessError:
    pass
