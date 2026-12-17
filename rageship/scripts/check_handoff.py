"""Check declared handoff evidence locally; does not execute or authorize anything."""
import argparse
import json
from pathlib import Path
import sys

from evidence_io import check_artifacts, is_text, read_record

REQUIRED = (
    "clean_build", "acceptance_and_ci", "explain_adr", "independent_change",
    "staging_deploy", "rollback", "security_review", "export_review",
    "performance_review",
)
STATUSES = ("verified", "failed", "blocked", "mocked", "not_run")


def validate(record, revision):
    if not isinstance(record, dict):
        return ["manifest must be an object"], []
    errors, blockers = [], []
    if not is_text(revision) or record.get("candidate_revision") != revision:
        errors.append("candidate revision does not match the supplied revision")
    rows = record.get("checks")
    if not isinstance(rows, list):
        return errors + ["checks must be a list"], blockers
    seen = set()
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            errors.append(f"row {i}: expected an object")
            continue
        name = row.get("id")
        if name not in REQUIRED or name in seen:
            errors.append(f"row {i}: unknown or duplicate check ID")
            continue
        seen.add(name)
        state = row.get("status")
        if state not in STATUSES:
            errors.append(f"{name}: unknown status")
        elif state != "verified":
            blockers.append(f"{name}: {state}")
        else:
            if row.get("revision") != revision:
                errors.append(f"{name}: stale or missing revision")
            if not all(is_text(row.get(key)) for key in ("evidence", "reviewer", "environment")):
                errors.append(f"{name}: evidence, reviewer and environment are required")
    blockers.extend(f"{name}: missing" for name in REQUIRED if name not in seen)
    return errors, blockers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--revision", required=True, help="Independently observed candidate revision")
    parser.add_argument("--artifacts", type=Path, help="Local handoff packet with hashed evidence")
    args = parser.parse_args()
    try:
        record = read_record(args.manifest)
        errors, blockers = validate(record, args.revision)
        if args.artifacts and not errors:
            errors.extend(check_artifacts(args.artifacts, record["checks"], args.revision))
    except (OSError, ValueError, RecursionError, RuntimeError) as error:
        print(f"Invalid manifest: {error}", file=sys.stderr)
        return 2
    print(json.dumps({
        "record_valid": not errors,
        "declared_checks_complete": not errors and not blockers,
        "artifact_digests_matched": bool(args.artifacts and not errors and not blockers),
        "artifact_contents_verified": False,
        "authorized_to_share_or_deploy": False,
        "errors": errors,
        "blockers": blockers,
    }, indent=2))
    return 2 if errors else 1 if blockers else 0


if __name__ == "__main__":
    sys.exit(main())
