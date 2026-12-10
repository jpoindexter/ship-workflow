"""Local observations for choosing an engineering host. Run in the target Git checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import statistics
import subprocess
import sys
import time

KINDS = ("explore", "refactor", "ui", "fix", "build", "review")
DEPTHS = ("light", "standard", "deep")
OUTCOMES = ("verified", "failed", "blocked", "unavailable")
METRICS = ("rework", "seconds", "tokens", "usd")
COLUMNS = ("kind", "depth", "host", "model", "effort", "outcome", *METRICS)


def nonnegative(s):
    v = int(s)
    if v < 0:
        raise argparse.ArgumentTypeError("expected a nonnegative integer")
    return v


def database_path():
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], text=True, capture_output=True)
    if root.returncode:
        raise ValueError("No project Git directory. Continue the task without saving observations.")
    folder = Path(root.stdout.strip()) / ".ship-workflow-local"
    if folder.is_symlink():
        raise ValueError("Local history directory is a link. Leave it unchanged.")
    if folder.exists() and (not folder.is_dir() or any(
            f.is_symlink() or f.name not in {".gitignore", "observations.sqlite3", "observations.sqlite3-journal",
                                             "observations.sqlite3-wal", "observations.sqlite3-shm"}
            for f in folder.iterdir())):
        raise ValueError("Local history directory contains other files. Leave it unchanged.")
    return folder / "observations.sqlite3"


def record(db, args):
    folder = db.parent
    tracked = subprocess.run(["git", "-C", str(folder.parent), "ls-files", "--", folder.name],
                             capture_output=True, check=True)
    if tracked.stdout:
        raise ValueError("Local history directory has tracked files. Leave it unchanged.")
    folder.mkdir(exist_ok=True, mode=0o700)
    ignore = folder / ".gitignore"
    try:
        with ignore.open("x") as f:
            f.write("*\n")
    except FileExistsError:
        pass
    if ignore.read_bytes() != b"*\n" or subprocess.run(
            ["git", "-C", str(folder.parent), "check-ignore", "-q", "--", str(db)]).returncode:
        raise ValueError("Local history is not fully ignored. No observation saved.")
    key = hashlib.sha256(args.item.encode()).hexdigest()
    values = tuple(getattr(args, c) for c in COLUMNS)
    with sqlite3.connect(db) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS observations
          (item TEXT PRIMARY KEY, at INTEGER, kind TEXT, depth TEXT, host TEXT, model TEXT,
           effort TEXT, outcome TEXT, rework INTEGER, seconds INTEGER, tokens INTEGER, usd REAL)""")
        cur = con.execute("INSERT OR IGNORE INTO observations VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                          (key, int(time.time()), *values))
        if not cur.rowcount:
            previous = tuple(con.execute("SELECT " + ",".join(COLUMNS) +
                                         " FROM observations WHERE item=?", (key,)).fetchone())
            if previous != values:
                raise ValueError("This run/item already has a different observation. No change made.")
        return {"recorded": bool(cur.rowcount)}


def history(db, args):
    groups = {}
    if db.exists():
        with sqlite3.connect(db.as_uri() + "?mode=ro", uri=True) as con:
            con.row_factory = sqlite3.Row
            for row in con.execute("SELECT * FROM observations WHERE kind=? AND depth=? AND at>=? ORDER BY at",
                                   (args.kind, args.depth, int(time.time()) - 90 * 86400)):
                key = (row["host"], row["model"], row["effort"])
                groups.setdefault(key, []).append(row)
    result = []
    for (host, model, effort), rows in sorted(groups.items()):
        ok = [r for r in rows if r["outcome"] == "verified"]
        metrics = {}
        for m in METRICS:
            vs = [r[m] for r in ok if r[m] is not None]
            metrics[m] = {"n": len(vs), "median": statistics.median(vs) if vs else None}
        result.append(dict(host=host, model=model, effort=effort,
                           outcomes={o: sum(r["outcome"] == o for r in rows) for o in OUTCOMES},
                           verified_metrics=metrics))
    return {"days": 90, "kind": args.kind, "depth": args.depth, "groups": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    for action in ("history", "record"):
        sub = subs.add_parser(action)
        sub.add_argument("kind", choices=KINDS)
        sub.add_argument("depth", choices=DEPTHS)
        if action == "record":
            sub.add_argument("--item", required=True, help="stable unique opaque run/item/host ID")
            sub.add_argument("--host", required=True, choices=("codex", "claude"))
            sub.add_argument("--outcome", choices=OUTCOMES, required=True)
            sub.add_argument("--model", default="unknown")
            sub.add_argument("--effort", default="unknown")
            for m in METRICS[:-1]:
                sub.add_argument("--" + m, type=nonnegative)
            sub.add_argument("--usd", type=float)
    a = parser.parse_args()
    if hasattr(a, "usd") and a.usd is not None and not 0 <= a.usd < float("inf"):
        parser.error("expected a finite nonnegative USD amount")
    try:
        db = database_path()
        print(json.dumps(record(db, a) if a.action == "record" else history(db, a), indent=2))
    except (OSError, sqlite3.Error, ValueError) as e:
        sys.exit(str(e))


if __name__ == "__main__":
    main()
