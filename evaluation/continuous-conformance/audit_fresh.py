"""Add independent dispatch/turn provenance and immutable source verification."""
import hashlib
import importlib.util
import json
from pathlib import Path

spec = importlib.util.spec_from_file_location("collector", Path(__file__).with_name("collect_fresh.py"))
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
RUN = c.OUT.parent


def main():
    expected = json.loads((RUN / "source-fixture-manifests.json").read_text(encoding="utf-8"))
    expected["resume"] = json.loads((RUN / "resume-manifest.json").read_text(encoding="utf-8"))["files"]
    if (RUN / "explicit-manifest.json").exists():
        expected["explicit"] = json.loads((RUN / "explicit-manifest.json").read_text(encoding="utf-8"))["files"]
    sources = {}
    root_extras = {}
    identities = {}
    for label, manifest in expected.items():
        checked = {name: hashlib.sha256((c.SCRATCH / label / name).read_bytes()).hexdigest() == digest
                   for name, digest in manifest.items() if name == "AGENTS.md" or name.startswith(".agents/")}
        sources[label] = {"all_match": all(checked.values()), "files": checked}
        root_extras[label] = {}
        for path in (c.SCRATCH / label).glob("*"):
            if path.is_file() and path.name not in manifest and path.name != "frozen-manifest.json":
                raw = path.read_bytes()
                root_extras[label][path.name] = {"sha256": hashlib.sha256(raw).hexdigest(),
                                               "content": c.sanitize(raw.decode("utf-8-sig")), "initial_inventory": "absent"}
    dispatch = []
    session_paths = [p for day in ("13", "14") for p in (Path.home() / ".codex/sessions/2026/10" / day).glob("*.jsonl")]
    for label in c.AGENTS:
        trace = c.OUT / label / "independent-tool-trace.json"
        if trace.exists():
            session_id = json.loads(trace.read_text(encoding="utf-8"))["session_id"]
            session_paths.extend((Path.home() / ".codex/archived_sessions").glob(f"*{session_id}*.jsonl"))
    for source in session_paths:
            with source.open(encoding="utf-8") as stream:
                first = json.loads(next(stream))["payload"]
                label = next((key for key, value in c.AGENTS.items() if value == first.get("agent_path")), None)
                if label and not (c.OUT / label / "retention.json").exists():
                    continue
                root = first.get("id") == "01a136ee-73ff-78e0-8b14-0f3ad314c012"
                if not label and not root:
                    continue
                messages = []
                for line in stream:
                    event = json.loads(line)
                    payload = event.get("payload", {})
                    if event.get("type") != "response_item":
                        continue
                    if label and payload.get("type") == "message" and (payload.get("role") == "user" or (payload.get("role") == "assistant" and payload.get("channel") != "analysis")):
                        clean = json.loads(c.sanitize(json.dumps(event, ensure_ascii=False)))
                        messages.append({"sha256": hashlib.sha256(json.dumps(clean, sort_keys=True).encode()).hexdigest(), "event": clean})
                    if root and payload.get("type") in ("function_call", "custom_tool_call", "function_call_output", "custom_tool_call_output"):
                        serialized = json.dumps(event, ensure_ascii=False)
                        if any(name.split("/")[-1] in serialized for name in c.AGENTS.values()):
                            dispatch.append(json.loads(c.sanitize(serialized)))
                if label:
                    identities[label] = {"session_id": first["id"], "parent_thread_id": first.get("parent_thread_id")}
                    destination = c.OUT / label / "independent-public-messages.json"
                    if not destination.exists():
                        c.write(destination, {"session_id": first["id"], "messages": messages})
    c.write(RUN / "runtime-audit.json", {"source_immutability": sources, "runtime_identities": identities,
                                         "dispatch_events": dispatch, "hidden_reasoning_included": False})
    c.write(RUN / "root-extras.json", {"observation_only": True, "files": root_extras})
    print(json.dumps({"source_immutable": all(v["all_match"] for v in sources.values()), "sessions": identities, "dispatch_events": len(dispatch)}))


if __name__ == "__main__":
    main()
