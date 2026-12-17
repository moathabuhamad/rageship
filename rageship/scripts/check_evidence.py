"""Check preview declarations, optionally against independent inputs and local runs."""
import argparse
import json
from pathlib import Path
import sys

from evidence_io import check_artifacts, is_text, read_record


def required_ids(record):
    ids = record.get("required_journeys") if isinstance(record, dict) else None
    if (not isinstance(ids, list) or not ids or not all(is_text(item) for item in ids)
            or len(set(ids)) != len(ids)):
        raise ValueError("required_journeys must contain unique, nonempty IDs")
    return set(ids)


def validate(record, revision=None, required=None):
    if not isinstance(record, dict):
        return ["record must be an object"], []
    errors, blockers = [], []
    source = record.get("source_preview")
    if "source_preview" not in record or (source is not None and (
            not isinstance(source, dict) or not all(is_text(source.get(k)) for k in ("id", "revision")))):
        errors.append("source_preview must name its id and revision, or be null for a first build")
    latest = record.get("candidate_revision")
    if not is_text(latest) or not is_text(record.get("feedback")):
        errors.append("candidate_revision and the feedback summary are required")
    if revision is not None and latest != revision:
        errors.append("candidate revision does not match the observed revision")
    journeys = record.get("journeys")
    if not isinstance(journeys, list) or not journeys:
        return errors + ["at least one journey is required"], blockers
    ids, declared = set(), set()
    for index, row in enumerate(journeys, 1):
        if not isinstance(row, dict):
            errors.append(f"journey {index} must be an object")
            continue
        name = row.get("id")
        if not is_text(name) or name in ids:
            errors.append(f"journey {index} needs a unique id")
            continue
        ids.add(name)
        status = row.get("status")
        if (not is_text(row.get("scenario")) or not isinstance(row.get("required"), bool)
                or status not in ("verified", "mocked", "not_run", "failed")):
            errors.append(f"{name}: scenario, required boolean and status are required")
            continue
        if status == "verified":
            if row.get("revision") != latest:
                errors.append(f"{name}: verified evidence is not for the candidate revision")
            if not is_text(row.get("evidence")):
                errors.append(f"{name}: verified claim has no evidence reference")
        if row["required"]:
            declared.add(name)
            if status != "verified":
                blockers.append(f"{name}: required journey is {status}")
    if not declared:
        blockers.append("no required journey is defined")
    if required:
        blockers.extend(f"{name}: missing or downgraded" for name in sorted(required - declared))
    return errors, blockers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--revision", help="Independently observed candidate")
    parser.add_argument("--requirements", type=Path, help="Agreed required journey IDs")
    parser.add_argument("--artifacts", type=Path, help="Directory of verify.py JSON reports")
    args = parser.parse_args()
    if args.artifacts and (not args.requirements or not is_text(args.revision)):
        parser.error("--artifacts requires --revision and --requirements")
    try:
        record = read_record(args.record)
        required = required_ids(read_record(args.requirements)) if args.requirements else None
        errors, blockers = validate(record, args.revision, required)
        if args.artifacts and not errors:
            errors.extend(check_artifacts(args.artifacts, record["journeys"], args.revision, journeys=True))
    except (OSError, ValueError, RecursionError, RuntimeError) as error:
        print(f"Invalid record: {error}", file=sys.stderr)
        return 2
    complete = not errors and not blockers
    print(json.dumps({
        "record_valid": not errors,
        "declared_checks_complete": complete,
        "revision_compared": args.revision is not None,
        "requirements_compared": required is not None,
        "required_evidence_complete": complete and args.artifacts is not None,
        "errors": errors,
        "blockers": blockers,
        "authorized_to_publish": False,
    }, indent=2))
    return 2 if errors else 1 if blockers else 0


if __name__ == "__main__":
    sys.exit(main())
