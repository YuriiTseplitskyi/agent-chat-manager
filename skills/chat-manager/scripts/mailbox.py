#!/usr/bin/env python3
"""File mailbox between a manager chat and its task chats. Standard library only, no network.

It is the fallback for agents that cannot message or read another chat, and the safety net for
those that can: a chat that died (usage limit, power cut, crash) never reports, so its deadline
passes and the manager is told.

  report <ID> --status done|question|blocked|failed (--text T | --file F)   task chat -> manager
  expect <ID> --hours H [--note N]   manager: a report for ID is due within H hours
  clear  <ID>                        manager: stop expecting a report for ID
  list                               unread reports and expectations, changes nothing
  read                               print unread reports, then archive them
  wait [--interval S] [--timeout H]  block until a report arrives or a deadline passes, then print

Data folder: --dir, else $AGENT_MANAGER_HOME, else ./.agent-manager if it exists, else
~/.agent-manager. Exit codes: 0 ok (for wait: something needs the manager), 2 bad input,
3 wait timed out with nothing to do.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

STATUSES = ("done", "question", "blocked", "failed")
ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")


def data_dir(arg: str | None) -> Path:
    if arg:
        return Path(arg).expanduser()
    if os.environ.get("AGENT_MANAGER_HOME"):
        return Path(os.environ["AGENT_MANAGER_HOME"]).expanduser()
    local = Path.cwd() / ".agent-manager"
    return local if local.is_dir() else Path.home() / ".agent-manager"


def task_id(value: str) -> str:
    if not ID_RE.fullmatch(value):
        raise argparse.ArgumentTypeError("task ID: letters, digits, '.', '_' and '-' only")
    return value


def hours(value: str) -> float:
    number = float(value)
    if not 0 < number <= 24 * 365:
        raise argparse.ArgumentTypeError("hours must be above 0 and at most a year")
    return number


def seconds(value: str) -> float:
    number = float(value)
    if not 1 <= number <= 3600:
        raise argparse.ArgumentTypeError("interval must be 1 to 3600 seconds")
    return number


def write_atomic(path: Path, text: str) -> None:
    """A reader never sees half a file: write beside it, then rename."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def unread(base: Path) -> list[Path]:
    return sorted((base / "inbox").glob("*.md"), key=lambda p: (p.stat().st_mtime, p.name))


def expectations(base: Path) -> list[dict]:
    """Every expected report; an unreadable file counts as overdue, so it is never lost silently."""
    out = []
    for path in sorted((base / "expect").glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            out.append({"id": path.stem, "due": float(data["due"]), "note": str(data.get("note", ""))})
        except (OSError, ValueError, KeyError, TypeError) as err:
            out.append({"id": path.stem, "due": 0.0, "note": f"unreadable expectation file: {err}"})
    return out


def when(ts: float) -> str:
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M") if ts else "unknown"


def report(base: Path, tid: str, status: str, text: str) -> Path:
    stamp = time.time_ns()
    head = f"task: {tid}\nstatus: {status}\nat: {datetime.now().isoformat(timespec='seconds')}\n\n"
    path = base / "inbox" / f"{tid}-{stamp}.md"
    write_atomic(path, head + text.strip() + "\n")
    (base / "expect" / f"{tid}.json").unlink(missing_ok=True)
    return path


def summary(base: Path) -> tuple[list[str], list[str]]:
    """(lines that need the manager now, lines that only wait)."""
    act, idle = [], []
    for path in unread(base):
        head = path.read_text(encoding="utf-8", errors="replace").splitlines()
        status = next((ln[8:] for ln in head[:4] if ln.startswith("status: ")), "unknown")
        act.append(f"report: {path.stem.rsplit('-', 1)[0]} [{status}] {path}")
    now = time.time()
    for item in expectations(base):
        note = f" ({item['note']})" if item["note"] else ""
        line = f"{item['id']}, due {when(item['due'])}{note}"
        if item["due"] <= now:
            act.append(f"overdue: {line}: no report; look at the chat and resume it")
        else:
            idle.append(f"expected: {line}")
    return act, idle


def read(base: Path) -> int:
    files = unread(base)
    for path in files:
        print(f"===== {path.name}\n{path.read_text(encoding='utf-8', errors='replace')}")
        sys.stdout.flush()
        (base / "archive").mkdir(parents=True, exist_ok=True)
        os.replace(path, base / "archive" / path.name)
    print(f"{len(files)} report(s) read")
    return 0


def wait(base: Path, interval: float, timeout: float | None) -> int:
    end = time.time() + timeout * 3600 if timeout else None
    while True:
        act, _ = summary(base)
        if act:
            print("\n".join(act))
            return 0
        if end and time.time() >= end:
            print("nothing new")
            return 3
        time.sleep(min(interval, max(0.1, end - time.time())) if end else interval)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", help="data folder")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("report")
    p.add_argument("id", type=task_id)
    p.add_argument("--status", required=True, choices=STATUSES)
    body = p.add_mutually_exclusive_group(required=True)
    body.add_argument("--text")
    body.add_argument("--file")
    p = sub.add_parser("expect")
    p.add_argument("id", type=task_id)
    p.add_argument("--hours", required=True, type=hours)
    p.add_argument("--note", default="")
    sub.add_parser("clear").add_argument("id", type=task_id)
    sub.add_parser("list")
    sub.add_parser("read")
    p = sub.add_parser("wait")
    p.add_argument("--interval", type=seconds, default=60)
    p.add_argument("--timeout", type=hours, help="hours")
    args = ap.parse_args(argv)
    base = data_dir(args.dir)

    if args.cmd == "report":
        try:
            text = args.text if args.text is not None else Path(args.file).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as err:
            print(f"cannot read the report text: {err}", file=sys.stderr)
            return 2
        if not text.strip():
            print("empty report", file=sys.stderr)
            return 2
        print(report(base, args.id, args.status, text))
    elif args.cmd == "expect":
        due = time.time() + args.hours * 3600
        write_atomic(base / "expect" / f"{args.id}.json", json.dumps({"due": due, "note": args.note}))
        print(f"{args.id}: report due {when(due)}")
    elif args.cmd == "clear":
        (base / "expect" / f"{args.id}.json").unlink(missing_ok=True)
        print(f"{args.id}: no report expected")
    elif args.cmd == "list":
        act, idle = summary(base)
        print("\n".join(act + idle) or "nothing")
    elif args.cmd == "read":
        return read(base)
    else:
        return wait(base, args.interval, args.timeout)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())
