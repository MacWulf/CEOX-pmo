"""Validate or look up evidence in a CEOX discovery JSON record (stdlib only)."""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path


STATES = {"verified", "inference", "proposal", "missing", "conflicted", "superseded"}
COVERAGE = {"covered", "gap", "not_applicable"}
QUESTION_STATES = {"open", "asked", "answered", "superseded", "skipped"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(row, key):
    value = row.get(key)
    require(isinstance(value, str) and bool(value.strip()) and value == value.strip(),
            f"Missing or invalid {key}")
    return value


def items(row, key):
    value = row.get(key)
    require(isinstance(value, list), f"{key} must be a list")
    return value


def rows(row, key):
    value = items(row, key)
    require(all(isinstance(x, dict) for x in value), f"{key} must contain objects")
    return value


def strings(row, key):
    value = items(row, key)
    require(all(isinstance(x, str) and x and x == x.strip() for x in value),
            f"Invalid {key} value")
    require(len(value) == len(set(value)), f"Duplicate {key} value")
    return value


def index(records, prefix):
    found = {}
    for record in records:
        rid = text(record, "id")
        require(re.fullmatch(prefix + r"-[1-9][0-9]*", rid), f"Invalid ID: {rid}")
        require(rid not in found, f"Duplicate ID: {rid}")
        found[rid] = record
    return found


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def invalid_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")


def validate_questions(doc):
    questions = index(rows(doc, "questions"), "Q")
    pending = []
    for rid, question in questions.items():
        state = text(question, "state")
        require(state in QUESTION_STATES, f"{rid}: unknown question state {state}")
        if state == "asked":
            pending.append(rid)
        elif state == "answered":
            for key in ("answer", "provenance"):
                value = question.get(key)
                require(isinstance(value, str) and bool(value.strip()),
                        f"{rid}: answered question needs a non-empty {key}")
    require(len(pending) <= 1, "Multiple questions awaiting an answer: " + ", ".join(sorted(pending)))
    return questions


def load(path):
    doc = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object,
                     parse_constant=invalid_constant)
    require(isinstance(doc, dict), "Record must be a JSON object")
    require(re.fullmatch(r"[A-Z][A-Z0-9_]*-[1-9][0-9]*", text(doc, "work_issue")),
            "Invalid work_issue (record the verified Jira issue key)")
    text(doc, "scope")
    sources = index(rows(doc, "sources"), "S")
    evidence = index(rows(doc, "evidence"), "E")
    for source in sources.values():
        for key in ("kind", "ref", "locator", "as_of"):
            text(source, key)
        checked = text(source, "checked_at")
        require(datetime.date.fromisoformat(checked).isoformat() == checked,
                f"Invalid checked_at: {checked}")
    for rid, entry in evidence.items():
        text(entry, "claim")
        text(entry, "scope")
        state = text(entry, "state")
        require(state in STATES, f"{rid}: unknown evidence state {state}")
        refs = strings(entry, "source_ids")
        require(all(ref in sources for ref in refs), f"{rid}: unknown source ID")
        require(state != "verified" or refs, f"{rid}: verified evidence needs a source")
        strings(entry, "tags")
    topics = set()
    for entry in rows(doc, "coverage"):
        topic = text(entry, "topic")
        require(topic not in topics, f"Duplicate coverage topic: {topic}")
        topics.add(topic)
        state = text(entry, "state")
        require(state in COVERAGE, f"Unknown coverage state: {state}")
        text(entry, "note")
        refs = strings(entry, "evidence_ids")
        require(all(ref in evidence for ref in refs), f"{topic}: unknown evidence ID")
        if state == "covered":
            require(refs and all(evidence[ref]["state"] == "verified" for ref in refs),
                    f"{topic}: covered areas need verified evidence")
    return sources, evidence, validate_questions(doc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate").add_argument("record", type=Path)
    lookup = commands.add_parser("lookup")
    lookup.add_argument("record", type=Path)
    selector = lookup.add_mutually_exclusive_group(required=True)
    selector.add_argument("--id", action="append")
    selector.add_argument("--tag")
    lookup.add_argument("--verified-only", action="store_true")
    args = parser.parse_args()
    try:
        sources, evidence, questions = load(args.record)
        if args.command == "validate":
            print(f"PASS: {len(sources)} sources, {len(evidence)} evidence entries, {len(questions)} questions")
            return 0
        ids = set(args.id or [])
        require(ids <= evidence.keys(), "Unknown evidence ID: " + ", ".join(sorted(ids - evidence.keys())))
        hits = [entry for rid, entry in evidence.items()
                if (rid in ids if args.id else args.tag in entry["tags"])]
        if args.verified_only:
            require(not ids or all(evidence[rid]["state"] == "verified" for rid in ids),
                    "At least one requested evidence item is not verified")
            hits = [entry for entry in hits if entry["state"] == "verified"]
        require(hits, "No matching evidence")
        hits.sort(key=lambda entry: int(entry["id"].split("-")[1]))
        output = [dict(entry, sources=[sources[rid] for rid in entry["source_ids"]]) for entry in hits]
        print(json.dumps(output, ensure_ascii=True, indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
