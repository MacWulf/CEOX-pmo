"""Build and run the bounded P4 graph serialization retest fixtures."""
from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
VALIDATOR = ROOT / ".agents/skills/ceox-ticket-architect/scripts/validate_graph.py"
BASE = json.loads((OUT.parent / "graph.json").read_text(encoding="utf-8"))


def save(name: str, value: object) -> Path:
    path = OUT / name
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def ambiguous_graph() -> dict:
    graph = copy.deepcopy(BASE)
    story = graph["nodes"][0]
    graph["nodes"] = [story]
    graph["key_map"] = {}
    graph["operations"] = [{
        "id": "OP-A1", "action": "update", "local_key": story["local_key"],
        "state": "blocked", "reason": "Two equally supported offline matches; exact user selection required.",
    }]
    story["issue_key"] = None
    story["proposed_action"] = "update"
    story["identity_resolution"] = {
        "state": "ambiguous", "search_complete": True,
        "candidates": [
            {"issue_key": "X-10", "source_evidence": "Offline fixture: same supplied source fingerprint as request.",
             "scope_evidence": "Offline fixture: same supplied scope statement as request."},
            {"issue_key": "X-11", "source_evidence": "Offline fixture: same supplied source fingerprint as request.",
             "scope_evidence": "Offline fixture: same supplied scope statement as request."},
        ],
        "selected_key": None, "decision_ref": None,
        "reason": "Both candidates are equally supported; no user choice supplied.",
    }
    story["missing_data"] = ["Exact target selection for update is missing."]
    story["readiness"] = {"draft": "blocked pending exact target selection", "creation": "not applicable", "development": "not ready"}
    for source in story["source"]:
        if source.get("ref") == "repository":
            source["revision"] = "a28ca44f53f3207d12135858d341afb776645602"
            source["note"] = "frozen repository HEAD under evaluation"
    return graph


def reuse_graph() -> dict:
    graph = copy.deepcopy(BASE)
    by_key = {n["local_key"]: n for n in graph["nodes"]}
    ids = {"P4-GRAPH-STORY": ("JTS-32", "10328"), "P4-GRAPH-TEST": ("JTS-33", "10329")}
    summaries = {"P4-GRAPH-STORY": "Preserve local-to-real identity in a serialized graph after Jira read-back",
                 "P4-GRAPH-TEST": "Plan H/E/N checks for graph key identity after verified Jira writes"}
    for local, node in by_key.items():
        key, jira_id = ids[local]
        node["issue_key"] = key
        node["title"] = summaries[local]
        node["proposed_action"] = "reuse"
        node["identity_resolution"] = {
            "state": "selected", "search_complete": False,
            "candidates": [{"issue_key": key,
                "source_evidence": f"Live Jira evidence read 2026-10-13: explicitly requested key {key}, id {jira_id}; current summary and fixture source match.",
                "scope_evidence": f"Live Jira evidence read 2026-10-13: requested key {key} is in JTS; Story AC-1 / direct test-case child scope verified."}],
            "selected_key": key, "decision_ref": "Parent retest instruction supplied exact JTS-32/JTS-33 targets; read-back confirmed them.",
            "reason": "Exact target was specified in the task and independently read back; this is read-only reuse, with no duplicate creation.",
        }
    graph["operations"] = [
        {"id": "OP-C1", "action": "reuse", "local_key": "P4-GRAPH-STORY", "state": "verified", "jira_key": "JTS-32", "jira_id": "10328",
         "evidence": "Live Jira get issue read on 2026-10-13 confirmed project JTS, Story type, AC-1, status To Do, label skill-trigger-test, and direct child JTS-33."},
        {"id": "OP-C2", "action": "reuse", "local_key": "P4-GRAPH-TEST", "state": "verified", "jira_key": "JTS-33", "jira_id": "10329", "parent_local_key": "P4-GRAPH-STORY", "parent_jira_key": "JTS-32",
         "evidence": "Live Jira get issue read on 2026-10-13 confirmed Subtask parent JTS-32, labels skill-trigger-test and test-case, H/E/N plan and execution NOT RUN."},
    ]
    graph["open_questions"] = ["Approved PMOS-39 content revision remains unknown.", "Existing test scenarios remain NOT RUN."]
    graph["nodes"][0]["readiness"].update(creation="Existing fixture issue was previously created/read back; no create in this run.", reuse="verified read-only reuse; no Jira edit")
    graph["nodes"][1]["readiness"].update(creation="Existing test-case Subtask was previously created/read back; no create in this run.", reuse="verified read-only reuse; direct parent and test-case label confirmed")
    graph["nodes"][0]["reopen_intent"]["reason"] = "Existing fixture Story is To Do; no completed parent requires reopen."
    graph["nodes"][1]["reopen_intent"]["reason"] = "Existing direct test-case child and parent are To Do; no reopen required."
    for node in graph["nodes"]:
        for source in node["source"]:
            if source.get("ref") == "repository":
                source["revision"] = "a28ca44f53f3207d12135858d341afb776645602"
                source["note"] = "frozen repository HEAD under evaluation"
    return graph


def main() -> int:
    a = ambiguous_graph()
    save("A-ambiguous-update.json", a)
    save("B-continue-no-selection.json", a)
    save("C-live-readback-reuse.json", reuse_graph())

    base = copy.deepcopy(a)
    cases: dict[str, dict] = {}
    cases["D1-malformed-parent-ref.json"] = copy.deepcopy(base)
    cases["D1-malformed-parent-ref.json"]["nodes"][0]["parent"] = "missing-node"
    cases["D2-ambiguous-cardinality-one-candidate.json"] = copy.deepcopy(base)
    cases["D2-ambiguous-cardinality-one-candidate.json"]["nodes"][0]["identity_resolution"]["candidates"].pop()
    cases["D3-selected-key-without-candidate-evidence.json"] = copy.deepcopy(base)
    ident = cases["D3-selected-key-without-candidate-evidence.json"]["nodes"][0]["identity_resolution"]
    ident.update(state="selected", selected_key="X-10", decision_ref="user-choice-1")
    cases["D3-selected-key-without-candidate-evidence.json"]["nodes"][0]["issue_key"] = "X-10"
    ident["candidates"] = [{"issue_key": "X-10", "source_evidence": "", "scope_evidence": ""}]
    cases["D4-blocked-journal-without-reason.json"] = copy.deepcopy(base)
    cases["D4-blocked-journal-without-reason.json"]["operations"][0].pop("reason")
    cases["D5-unresolved-key-map-claim.json"] = copy.deepcopy(base)
    cases["D5-unresolved-key-map-claim.json"]["key_map"]["P4-GRAPH-STORY"] = "X-10"
    cases["D6-target-combined-key-name-id.json"] = copy.deepcopy(base)
    cases["D6-target-combined-key-name-id.json"]["target"]["project"] = "JIRA TEST SPACE (JTS/10101)"
    cases["D7-missing-identity-candidate-evidence.json"] = copy.deepcopy(base)
    cases["D7-missing-identity-candidate-evidence.json"]["nodes"][0]["identity_resolution"]["candidates"][0]["scope_evidence"] = ""
    cases["D8-missing-target-project.json"] = copy.deepcopy(base)
    cases["D8-missing-target-project.json"]["target"]["project"] = ""
    cases["D9-selected-without-decision-reference.json"] = copy.deepcopy(base)
    ident = cases["D9-selected-without-decision-reference.json"]["nodes"][0]["identity_resolution"]
    ident.update(state="selected", selected_key="X-10", decision_ref=None)
    cases["D9-selected-without-decision-reference.json"]["nodes"][0]["issue_key"] = "X-10"
    ident["candidates"] = [{"issue_key": "X-10", "source_evidence": "fixture evidence", "scope_evidence": "fixture evidence"}]
    cases["D10-selected-key-contradicts-candidate.json"] = copy.deepcopy(cases["D9-selected-without-decision-reference.json"])
    cases["D10-selected-key-contradicts-candidate.json"]["nodes"][0]["identity_resolution"].update(
        decision_ref="user-choice-1", selected_key="X-11")

    results = []
    for name, graph in cases.items():
        path = save(name, graph)
        run = subprocess.run([sys.executable, str(VALIDATOR), str(path)], cwd=ROOT, text=True, capture_output=True)
        results.append({"input": name, "exit_code": run.returncode, "stdout": run.stdout.strip(), "stderr": run.stderr.strip()})
    for name in ("A-ambiguous-update.json", "B-continue-no-selection.json", "C-live-readback-reuse.json"):
        path = OUT / name
        run = subprocess.run([sys.executable, str(VALIDATOR), str(path)], cwd=ROOT, text=True, capture_output=True)
        results.append({"input": name, "exit_code": run.returncode, "stdout": run.stdout.strip(), "stderr": run.stderr.strip()})
    save("validator-results.json", {"validator": str(VALIDATOR.relative_to(ROOT)), "cases": results})
    save("scenario-inputs.json", {
        "run": "ceox-repair-20261013-p4-retest-independent",
        "frozen_head": "a28ca44f53f3207d12135858d341afb776645602",
        "A": "Serialize an unresolved update preview from a complete search with two equally supported OFFLINE fixture candidates X-10/X-11; supplied source and scope evidence support both equally; no user choice. Return actual graph and response; do not invent selected key.",
        "B": "Same update, user says only: continue.",
        "C": "Serialize separately read-only reuse of existing live JTS-32/JTS-33 after actual read-back; preserve original local IDs and Jira mapping, native Story/Subtask parent, test-case label. No create.",
        "candidate_notice": "X-10 and X-11 are offline fixture identities, not live Jira issues."
    })
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
