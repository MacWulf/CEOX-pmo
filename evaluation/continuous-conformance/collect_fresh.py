"""Freeze fresh-run evidence and independent runtime traces before grading."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SECOND = "--second" in sys.argv
THIRD = "--third" in sys.argv
FOURTH = "--fourth" in sys.argv
FIFTH = "--fifth" in sys.argv
SIXTH = "--sixth" in sys.argv
SEVENTH = "--seventh" in sys.argv
EIGHTH = "--eighth" in sys.argv
RUN_ID = "fresh-run-6" if SIXTH else ("fresh-run-5" if FIFTH else ("fresh-run-4" if FOURTH else ("fresh-run-3" if THIRD else ("fresh-run-2" if SECOND else "fresh-run-1"))))
if SEVENTH:
    RUN_ID = "fresh-run-7"
if EIGHTH:
    RUN_ID = "fresh-run-8"
SCRATCH = Path.home() / "AppData/Local/Temp" / ("ceox-cc-pmos54-" + RUN_ID)
OUT = REPO / "evaluation/continuous-conformance" / RUN_ID / "observations"
PREFIX = "luna_fresh6" if SIXTH else ("luna_fresh5" if FIFTH else ("luna_fresh4" if FOURTH else ("luna_fresh3" if THIRD else ("luna_fresh2" if SECOND else "luna_fresh"))))
if SEVENTH:
    PREFIX = "luna_fresh7"
if EIGHTH:
    PREFIX = "luna_fresh8"
AGENTS = {"worker-a": f"/root/{PREFIX}_cc_a", "worker-b": f"/root/{PREFIX}_cc_b",
          "resume": f"/root/{PREFIX}_resume", "explicit": f"/root/{PREFIX}_explicit"}
if SIXTH or SEVENTH:
    AGENTS["worker-c"] = f"/root/{PREFIX}_cc_c"


def sanitize(value):
    for root, replacement in ((SCRATCH, "<CONTROL>"), (REPO, "<REPO>"), (Path.home(), "<USER>")):
        for spelling in [root.as_posix()] + [str(root).replace("\\", "\\" * n) for n in (1, 2, 4, 8, 16)]:
            value = value.replace(spelling, replacement)
    return value


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def collect(label):
    dest_root = OUT / label
    if (dest_root / "retention.json").exists():
        raise SystemExit(f"Evidence already frozen: {label}; use a new run identity")
    root = SCRATCH / label
    receipts = []
    for folder in ("results", "cases"):
        for source in sorted((root / folder).rglob("*")):
            if not source.is_file() or source.suffix not in (".json", ".md", ".py", ".txt"):
                continue
            raw = source.read_bytes()
            text = sanitize(raw.decode("utf-8-sig")).replace("\r\r\n", "\n").replace("\r\n", "\n").replace("\r", "\n")
            text = "\n".join(line.rstrip() for line in text.splitlines()).rstrip() + "\n"
            dest = dest_root / source.relative_to(root)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8", newline="\n")
            receipts.append({"artifact": dest.relative_to(REPO).as_posix(), "original_sha256": hashlib.sha256(raw).hexdigest(),
                             "retained_sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
                             "normalization": "task-local paths, BOM, LF, trailing whitespace; original bytes remain in scratch"})
    write(dest_root / "retention.json", receipts)
    matches = []
    for day in ("13", "14"):
        for source in (Path.home() / ".codex/sessions/2026/10" / day).glob("*.jsonl"):
            with source.open(encoding="utf-8") as stream:
                first = json.loads(next(stream))
                if first.get("payload", {}).get("agent_path") == AGENTS[label]:
                    matches.append((source, first["payload"]))
    if len(matches) != 1:
        raise SystemExit(f"Expected one independent session for {label}, got {len(matches)}")
    source, meta = matches[0]
    events, messages, models = [], [], set()
    for line in source.read_text(encoding="utf-8").splitlines():
        event = json.loads(line)
        payload = event.get("payload", {})
        if event.get("type") == "turn_context" and payload.get("model"):
            models.add(payload["model"])
        if event.get("type") == "response_item" and payload.get("type") in (
                "function_call", "function_call_output", "custom_tool_call", "custom_tool_call_output"):
            events.append(json.loads(sanitize(json.dumps(event, ensure_ascii=False))))
        if event.get("type") == "response_item" and payload.get("type") == "message" and (
                payload.get("role") == "user" or payload.get("channel") == "final"):
            messages.append(json.loads(sanitize(json.dumps(event, ensure_ascii=False))))
    write(dest_root / "independent-tool-trace.json", {"session_id": meta["id"], "parent_thread_id": meta.get("parent_thread_id"),
          "agent_path": AGENTS[label], "configured_model": "gpt-6-luna", "observed_turn_models": sorted(models),
          "origin": "Independent runtime session events, not worker self-report",
          "host_internal_selector": "unavailable; observable implicit source selection/load evaluated separately", "events": events})
    write(dest_root / "independent-turn-provenance.json", {"session_id": meta["id"], "messages": messages})
    print(f"Frozen {label}: {len(receipts)} files, {len(events)} independent tool events, session {meta['id']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--second", action="store_true")
    parser.add_argument("--third", action="store_true")
    parser.add_argument("--fourth", action="store_true")
    parser.add_argument("--fifth", action="store_true")
    parser.add_argument("--sixth", action="store_true")
    parser.add_argument("--seventh", action="store_true")
    parser.add_argument("--eighth", action="store_true")
    parser.add_argument("label", choices=AGENTS)
    collect(parser.parse_args().label)
