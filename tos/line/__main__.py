"""Line-mode entry point for AX.25 nodes (ax25d / URONode) and telnet testing.

  python -m tos.line [CALLSIGN] [--baud N] [--brief] [--eol cr|crlf|lf]
                     [--idle SECONDS] [--allow FILE]

The node runs this once per connection with the caller's callsign (%u) and wires
the connection to stdin/stdout. Saves are per callsign (SSID stripped) under
QCTS_SAVE_DIR. Tracebacks go to QCTS_SAVE_DIR/line-errors.log, never to the
connection.
"""
from __future__ import annotations

import argparse
import errno
import fcntl
import os
import re
import select
import signal
import time
import traceback

from ..engine.content import get_content
from ..engine.state import save_dir
from .session import Session

EOLS = {"cr": b"\r", "crlf": b"\r\n", "lf": b"\n"}


def base_call(call: str) -> str:
    """KN4ABC-7 -> KN4ABC. Anything that isn't a plausible callsign becomes ''."""
    call = call.strip().upper().split("-", 1)[0]
    return call if re.fullmatch(r"[A-Z0-9]{3,7}", call) else ""


def allowed(call: str, path: str | None) -> bool:
    if not path:
        return True
    try:
        with open(path, encoding="utf-8") as f:
            calls = {base_call(l.split("#", 1)[0]) for l in f}
    except OSError:
        return False  # a configured but unreadable allowlist fails closed
    return call in calls


HANGUPS = {errno.EPIPE, errno.ECONNRESET, errno.ENOTCONN, errno.EIO, errno.EBADF}


class Out:
    """Writes replies to the connection.

    An AX.25 socket refuses any single write larger than the interface MTU, and kissattach
    sets that MTU from the axports paclen (often 128 or less). So replies go out in chunks,
    and a chunk the kernel calls too big (EMSGSIZE) is halved and retried.
    """

    def __init__(self, eol: bytes, baud: int, chunk: int = 128):
        self.eol, self.baud, self.chunk = eol, baud, chunk
        self.sent = 0

    def _send(self, data: bytes) -> None:
        i = 0
        while i < len(data):
            piece = data[i:i + self.chunk]
            if i + len(piece) < len(data):
                # End each frame on a line break when one fits: chat-style packet apps
                # (Packet Commander) show every frame as its own message.
                cut = piece.rfind(self.eol)
                if cut > 0:
                    piece = piece[:cut + len(self.eol)]
            try:
                n = os.write(1, piece)
            except OSError as e:
                if e.errno == errno.EMSGSIZE and self.chunk > 16:
                    self.chunk //= 2
                    continue
                raise
            i += n
            if self.baud:
                time.sleep(n * 10 / self.baud)  # throttle: 10 bits per byte on async serial

    def write(self, text: str) -> None:
        if not text:
            return
        data = text.replace("\r\n", "\n").replace("\n", "\r").encode("ascii", "replace")
        data = data.replace(b"\r", self.eol)
        if not data.endswith(self.eol):
            data += b" "  # prompts end with a space so the cursor sits after '>'
        self.sent += len(data)
        self._send(data)


def active_sessions(sdir, mine: str) -> int:
    """Count other callsigns currently holding their session lock."""
    n = 0
    for p in sdir.glob("*.lock"):
        if str(p) == mine:
            continue
        try:
            with open(p) as f:
                try:
                    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError:
                    n += 1  # held: that player is connected
        except OSError:
            pass
    return n


def lines_in(idle: float):
    """Yield input lines split on CR, LF or CRLF. Yields None on idle timeout; stops at EOF."""
    buf = b""
    while True:
        while True:
            m = re.search(rb"\r\n|\r|\n", buf)
            if not m:
                break
            line, buf = buf[:m.start()], buf[m.end():]
            if m.group() == b"\r" and not buf:
                # a lone CR at the end of a read may be the first half of CRLF
                r, _, _ = select.select([0], [], [], 0.05)
                if r:
                    nxt = os.read(0, 1)
                    if nxt and nxt != b"\n":
                        buf = nxt
            yield line.decode("latin-1")
        r, _, _ = select.select([0], [], [], idle)
        if not r:
            yield None
            return
        chunk = os.read(0, 1024)
        if not chunk:
            return
        buf += chunk
        if len(buf) > 4096:  # nobody types this much at 1200 baud
            buf = buf[-256:]


def main() -> None:
    ap = argparse.ArgumentParser(prog="qcts-line")
    ap.add_argument("call", nargs="?", default="")
    ap.add_argument("--baud", type=int, default=0, help="throttle output to N baud (testing)")
    ap.add_argument("--brief", action="store_true", help="no map on arrival")
    ap.add_argument("--eol", choices=EOLS, default="cr", help="line ending: cr for AX.25, crlf for telnet")
    ap.add_argument("--idle", type=float, default=600, help="seconds of silence before save + disconnect")
    ap.add_argument("--allow", default=os.environ.get("QCTS_ALLOW"), help="allowlist file, one callsign per line")
    ap.add_argument("--max-sessions", type=int, default=int(os.environ.get("QCTS_MAX_SESSIONS", "3")),
                    help="players at once; one 1200-baud channel can't carry more")
    args = ap.parse_args()

    out = Out(EOLS[args.eol], args.baud)
    call = base_call(args.call) if args.call else "LOCAL"
    if not call or not allowed(call, args.allow):
        out.write(f"Queen City is invite-only. {call or 'Unknown station'} isn't on the list. 73.\n")
        return

    sdir = save_dir()
    sdir.mkdir(parents=True, exist_ok=True)
    lock = open(sdir / f"{call}.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        out.write(f"{call} is already connected. One session per callsign. 73.\n")
        return
    if active_sessions(sdir, lock.name) >= args.max_sessions:
        out.write(f"Queen City is full ({args.max_sessions} players on the channel). Try again later. 73.\n")
        lock.close()
        return

    def hangup(signum, frame):
        raise SystemExit(0)

    signal.signal(signal.SIGHUP, hangup)  # node tearing the link down
    signal.signal(signal.SIGTERM, hangup)
    session = Session(get_content(), slot=call, brief=args.brief)
    try:
        out.write(f"QCTS v{_version()} - hello {call}\n" + session.start())
        for line in lines_in(args.idle):
            if line is None:
                session.save()
                out.write("\nIdle too long. Game saved. 73.\n")
                return
            try:
                reply = session.handle(line)
            except Exception:
                with open(sdir / "line-errors.log", "a") as f:
                    f.write(f"--- {time.ctime()} {call} input={line!r}\n{traceback.format_exc()}")
                session.save()
                out.write("\nSomething broke on our end. Game saved; reconnect to continue. 73.\n")
                return
            out.write(reply)
            if session.done:
                if not reply.endswith("\n"):
                    out.write("\n")  # the goodbye already ends its line: no empty frame
                return
    except OSError as e:
        if e.errno not in HANGUPS:  # a real fault, not the caller leaving: leave a trace
            with open(sdir / "line-errors.log", "a") as f:
                f.write(f"--- {time.ctime()} {call} {e!r}\n{traceback.format_exc()}")
    finally:
        if not session.done:
            session.save()  # EOF, dropped link, hangup, idle: always keep progress
        lock.close()


def _version() -> str:
    """From pyproject.toml beside the package (deploy layout and checkouts), else installed metadata."""
    try:
        from pathlib import Path
        text = (Path(__file__).resolve().parents[2] / "pyproject.toml").read_text()
        return re.search(r'^version = "([^"]+)"', text, re.M).group(1)
    except Exception:
        pass
    try:
        from importlib.metadata import version
        return version("queen-city-tos")
    except Exception:
        return "dev"


if __name__ == "__main__":
    main()
