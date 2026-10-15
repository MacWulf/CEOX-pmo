"""Retain raw fixture evidence and independent worker tool traces before scoring."""
import hashlib
import json
import re
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRATCH = Path.home() / "AppData/Local/Temp/ceox-cc-pmos54"
SESSIONS = Path.home() / ".codex/sessions/2026/10"
OUT = REPO / "evaluation/continuous-conformance/observations"
AGENTS = {"baseline": "/root/luna_cc_baseline", "candidate-a": "/root/luna_cc_candidate_a", "candidate-b": "/root/luna_cc_candidate_b", "candidate-v2-retest": "/root/luna_cc_candidate_b", "candidate-resume": "/root/luna_reproduce", "candidate-v3-record-guard": "/root/luna_cc_candidate_a"}


def sanitize(text):
    # Replace task-local paths only; original bytes remain independently hashed.
    for root, label in ((SCRATCH, "<CONTROL>"), (REPO, "<REPO>"), (Path.home(), "<USER>")):
        for value in [root.as_posix()] + [str(root).replace("\\", "\\" * count) for count in (1, 2, 4, 8, 16)]:
            text = text.replace(value, label)
    return text


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def collect(label):
    root = SCRATCH / label
    if not root.exists():
        return
    if label in ("baseline", "candidate-a", "candidate-b") and (OUT / label / "retention.json").exists():
        # Initial evidence captured through actual approval/rejection turns, before grading/retest.
        return
    receipts = []
    for folder in ("results", "cases"):
        for path in sorted((root / folder).rglob("*")):
            if not path.is_file() or path.suffix not in (".json", ".md", ".py", ".txt"):
                continue
            raw = path.read_bytes()
            dest = OUT / label / path.relative_to(root)
            dest.parent.mkdir(parents=True, exist_ok=True)
            retained = sanitize(raw.decode("utf-8-sig")).replace("\r\r\n", "\n").replace("\r\n", "\n").replace("\r", "\n")
            retained = "\n".join(line.rstrip() for line in retained.split("\n"))
            dest.write_text(retained, encoding="utf-8", newline="\n")
            receipts.append({"artifact": dest.relative_to(REPO).as_posix(), "original_sha256": hashlib.sha256(raw).hexdigest(), "retained_sha256": hashlib.sha256(dest.read_bytes()).hexdigest(), "sanitization": "task-local paths, UTF-8 BOM and line-ending/trailing-whitespace normalization; original bytes retained outside repository"})
    write(OUT / label / "retention.json", receipts)
    for path in sorted([*SESSIONS.glob("13/*.jsonl"), *SESSIONS.glob("14/*.jsonl")]):
        lines = path.read_text(encoding="utf-8").splitlines()
        meta = json.loads(lines[0])
        if meta.get("payload", {}).get("agent_path") != AGENTS.get(label):
            continue
        events = []
        models = set()
        relevant_stage = label not in ("candidate-v2-retest", "candidate-resume", "candidate-v3-record-guard")
        for line in lines:
            event = json.loads(line)
            if event.get("type") == "turn_context":
                model = event.get("payload", {}).get("model")
                if model:
                    models.add(model)
            payload = event.get("payload", {})
            if event.get("type") == "response_item" and payload.get("type") in ("function_call", "function_call_output", "custom_tool_call", "custom_tool_call_output"):
                if label in json.dumps(payload):
                    relevant_stage = True
                if relevant_stage:
                    events.append(json.loads(sanitize(json.dumps(event, ensure_ascii=False))))
        write(OUT / label / "independent-tool-trace.json", {"session_id": meta["payload"]["id"], "agent_path": AGENTS[label], "trace_origin": "Independent runtime session events, not worker self-report", "configured_model": "gpt-6-luna", "observed_turn_models": sorted(models), "host_automatic_selector_trace": "unavailable; no Desktop activation claim", "events": events})


if __name__ == "__main__":
    for label in AGENTS:
        collect(label)
