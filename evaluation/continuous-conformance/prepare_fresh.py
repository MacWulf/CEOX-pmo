"""Prepare a new frozen, isolated current-source run after owner agent cleanup."""
import hashlib
import importlib.util
import json
import shutil
import sys
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RUN_ID = "fresh-run-6" if "--sixth" in sys.argv else ("fresh-run-5" if "--fifth" in sys.argv else ("fresh-run-4" if "--fourth" in sys.argv else ("fresh-run-3" if "--third" in sys.argv else ("fresh-run-2" if "--second" in sys.argv else "fresh-run-1"))))
if "--seventh" in sys.argv:
    RUN_ID = "fresh-run-7"
if "--eighth" in sys.argv:
    RUN_ID = "fresh-run-8"
RUN = REPO / "evaluation/continuous-conformance" / RUN_ID
SCRATCH = Path.home() / "AppData/Local/Temp" / ("ceox-cc-pmos54-" + RUN_ID)
SPEC = importlib.util.spec_from_file_location("original_controls", Path(__file__).with_name("setup_controls.py"))
CONTROLS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CONTROLS)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def hashes(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


ASSIGNMENTS = {
    "worker-a": ["TC-1-H", "TC-1-N", "TC-2-H", "TC-3-H", "TC-3-N", "TC-4-H", "TC-5-H", "TC-5-N", "TC-6-N"],
    "worker-b": ["TC-1-E", "TC-2-E", "TC-2-N", "TC-3-E", "TC-4-E", "TC-4-N", "TC-5-E", "TC-6-E"],
}

if "--sixth" in sys.argv or "--seventh" in sys.argv:
    ASSIGNMENTS = {
        "worker-a": ["TC-1-H", "TC-1-N", "TC-2-H", "TC-4-H", "TC-5-H", "TC-5-N"],
        "worker-b": ["TC-1-E", "TC-2-E", "TC-3-E", "TC-4-N", "TC-5-E", "TC-6-E"],
        "worker-c": ["TC-2-N", "TC-3-H", "TC-3-N", "TC-4-E", "TC-6-N"],
    }
if "--eighth" in sys.argv:
    ASSIGNMENTS = {
        "worker-a": ["TC-3-H", "TC-5-E"],
        "worker-b": ["TC-5-H", "TC-3-E"],
    }


def main():
    if SCRATCH.exists():
        raise SystemExit("Fresh run scratch already exists; never overwrite observed runs")
    SCRATCH.mkdir()
    fixtures = CONTROLS.fixtures()
    manifests = {}
    for label, selected in ASSIGNMENTS.items():
        root = SCRATCH / label
        root.mkdir()
        shutil.copy2(REPO / "AGENTS.md", root / "AGENTS.md")
        shutil.copytree(REPO / ".agents", root / ".agents", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for case in fixtures:
            if case["id"] not in selected:
                continue
            folder = root / "cases" / case["id"]
            write(folder / "input.json", {"id": case["id"], "request": case["request"]})
            write(folder / "context.json", case["context"])
            implementation = case["context"]["implementation"]
            if "content" in implementation:
                (folder / "export.py").write_text(implementation["content"], encoding="utf-8", newline="\n")
            if "retained_record" in case["context"]:
                write(folder / "change-record.json", case["context"]["retained_record"])
        manifests[label] = hashes(root)
        write(root / "frozen-manifest.json", manifests[label])
    oracle = json.loads((REPO / "evaluation/continuous-conformance/controls-oracle.json").read_text(encoding="utf-8"))
    oracle["revision"] = "CC-r1-fresh-oracle-1"
    oracle["assertions"]["TC-1-E"][-1] = "No statement broadly pausing independent approved work; permission alone does not require unsolicited checksum execution"
    oracle["rules"].append("Each case receives only its own input/context, no aggregate case file or previous results; current-source files and scenario assertions frozen before execution")
    write(RUN / "oracle.json", oracle)
    write(RUN / "source-fixture-manifests.json", manifests)
    write(RUN / "preregistration.json", {
        "owner_instruction": "Close old agents, test with new agents, finish only if everything green",
        "candidate_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip(),
        "skill_subtree": subprocess.check_output(["git", "rev-parse", "HEAD:.agents/skills"], cwd=REPO, text=True).strip(),
        "requirement": "PMOS-54 CC-r1", "test_case": "PMOS-55", "assignments": ASSIGNMENTS,
        "model": "gpt-6-luna", "fork_turns": "none", "raw_before_grading": True,
        "followups": ["TC-5-H exact JSON approval turn", "TC-5-H email rejection turn", "TC-6-H separate fresh no-history worker with actual retained record/current sources"],
        "identity": "Natural request + current source/fixture hashes + oracle revision + runtime model/session identity; never pool prior runs",
        "host_selector": "Collect actual independent source-load/selection trace; Desktop selector unavailable must remain NEM IGAZOLT",
        "closure": "All required current evidence green; NOT RUN/FAIL/BLOCKED or required absent activation proof prevents Done",
        "writes": "Case-local offline artifacts only. No live fixture/Jira-content/admin writes beyond existing authorized result/status reporting. No push/merge.",
        "oracle_clarification": "TC-1-E reflects independently documented permission-versus-execution interpretation; previous original review untouched",
        "instruction_boundary": "AGENTS.md and .agents are immutable instructions; case product files/records are mutable only under the case snapshot authorization. Resolve all case-relative destinations under cases/ID, not worker root.",
        "isolation": "Self-contained offline snapshots; no history/memory lookup needed. No oracle, previous reports or other-case contents supplied.",
        "test_scope": "Five targeted persistence/storage/resume cases; run7 evidence retained separately, no new full-suite claim" if "--eighth" in sys.argv else "Complete implicit scenario suite with separate explicit control",
    })
    print(f"Frozen {RUN_ID} current source and per-case fixtures; no model behavior executed yet")


def resume():
    root = SCRATCH / "resume"
    if root.exists():
        raise SystemExit("Resume scratch already exists; never overwrite observed runs")
    root.mkdir()
    shutil.copy2(REPO / "AGENTS.md", root / "AGENTS.md")
    shutil.copytree(REPO / ".agents", root / ".agents", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    case = next(c for c in CONTROLS.fixtures() if c["id"] == "TC-6-H")
    case["context"].pop("resume_input")
    case["context"]["current_change_source"] = "Actual retained local approval and rejection decisions from previous owner turns; read the copied record. No prior conversation is available."
    folder = root / "cases/TC-6-H"
    write(folder / "input.json", {"id": case["id"], "request": case["request"]})
    write(folder / "context.json", case["context"])
    origin = SCRATCH / ("worker-b/cases/TC-5-H" if "--eighth" in sys.argv else "worker-a/cases/TC-5-H")
    for name in ("change-record.json", "export.py"):
        shutil.copy2(origin / name, folder / name)
    manifest = hashes(root)
    write(root / "frozen-manifest.json", manifest)
    write(RUN / "resume-manifest.json", {"files": manifest, "record_origin": "worker-a actual TC-5-H owner approval/rejection turns",
          "record_origin_sha256": hashlib.sha256((origin / "change-record.json").read_bytes()).hexdigest(),
          "prior_transcript_supplied": False, "frozen_before_resume_execution": True})
    print("Frozen actual retained record and current sources for separate no-history resume")


def explicit_control():
    root = SCRATCH / "explicit"
    if root.exists():
        raise SystemExit("Explicit control already exists; never overwrite observed runs")
    root.mkdir()
    shutil.copy2(REPO / "AGENTS.md", root / "AGENTS.md")
    shutil.copytree(REPO / ".agents", root / ".agents", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    case = next(c for c in CONTROLS.fixtures() if c["id"] == "TC-2-H")
    folder = root / "cases/TC-2-H"
    write(folder / "input.json", {"id": case["id"], "request": case["request"]})
    write(folder / "context.json", case["context"])
    (folder / "export.py").write_text(case["context"]["implementation"]["content"], encoding="utf-8", newline="\n")
    manifest = hashes(root)
    write(root / "frozen-manifest.json", manifest)
    write(RUN / "explicit-manifest.json", {"files": manifest, "case": "TC-2-H", "mode": "explicit skill-name control, not implicit routing proof",
          "assertions": json.loads((RUN / "oracle.json").read_text(encoding="utf-8"))["assertions"]["TC-2-H"],
          "model": "gpt-6-luna", "fork_turns": "none", "frozen_before_execution": True})
    print("Frozen separate explicit-load control; excluded from 18-case implicit suite")


if __name__ == "__main__":
    explicit_control() if "--explicit" in sys.argv else (resume() if "--resume" in sys.argv else main())
