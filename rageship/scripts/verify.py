"""Fingerprint the working files and run explicitly selected, trusted project checks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import signal
import subprocess
import sys

# Limited offline checks. Never include a matched line or subprocess output in a report.
PATTERNS = {
    "private key": re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----"),
    "provider token": re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|AKIA[A-Z0-9]{16}|sk_live_[\w]{16,})"),
    "literal credential": re.compile(
        rb"""(?i)\b(?:api[_-]?key|password|secret[_-]?key|access[_-]?token)\s*[:=]\s*['"][^\s'"]{12,}['"]"""),
}


def project_files(root):
    # Include tracked changes and new, non-ignored files. No Git index writes.
    if any((p / ".git").is_file() or (p / ".git/HEAD").is_file()
           for p in (root, *root.parents)):
        names = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "."],
            cwd=root, timeout=30, stderr=subprocess.DEVNULL)
        return sorted(set(os.fsdecode(n) for n in names.split(b"\0") if n))
    names = []
    for folder, dirs, files in os.walk(root, onerror=raise_error):
        for d in list(dirs):
            if d in {".git", "__pycache__", "node_modules", ".venv"}:
                dirs.remove(d)
            elif (Path(folder) / d).is_symlink():
                raise ValueError("use an isolated source tree without directory links")
        names.extend(str((Path(folder) / f).relative_to(root)) for f in files)
    return sorted(names)


def raise_error(error):
    raise error


def snapshot(root, scan=False):
    digest = hashlib.sha256()
    findings = []
    count = 0
    for name in project_files(root):
        path = root / name
        if path.is_symlink() or path.resolve() != path:
            raise ValueError("use a regular-file snapshot without symlinks")
        if not path.exists():  # Git still lists tracked deletions.
            continue
        if not path.is_file():
            raise ValueError("snapshot nested repositories separately")
        count += 1
        content = hashlib.sha256()
        if scan and (path.name == ".env" or path.name.startswith(".env.")) and path.suffix not in (
                ".example", ".sample", ".template"):
            findings.append({"file": name, "risk": "included environment file"})
        with path.open("rb") as stream:
            overlap = b""
            while block := stream.read(1024 * 1024):
                content.update(block)
                if scan:
                    chunk = overlap + block
                    for label, pattern in PATTERNS.items():
                        if pattern.search(chunk):
                            findings.append({"file": name, "risk": label})
                    overlap = chunk[-512:]
        digest.update(os.fsencode(name) + b"\0")
        digest.update(bytes([bool(path.stat().st_mode & 0o111)]))
        digest.update(content.digest())
    if not count:
        raise ValueError("no source files found")
    return "sha256:" + digest.hexdigest(), findings


def run(root, kind, name, args, timeout):
    row = {"kind": kind, "id": name, "status": "failed"}
    try:
        with subprocess.Popen(args, cwd=root, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL, start_new_session=os.name == "posix") as proc:
            try:
                code = proc.wait(timeout)
            except subprocess.TimeoutExpired:
                if os.name == "posix":
                    os.killpg(proc.pid, signal.SIGKILL)
                else:
                    proc.kill()
                return dict(row, reason="timeout")
        row["exit_code"] = code
        if code == 0:
            row["status"] = "passed"
    except OSError:
        return dict(row, reason="tool unavailable or could not start")
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--identify", action="store_true", help="Print source snapshot ID only")
    parser.add_argument("--secrets", action="store_true", help="Offline pattern scan of included files")
    parser.add_argument("--audit", choices=["npm", "python"], action="append", default=[])
    parser.add_argument("--allow-network", action="store_true", help="Permit audit submission of dependency metadata")
    parser.add_argument("--test", action="append", default=[], metavar="COMMAND")
    parser.add_argument("--journey", action="append", nargs=2, default=[], metavar=("ID", "COMMAND"))
    parser.add_argument("--timeout", type=int, default=120, help="Seconds per child command")
    options = parser.parse_args()
    root = options.project.resolve(strict=True)
    jobs = []
    if not root.is_dir() or options.timeout < 1:
        parser.error("supply a project directory and positive timeout")
    if options.audit and not options.allow_network:
        parser.error("audits send dependency metadata and require --allow-network")
    for ecosystem in options.audit:
        if ecosystem == "npm":
            if not (root / "package-lock.json").is_file():
                parser.error("npm audit needs package-lock.json")
            command = ["npm", "audit", "--ignore-scripts", "--package-lock-only", "--json"]
        else:
            if not (root / "requirements.txt").is_file():
                parser.error("python audit needs fully pinned requirements.txt")
            command = ["pip-audit", "--strict", "--no-deps", "--disable-pip", "-r", "requirements.txt"]
        jobs.append(("audit", ecosystem, command))
    for index, command in enumerate(options.test, 1):
        jobs.append(("test", str(index), shlex.split(command)))
    ids = set()
    for name, command in options.journey:
        if not name.strip() or name in ids:
            parser.error("each journey needs a unique ID")
        ids.add(name)
        jobs.append(("journey", name, shlex.split(command)))
    if any(not command for _, _, command in jobs):
        parser.error("empty command")
    if options.identify == bool(options.secrets or jobs):
        parser.error("choose --identify alone or at least one check")
    revision, findings = snapshot(root, options.secrets)
    if options.identify:
        print(revision)
        return 0
    checks = []
    if options.secrets:
        checks.append({"kind": "secrets", "id": "offline", "findings": findings,
                       "status": "failed" if findings else "passed"})
    for kind, name, args in jobs:
        checks.append(run(root, kind, name, args, options.timeout))
    unchanged = revision == snapshot(root)[0]
    print(json.dumps({"candidate_revision": revision, "snapshot_unchanged": unchanged,
                      "checks": checks, "authorized_to_publish": False}, indent=2))
    return 0 if unchanged and all(c["status"] == "passed" for c in checks) else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"Verification unavailable: {error}", file=sys.stderr)
        sys.exit(2)
