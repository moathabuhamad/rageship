"""Shared bounded inputs for local evidence reports."""
import hashlib
import json
from pathlib import Path


def unique_object(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def read_record(path):
    with Path(path).open("rb") as source:
        payload = source.read(262145)
    if len(payload) > 262144:
        raise ValueError("record exceeds 256 KiB")
    return json.loads(payload, object_pairs_hook=unique_object)


def is_text(value):
    return isinstance(value, str) and bool(value.strip())


def check_artifacts(root, rows, revision, *, journeys=False):
    """Match small local artifacts. Digests do not establish authorship."""
    errors = []
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("artifact root must be a directory")
    for row in rows:
        if row.get("status") != "verified":
            continue
        name = row["id"]
        ref = Path(row["evidence"])
        path = (root / ref).resolve()
        if ref.is_absolute() or not path.is_relative_to(root) or not path.is_file():
            errors.append(f"{name}: expected an artifact inside the artifact directory")
            continue
        with path.open("rb") as stream:
            data = stream.read(8 * 1024 * 1024 + 1)
        if not data or len(data) > 8 * 1024 * 1024 or hashlib.sha256(data).hexdigest() != row.get("sha256"):
            errors.append(f"{name}: empty, oversized or mismatched artifact")
            continue
        if journeys:
            run = json.loads(data, object_pairs_hook=unique_object)
            checks = run.get("checks") if isinstance(run, dict) else None
            if (not isinstance(checks, list) or run.get("candidate_revision") != revision
                    or run.get("snapshot_unchanged") is not True
                    or not all(isinstance(c, dict) and c.get("status") == "passed" for c in checks)
                    or not any(c.get("kind") == "journey" and c.get("id") == name
                               and c.get("exit_code") == 0 for c in checks)):
                errors.append(f"{name}: expected a passing journey run on this candidate")
    return errors
