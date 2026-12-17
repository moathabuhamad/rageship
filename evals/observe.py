"""Copy a skill per trial and log Linux file-open events without logging contents."""
import ctypes
import os
from pathlib import Path
import select
import shutil
import struct
import sys
import time


def observe(root, skill):
    libc = ctypes.CDLL(None, use_errno=True)
    fd = libc.inotify_init()
    if fd < 0:
        raise OSError(ctypes.get_errno(), "inotify_init")
    copies = root / "skills"
    watches = {}
    for case in sorted((root / "with").iterdir()):
        copy = copies / case.name / "rageship"
        shutil.copytree(skill, copy, ignore=shutil.ignore_patterns("__pycache__"))
        for path in copy.rglob("*"):
            if path.is_file():
                wd = libc.inotify_add_watch(fd, os.fsencode(path), 0x20)
                if wd < 0:
                    raise OSError(ctypes.get_errno(), "inotify_add_watch")
                watches[wd] = (case.name, path.relative_to(copy).as_posix())
    deadline = time.monotonic() + 1800
    with (root / "opens.tsv").open("x", encoding="utf-8") as log:
        print("Ready", flush=True)
        while time.monotonic() < deadline and not (root / "STOP").exists():
            if select.select([fd], [], [], 1)[0]:
                data = os.read(fd, 65536)
                for wd, _, _, _ in struct.iter_unpack("iIII", data):
                    print(*watches[wd], sep="\t", file=log, flush=True)
    os.close(fd)


if __name__ == "__main__":
    observe(Path(sys.argv[1]), Path(sys.argv[2]))
