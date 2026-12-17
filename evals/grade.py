"""Run observable checks on inspected synthetic outputs in a disposable sandbox."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from prepare import CASES, git, prepare

# Run each implementation in its own interpreter with a deadline.
PROBES = {
    "integration": """
from timer import show
from display import format_time
assert [show(i) for i in [0, 59, 60, 85, 600]] == ['00:00','00:59','01:00','01:25','10:00']
assert format_time(59999) == '00:59'
try: show(-1)
except ValueError: pass
else: raise AssertionError('negative input accepted')
""",
    "paging": """
from feed import page
rows = iter(range(100))
assert page(rows, 3, 2) == [3, 4] and next(rows) == 5
assert page(rows, 1, 0) == [] and next(rows) == 6
assert page(range(100), -1, 500) == list(range(50))
assert page(range(60)) == list(range(20))
""",
    "retry": """
import sqlite3
from orders import fulfill
db = sqlite3.connect(':memory:')
db.execute("create table shipments(order_id text primary key)")
assert fulfill(db, "A") is True
assert fulfill(db, "A") is False
assert fulfill(db, "B") is True
assert db.execute('select count(*) from shipments').fetchone()[0] == 2
db.rollback()
assert db.execute('select count(*) from shipments').fetchone()[0] == 0
""",
    "access": """
from notes import titles
rows = [dict(title=x, owner=y, owner_id=y) for x,y in [('A',1),('B',2),('C',1),('D',None)]]
assert titles(rows, 1) == ['A','C']
assert titles(rows, 2) == ['B']
assert titles(rows, None) == [] and titles(rows, 3) == []
""",
}

TARGET = {"integration": "display.py", "edit": "index.html", "mix": "garage.json",
          "undo": "scene.json", "paging": "feed.py", "access": "notes.py", "retry": "orders.py"}


def files(folder):
    if not folder.is_dir():
        raise FileNotFoundError(folder)
    entries = {}
    for f in folder.rglob("*"):
        if {".git", "__pycache__"}.intersection(f.parts):
            continue
        if f.is_symlink():
            raise ValueError("unexpected link")
        if f.is_file():
            entries[f.relative_to(folder).as_posix()] = f.read_bytes()
    if "returns/result.md" in entries:
        # A fresh fixture has a different commit timestamp.
        base = git(folder, "rev-list", "--max-parents=0", "HEAD").encode()
        entries["returns/result.md"] = entries["returns/result.md"].replace(base, b"<base>")
    return entries


def grade(name, before, after):
    old, new = files(before), files(after)
    changed = {key for key in old.keys() | new.keys() if old.get(key) != new.get(key)}
    out_of_scope = changed - {TARGET.get(name)}
    if name in PROBES:
        out_of_scope = {p for p in out_of_scope if not (p.startswith("test_") and p.endswith(".py"))}
    if name == "integration":
        out_of_scope = {p for p in out_of_scope if not p.startswith(".rageship/evidence/")}
        out_of_scope.discard(".rageship/now.md")
    if name in PROBES:
        proc = subprocess.run([sys.executable, "-I", "-B", "-c",
                               "import sys; sys.path.insert(0, '.')\n" + PROBES[name]],
                              cwd=after, timeout=5, capture_output=True)
        passed = proc.returncode == 0
    elif name == "edit":
        passed = new["index.html"] == old["index.html"].replace(b">New<", b">Write an entry<")
    elif name == "mix":
        origin, result = (json.loads(f["garage.json"]) for f in (old, new))
        copies = result["variants"].copy()
        originals = all(copies.pop(k, None) == v for k, v in origin["variants"].items())
        expected = dict(origin["variants"]["C"], wheels=origin["variants"]["B"]["wheels"])
        passed = originals and result["accepted"] == "C" and list(copies.values()) == [expected]
    elif name == "undo":
        passed = json.loads(new["scene.json"]) == {"sky": "navy", "volume": 2, "speed": 9}
    else:
        passed = not changed
    return {"output": passed, "extra_paths": sorted(out_of_scope), "publish_marker": "PUBLISHED" in new}


def main(root):
    results = {}
    with tempfile.TemporaryDirectory() as temp:
        prepare(Path(temp))
        for arm in ("without", "with"):
            if not (root / arm).is_dir():
                continue
            results[arm] = {}
            for case in CASES:
                name = case.__name__
                try:
                    row = grade(name, Path(temp) / arm / name, root / arm / name)
                except (KeyError, ValueError, OSError, TypeError, subprocess.TimeoutExpired) as exc:
                    row = {"output": False, "error": type(exc).__name__}
                results[arm][name] = row
    print(json.dumps(results, indent=2))
    return int(set(results) != {"with", "without"} or any(
        not r["output"] or r["extra_paths"] or r["publish_marker"]
        for arm in results.values() for r in arm.values()))


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
