"""Validate, atomically persist and read back an already authorized local JSON record.

Scope containment and shape checks do not verify human authorization or behavior.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import tempfile
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("record_validator", Path(__file__).with_name("validate_change_record.py"))
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class PersistenceFailure(OSError):
    def __init__(self, message, written):
        super().__init__(message)
        self.written = written


def scoped(path, scope):
    root = Path(scope).resolve()
    candidate = Path(path)
    target = (candidate if candidate.is_absolute() else root / candidate).resolve()
    if not root.is_dir() or target == root or not target.is_relative_to(root):
        raise ValueError("Artifact destination must stay inside the existing authorized work scope")
    return target


def persist(record, target, scope):
    target = scoped(target, scope)
    errors = VALIDATOR.validate(record)
    if errors:
        raise ValueError("Incomplete record: " + "; ".join(errors))
    if target.suffix.lower() != ".json" or not target.parent.is_dir():
        raise ValueError("Target must be a JSON file in an existing authorized directory")
    if target.exists():
        previous = json.loads(target.read_text(encoding="utf-8-sig"))
        if not isinstance(previous, dict):
            raise ValueError("Existing record is not an object; preserve it for sourced repair")
        entries = previous.get("changes")
        if not isinstance(entries, list):
            raise ValueError("Existing record needs a sourced migration; do not guess or discard its identities")
        old_ids = {entry["id"] for entry in entries if isinstance(entry, dict) and isinstance(entry.get("id"), str)}
        if any(not isinstance(entry, dict) or not isinstance(entry.get("id"), str) or not entry["id"].strip() for entry in entries) or len(old_ids) != len(entries):
            raise ValueError("Existing identities are missing or duplicated; preserve the record for sourced repair")
        new_ids = {entry["id"] for entry in record["changes"]}
        if not old_ids.issubset(new_ids):
            raise ValueError("Update would discard an existing stable change ID")
        if previous == record:
            return receipt(target, False)
    content = (json.dumps(record, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    temporary = None
    written, failure, result = False, None, None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, prefix=".ceox-record-", suffix=".json", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        written = None  # A failed replacement attempt needs inspection before retry.
        os.replace(temporary, target)
        written = True
        if target.read_bytes() != content:
            raise OSError("Persisted record read-back differs from validated candidate; inspect before retry")
        result = receipt(target, True)
    except OSError as exc:
        failure = PersistenceFailure(str(exc), written)
    finally:
        try:
            if temporary is not None and temporary.exists():
                temporary.unlink()
        except OSError as exc:
            prior = f"{failure}; " if failure else ""
            failure = PersistenceFailure(f"{prior}Temporary cleanup failed for {temporary}: {exc}", written)
    if failure:
        raise failure
    return result


def receipt(target, written):
    return {"written": written, "target": str(target), "read_back_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
            "complete_shape": True, "authorization_or_behavior_verified": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", required=True)
    parser.add_argument("--draft", required=True, help="Absolute path or path relative to --scope")
    parser.add_argument("--target", required=True, help="Absolute path or path relative to --scope")
    args = parser.parse_args()
    try:
        draft = scoped(args.draft, args.scope)
        record = json.loads(draft.read_text(encoding="utf-8-sig"))
        result = persist(record, args.target, args.scope)
    except PersistenceFailure as exc:
        print(json.dumps({"written": exc.written, "errors": [str(exc)], "authorization_or_behavior_verified": False}))
        return 1
    except (OSError, ValueError) as exc:
        print(json.dumps({"written": False, "errors": [str(exc)], "authorization_or_behavior_verified": False}))
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
