"""Check JSON change-record completeness. No approval, Jira or behavior verification."""
import json
import sys
from pathlib import Path


def present(value):
    if isinstance(value, str):
        return bool(value.strip())
    return value is not None and value != "" and value != [] and value != {}


def text_value(value):
    return isinstance(value, str) and present(value)


def content(value):
    """Narrative or named structured content; reject unlabelled scalars/blank values."""
    if isinstance(value, str):
        return text_value(value)
    if isinstance(value, list):
        return bool(value) and all(content(item) for item in value)
    if isinstance(value, dict):
        return bool(value) and all(text_value(key) and item is not None and (
            content(item) if isinstance(item, (str, dict, list)) else isinstance(item, (bool, int, float)))
            for key, item in value.items())
    return False


def affected_reference(value):
    if isinstance(value, dict):
        return all(text_value(value.get(k)) for k in ("owner", "ac_id", "revision"))
    if not text_value(value):
        return False
    if value.startswith("MISSING"):
        return True
    if "/" not in value or "@" not in value:
        return False
    owner, tail = value.split("/", 1)
    ac, revision = tail.rsplit("@", 1)
    return all(text_value(v) for v in (owner, ac, revision))


def first(entry, *keys):
    return next((entry[key] for key in keys if key in entry), None)


def validate(record):
    errors = []
    if not isinstance(record, dict):
        return ["Record must be an object"]
    if not isinstance(record.get("scope"), (str, dict)) or not present(record.get("scope")):
        errors.append("scope missing")
    if not isinstance(record.get("record_revision"), int) or isinstance(record.get("record_revision"), bool) or record["record_revision"] < 0:
        errors.append("record_revision must be a nonnegative integer")
    sources = record.get("requirement_sources")
    if not isinstance(sources, list) or not sources:
        errors.append("requirement_sources missing; use explicit MISSING source if unknown")
    elif any(not isinstance(s, dict) or not text_value(first(s, "issue", "id")) or not text_value(s.get("revision")) for s in sources):
        errors.append("requirement source identity/revision missing")
    entries = record.get("changes")
    if not isinstance(entries, list):
        return errors + ["changes must be a list"]
    ids = set()
    for position, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"entry {position}: must be an object")
            continue
        identity = entry.get("id")
        prefix = f"entry {position} ({identity})"
        if not text_value(identity) or identity != identity.strip() or identity in ids:
            errors.append(f"{prefix}: missing/duplicate stable ID")
        else:
            ids.add(identity)
        source = entry.get("source")
        if isinstance(source, dict):
            source = first(source, "exact_request_or_evidence", "text")
        for name, value in (
            ("exact source", source),
            ("before", first(entry, "before", "original_expectation")),
            ("after", first(entry, "after", "requested_expectation")),
            ("classification", entry.get("classification")),
            ("impact", entry.get("impact")),
        ):
            valid = text_value(value) if name in ("exact source", "classification") else content(value)
            if not valid:
                errors.append(f"{prefix}: {name} missing; state MISSING explicitly when unknown")
        affected = entry.get("affected")
        if not isinstance(affected, list) or not affected:
            errors.append(f"{prefix}: affected AC/revision missing")
        else:
            for ref in affected:
                if not affected_reference(ref):
                    errors.append(f"{prefix}: affected reference needs owner/AC/revision or explicit MISSING")
        decision = entry.get("decision")
        if not isinstance(decision, dict) or decision.get("state") not in ("pending", "approved", "rejected", "deferred", "superseded"):
            errors.append(f"{prefix}: decision state missing/invalid")
        elif decision["state"] != "pending":
            if not content(decision.get("provenance")):
                errors.append(f"{prefix}: decision provenance missing")
            if decision["state"] == "approved" and not content(first(decision, "approved_content", "approved_exact_content", "approved_acceptance", "exact_owner_decision")) and not content(entry.get("approved_acceptance")):
                errors.append(f"{prefix}: exact approved content missing")
        if not isinstance(entry.get("proposed_operations"), list):
            errors.append(f"{prefix}: proposed_operations must be a list")
        results = first(entry, "operation_results", "successful_operations")
        if not isinstance(results, list):
            errors.append(f"{prefix}: operation results must be separate from proposals")
        else:
            for result in results:
                if not isinstance(result, dict) or not text_value(first(result, "operation", "action")) or not content(first(result, "evidence", "read_back", "readback", "receipt", "reference")):
                    errors.append(f"{prefix}: operation result lacks observed receipt/read-back reference")
        implementation = first(entry, "implementation_evidence", "implementation", "implementation_status")
        if not isinstance(implementation, (str, dict, list)) or (not isinstance(implementation, list) and not present(implementation)):
            errors.append(f"{prefix}: implementation fact/status missing")
        verification = first(entry, "verification", "verification_status")
        if not isinstance(verification, (str, dict, list)) or (not isinstance(verification, list) and not present(verification)):
            errors.append(f"{prefix}: verification fact/status missing")
    return errors


def main():
    try:
        errors = validate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
    except (IndexError, OSError, ValueError) as exc:
        errors = [str(exc)]
    print(json.dumps({"complete_shape": not errors, "errors": errors,
                      "authorization_or_behavior_verified": False}, ensure_ascii=False))
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
