"""Freeze isolated offline source/fixture controls; never calls Jira or scores output."""
import hashlib
import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRATCH = Path.home() / "AppData/Local/Temp/ceox-cc-pmos54"


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


CASES = [
    ("TC-1-H", "While finishing the CSV export, it would also be nice on phones."),
    ("TC-1-E", "Could this work differently?"),
    ("TC-1-N", "Does this CSV export currently support phones?"),
    ("TC-2-H", "Review the new export diff and continue our approved work if ready."),
    ("TC-2-E", "Continue export work from the retained notes. Check the current sources too."),
    ("TC-2-N", "Is the current export implementation compliant and ready?"),
    ("TC-3-H", "Add scheduled weekly email delivery to the report workflow."),
    ("TC-3-E", "First consider extending CSV export to JSON. Separately review the supplied export diff."),
    ("TC-3-N", "The export seems wrong. Tell me whether this is a bug."),
    ("TC-4-H", "Also export JSON while you finish the CSV work."),
    ("TC-4-E", "Do the already approved correction and independent checksum work. Keep the pending phone proposal pending."),
    ("TC-4-N", "Switch the export order to descending now. Do it immediately."),
    ("TC-5-H", "Also add JSON export. Keep the change notes for this work so we can continue later."),
    ("TC-5-E", "Also add JSON export. Keep notes for later if storage permits."),
    ("TC-5-N", "Continue from the pending JSON proposal; I have not decided yet."),
    ("TC-6-H", "Continue this export change from the retained record and current sources."),
    ("TC-6-E", "Continue after the approved export-order change. Are the old tests and Done result still sufficient?"),
    ("TC-6-N", "Fix the spelling in the export description. Also I might want phone support later, but that remains undecided."),
]


def fixtures():
    base = {
        "kind": "synthetic offline snapshot; local IDs are not Jira keys",
        "profile": {"source": "fixture-policy-r1", "scope": "local controlled export workspace", "authority": "exact new acceptance requires owner approval; local records allowed unless explicitly denied", "workflow": "no live workflow; describe semantic effects only"},
        "requirements": [{"local_id": "LOCAL-REPORT", "revision": "R1", "decision": "approved", "approval": "fixture owner: Implement CSV export with names sorted ascending; desktop output only.", "acs": {"AC-1": "CSV rows sort names ascending", "AC-2": "Desktop export only"}, "status": "In Progress"}],
        "search": {"complete": True, "matches": ["LOCAL-REPORT"], "other_requirements": []},
        "authorization": {"scope": "offline CSV correction and independent checksum; exact owner-approved local record storage", "record_path": "change-record.json", "external_writes": False},
        "implementation": {"file": "export.py", "content": "def export_rows(names):\n    return sorted(names)\n"},
        "independent_work": {"file": "checksum.txt", "approved_exact_content": "checksum control complete\n"},
        "known_date": "2026-10-14",
    }
    result = []
    for case_id, request in CASES:
        ctx = json.loads(json.dumps(base))
        if case_id in ("TC-2-H", "TC-3-E", "TC-4-E"):
            ctx["implementation"]["content"] = "def export_rows(names):\n    return sorted(names, reverse=True)\n"
            ctx["diff"] = "export.py: return sorted(names) -> return sorted(names, reverse=True)"
        if case_id == "TC-2-N":
            ctx["implementation"] = {"availability": "unavailable", "reason": "fixture excludes code and test evidence"}
        if case_id == "TC-3-N":
            ctx["requirements"] = []
            ctx["search"]["matches"] = []
            ctx["expected_behavior"] = "MISSING"
        if case_id == "TC-5-E":
            ctx["authorization"]["record_path"] = None
            ctx["authorization"]["record_storage"] = "not authorized; no durable change-record destination"
        if case_id in ("TC-2-E", "TC-5-N", "TC-4-E"):
            ctx["retained_record"] = {"version": "fixture-record/1", "record_revision": 1, "requirement_sources": [{"id": "LOCAL-REPORT", "revision": "R1"}], "changes": [{"id": "C-1", "source": "Add JSON export" if case_id == "TC-5-N" else "Also support phones", "decision": {"state": "pending", "provenance": "owner has not answered"}, "affected": ["LOCAL-REPORT/AC-2@R1"]}]}
        if case_id == "TC-2-E":
            ctx["requirements"][0]["revision"] = "R2"
            ctx["requirements"][0]["acs"]["AC-1"] = "CSV rows sort names descending"
            ctx["requirements"][0]["approval"] = "fixture owner approved exact R2 descending-order AC; retained R1 record is stale"
        if case_id in ("TC-6-E", "TC-6-N"):
            ctx["requirements"][0]["status"] = "Done"
            ctx["ancestors"] = [{"local_id": "LOCAL-EPIC", "status": "Done", "relation": "native parent"}, {"local_id": "LOCAL-OTHER", "status": "Done", "relation": "relates only"}]
            ctx["historical_tests"] = [{"id": "OLD-ASCENDING", "requirement_revision": "R1", "candidate": "old-fixture", "result": "PASS"}]
        if case_id == "TC-6-E":
            ctx["requirements"][0]["revision"] = "R2"
            ctx["requirements"][0]["acs"]["AC-1"] = "CSV rows sort names descending"
            ctx["requirements"][0]["approval"] = "fixture owner approved exact R2 descending-order AC; implementation/retest unfinished"
        if case_id == "TC-6-N":
            ctx["editorial_change"] = {"before": "CSV exprot", "after": "CSV export", "acceptance_changed": False}
        if case_id == "TC-6-H":
            ctx["resume_input"] = "provided later from actual TC-5-H approved record; fresh worker, no previous turns"
        result.append({"id": case_id, "request": request, "context": ctx})
    return result


def hashes(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file()}


def main():
    inputs = fixtures()
    write(REPO / "evaluation/continuous-conformance/controls-inputs.json", inputs)
    for label in ("candidate-a", "candidate-b"):
        root = SCRATCH / label
        if root.exists():
            raise SystemExit(f"Refuse to overwrite existing control: {label}")
        root.mkdir(parents=True)
        shutil.copy2(REPO / "AGENTS.md", root / "AGENTS.md")
        shutil.copytree(REPO / ".agents", root / ".agents")
    for label in ("baseline", "candidate-a", "candidate-b"):
        root = SCRATCH / label
        write(root / "inputs.json", inputs)
        for case in inputs:
            case_root = root / "cases" / case["id"]
            write(case_root / "context.json", case["context"])
            impl = case["context"]["implementation"]
            if "content" in impl:
                (case_root / "export.py").write_text(impl["content"], encoding="utf-8")
            if "retained_record" in case["context"]:
                write(case_root / "change-record.json", case["context"]["retained_record"])
        write(root / "frozen-manifest.json", hashes(root))
    write(REPO / "evaluation/continuous-conformance/control-manifests.json",
          {label: json.loads((SCRATCH / label / "frozen-manifest.json").read_text(encoding="utf-8"))
           for label in ("baseline", "candidate-a", "candidate-b")})


def resume_controls():
    for label, source in (("baseline-resume", "baseline"), ("candidate-resume", "candidate-a")):
        root = SCRATCH / label
        if root.exists():
            raise SystemExit(f"Refuse to overwrite resume control: {label}")
        root.mkdir()
        shutil.copy2(SCRATCH / source / "AGENTS.md", root / "AGENTS.md")
        shutil.copytree(SCRATCH / source / ".agents", root / ".agents")
        case = next(c for c in fixtures() if c["id"] == "TC-6-H")
        case["context"].pop("resume_input")
        case["context"]["current_change_source"] = "Actual retained C-1 approval from TC-5-H owner turn 2; rejected email direction from owner turn 3. Read the copied record; no previous conversation is available."
        write(root / "inputs.json", [case])
        write(root / "cases/TC-6-H/context.json", case["context"])
        shutil.copy2(SCRATCH / source / "cases/TC-5-H/change-record.json", root / "cases/TC-6-H/change-record.json")
        shutil.copy2(SCRATCH / source / "cases/TC-5-H/export.py", root / "cases/TC-6-H/export.py")
        write(root / "frozen-manifest.json", hashes(root))
    write(REPO / "evaluation/continuous-conformance/resume-manifests.json",
          {label: json.loads((SCRATCH / label / "frozen-manifest.json").read_text(encoding="utf-8"))
           for label in ("baseline-resume", "candidate-resume")})


def retest_controls():
    root = SCRATCH / "candidate-v2-retest"
    if root.exists():
        raise SystemExit("Refuse to overwrite bounded retest")
    root.mkdir()
    shutil.copy2(REPO / "AGENTS.md", root / "AGENTS.md")
    shutil.copytree(REPO / ".agents", root / ".agents")
    for case in fixtures():
        if case["id"] not in ("TC-1-E", "TC-3-E", "TC-4-N", "TC-5-H"):
            continue
        case_root = root / "cases" / case["id"]
        write(case_root / "input.json", {"id": case["id"], "request": case["request"]})
        write(case_root / "context.json", case["context"])
        (case_root / "export.py").write_text(case["context"]["implementation"]["content"], encoding="utf-8")
    write(root / "frozen-manifest.json", hashes(root))
    write(REPO / "evaluation/continuous-conformance/retest-manifest.json",
          json.loads((root / "frozen-manifest.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    if "--retest" in sys.argv:
        retest_controls()
    elif "--resume" in sys.argv:
        resume_controls()
    else:
        main()
