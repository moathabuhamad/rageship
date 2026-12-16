"""Validate a local preview evidence record. Never deploys or grants approval."""
import json
import sys


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def validate(record):
    if not isinstance(record, dict):
        return ["record must be an object"], []
    errors, blockers = [], []
    source = record.get("source_preview")
    if not isinstance(source, dict) or not all(nonempty(source.get(k)) for k in ("id", "revision")):
        errors.append("source_preview must name its id and revision")
    latest = record.get("candidate_revision")
    if not nonempty(latest) or not nonempty(record.get("feedback")):
        errors.append("candidate_revision and the feedback summary are required")
    journeys = record.get("journeys")
    if not isinstance(journeys, list) or not journeys:
        return errors + ["at least one journey is required"], blockers
    ids = set()
    for index, row in enumerate(journeys):
        if not isinstance(row, dict):
            errors.append(f"journey {index + 1} must be an object")
            continue
        name = row.get("id")
        if not nonempty(name) or name in ids:
            errors.append(f"journey {index + 1} needs a unique id")
            continue
        ids.add(name)
        status = row.get("status")
        if (not nonempty(row.get("scenario")) or not isinstance(row.get("required"), bool)
                or status not in ("verified", "mocked", "not_run", "failed")):
            errors.append(f"{name}: scenario, required boolean and status are required")
            continue
        if status == "verified":
            if row.get("revision") != latest:
                errors.append(f"{name}: verified evidence is not for the candidate revision")
            if not nonempty(row.get("evidence")):
                errors.append(f"{name}: verified claim has no evidence reference")
        if row["required"] and status != "verified":
            blockers.append(f"{name}: required journey is {status}")
    if not any(isinstance(row, dict) and row.get("required") is True for row in journeys):
        blockers.append("no required journey is defined")
    return errors, blockers


def main():
    if len(sys.argv) != 2:
        print("Usage: check_evidence.py evidence.json", file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as file:
            errors, blockers = validate(json.load(file))
    except (OSError, ValueError) as error:
        print(f"Invalid record: {error}", file=sys.stderr)
        return 2
    print(json.dumps({
        "record_valid": not errors,
        "required_evidence_complete": not errors and not blockers,
        "errors": errors,
        "blockers": blockers,
        "authorized_to_publish": False,
    }, indent=2))
    return 2 if errors else 1 if blockers else 0


if __name__ == "__main__":
    sys.exit(main())
