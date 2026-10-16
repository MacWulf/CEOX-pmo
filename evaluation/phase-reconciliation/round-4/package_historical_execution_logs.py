#!/usr/bin/env python3
"""Sanitize and package Round 4 coordinator/worker execution logs."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import re
import tarfile
from pathlib import Path
from typing import Any


BRANCHES = {
    "experiment/r4-00-control": "00-control",
    "experiment/r4-01-project-roles": "01-project-roles",
    "experiment/r4-02-requirement-authority": "02-requirement-authority",
    "experiment/r4-03-phase-oracle": "03-phase-oracle",
    "experiment/r4-04-connector-preflight": "04-connector-preflight",
    "experiment/r4-05-roles-authority": "05-roles-authority",
    "experiment/r4-06-roles-authority-phase": "06-roles-authority-phase",
    "experiment/r4-07-combined": "07-combined",
}
BEHAVIOR_TASKS = {
    "luna_r4_control_a", "luna_r4_control_b",
    "blind_alpha", "blind_beta", "blind_beta_retry",
    "isolated_luna_observer_a", "observer_beta",
    "observer_gamma", "observer_delta",
    "r4_a_worker", "r4_b_worker",
    "r4_05_a_worker", "r4_05_b_worker",
    "r4_06_a_worker", "r4_06_b_worker",
    "r4_07_a_worker", "r4_07_b_worker",
}
REVIEW_TASKS = {
    "r4_07_blind_review", "r4_07_t17_adjudicator",
    "r4_audit_variants", "r4_audit_provenance",
}

BASE_SHA = "8832b9880a7dc1397f8e2159a6a0afcef35a0f2b"
SECRET_KEY = re.compile(
    r"(?i)(authorization|password|passwd|secret|api[_-]?key|access[_-]?token|refresh[_-]?token|cookie|nextPageToken|pageToken|token)"
)
PATH_PREFIXES = (
    (re.compile(r"(?i)C:\\Users\\User\\Desktop\\PM\\CEOXPMO"), "<REPO_ROOT>"),
    (re.compile(r"(?i)C:\\Users\\User\\AppData\\Local\\Temp"), "<TEMP_ROOT>"),
    (re.compile(r"(?i)C:\\Users\\User"), "<LOCAL_USER_ROOT>"),
    (re.compile(r"(?i)C:\\Program Files"), "<LOCAL_PROGRAMS_ROOT>"),
    (re.compile(r"(?i)C:\\Windows"), "<LOCAL_WINDOWS_ROOT>"),
    (re.compile(r"(?i)\b[A-Z]:(?:[\\/])+[^\\/\s\"']+(?:[\\/][^\\/\s\"']+)*"), "<LOCAL_WINDOWS_PATH>"),
    (re.compile(r"(?i)(?:\\\\){1,}[A-Z0-9._-]+(?:(?:\\\\){1,2}[A-Z0-9._-]+)*"), "<LOCAL_ESCAPED_PATH>"),
    (re.compile(r"(?i)\\\\[^\\/\s\"']+(?:[\\/][^\\/\s\"']+)*"), "<LOCAL_UNC_PATH>"),
    (re.compile(r"(?i)/(?:root|home|tmp|mnt|private/tmp)/[^\s\"']+"), "<LOCAL_UNIX_PATH>"),
)
BEARER = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/-]+=*")
API_SECRET = re.compile(r"\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{20,}|ATATT3[A-Za-z0-9]{20,})\b")
EMAIL_VALUE = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
LOCAL_ABSOLUTE_PATH = re.compile(
    r"(?i)(?:\b[A-Z]:[\\/]+[^\\/\s\"<>;]+(?:[\\/][^\\/\s\"<>;]+)*|"
    r"(?:\\\\|//)[^\\/\s\"<>;]+[\\/]+[^\\/\s\"<>;]+(?:[\\/][^\\/\s\"<>;]+)*|"
    r"/(?:root|home|tmp|mnt|private/tmp)/[^\s\"<>;]+)"
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sanitize(value: Any, counts: dict[str, int], key: str = "") -> Any:
    if isinstance(value, dict):
        clean = {}
        for raw_key, raw_value in value.items():
            if raw_key == "base_instructions":
                counts["omitted_base_instructions"] += 1
                clean[raw_key] = "<omitted: runtime instruction payload>"
            elif SECRET_KEY.search(raw_key):
                counts["redacted_secret_fields"] += 1
                clean[raw_key] = "<redacted>"
            elif raw_key.lower() in {"email", "emailaddress"}:
                counts["redacted_email_fields"] += 1
                clean[raw_key] = "<redacted>"
            else:
                clean[raw_key] = sanitize(raw_value, counts, raw_key)
        return clean
    if isinstance(value, list):
        return [sanitize(item, counts, key) for item in value]
    if isinstance(value, str):
        out = value
        out, n = LOCAL_ABSOLUTE_PATH.subn("<LOCAL_PATH>", out)
        counts["redacted_local_absolute_paths"] += n
        for pattern, replacement in PATH_PREFIXES:
            out, n = pattern.subn(replacement, out)
            counts["redacted_local_path_roots"] += n
        out, n = BEARER.subn("Bearer <redacted>", out)
        counts["redacted_bearer_values"] += n
        out, n = API_SECRET.subn("<redacted-secret>", out)
        counts["redacted_api_secrets"] += n
        out, n = EMAIL_VALUE.subn("<redacted-email>", out)
        counts["redacted_email_values"] += n
        return out
    return value


def execution_record(obj: dict[str, Any]) -> bool:
    kind = obj.get("type")
    if kind == "session_meta":
        return True
    if kind not in {"response_item", "event_msg", "inter_agent_communication_metadata"}:
        return False
    payload = obj.get("payload", {})
    if kind == "response_item" and payload.get("type") == "message":
        return payload.get("role") in {"user", "assistant", "tool"}
    return True


def sanitize_jsonl(raw: bytes, *, start_at_phrase: str | None = None) -> tuple[bytes, dict[str, Any]]:
    lines = raw.splitlines()
    start = 0
    if start_at_phrase:
        found = [i for i, line in enumerate(lines) if start_at_phrase.encode("utf-8") in line]
        if not found:
            raise ValueError(f"Start marker missing: {start_at_phrase}")
        start = found[0]
    counts = {
        "omitted_base_instructions": 0,
        "redacted_secret_fields": 0,
        "redacted_email_fields": 0,
        "redacted_local_path_roots": 0,
        "redacted_local_absolute_paths": 0,
        "redacted_bearer_values": 0,
        "redacted_api_secrets": 0,
        "redacted_email_values": 0,
        "omitted_non_execution_records": 0,
        "omitted_system_or_developer_messages": 0,
    }
    safe_lines: list[bytes] = []
    inherited_agents_context = False
    for line in lines[start:]:
        if not line.strip():
            continue
        obj = json.loads(line)
        if not execution_record(obj):
            counts["omitted_non_execution_records"] += 1
            continue
        if obj.get("type") == "response_item":
            payload = obj.get("payload", {})
            if payload.get("type") == "message" and payload.get("role") in {"system", "developer"}:
                counts["omitted_system_or_developer_messages"] += 1
                continue
            if payload.get("type") == "message" and payload.get("role") == "user":
                content = json.dumps(payload.get("content", []), ensure_ascii=False)
                if "AGENTS.md instructions" in content:
                    inherited_agents_context = True
        safe = sanitize(obj, counts)
        encoded = json.dumps(safe, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        decoded = encoded.decode("utf-8")

        def find_path(value: Any) -> str | None:
            if isinstance(value, str):
                match = LOCAL_ABSOLUTE_PATH.search(value)
                return match.group(0) if match else None
            if isinstance(value, dict):
                return next((found for item in value.values() if (found := find_path(item))), None)
            if isinstance(value, list):
                return next((found for item in value if (found := find_path(item))), None)
            return None

        path_match = find_path(safe)
        if path_match:
            kind = obj.get("type", "unknown")
            payload = obj.get("payload", {})
            raise ValueError(
                f"Unredacted local absolute path {path_match!r} remains "
                f"in record type={kind}, payload_type={payload.get('type')}"
            )
        if BEARER.search(decoded) or API_SECRET.search(decoded):
            raise ValueError("Credential-shaped value remains in transcript")
        if EMAIL_VALUE.search(decoded):
            raise ValueError("Email-shaped value remains in transcript")
        safe_lines.append(encoded)
    output = b"\n".join(safe_lines) + (b"\n" if safe_lines else b"")
    meta = {
        "input_line_count": len(lines),
        "selected_line_start_1based": start + 1,
        "selected_line_end_1based": len(lines),
        "selected_record_count": len(safe_lines),
        "sanitized_sha256": digest(output),
        "inherited_agents_context_visible": inherited_agents_context,
        "redactions_and_omissions": counts,
    }
    return output, meta


def load_session(path: Path) -> tuple[dict[str, Any], bytes]:
    raw = path.read_bytes()
    first = json.loads(raw.splitlines()[0])
    if first.get("type") != "session_meta":
        raise ValueError(f"Missing session_meta in {path.name}")
    return first.get("payload", {}), raw


def spawn_provenance(parent_raw: bytes) -> dict[str, dict[str, Any]]:
    found: dict[str, dict[str, Any]] = {}
    for line in parent_raw.splitlines():
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        payload = obj.get("payload", {})
        if obj.get("type") != "response_item" or payload.get("name") != "spawn_agent":
            continue
        args = payload.get("arguments")
        if isinstance(args, str):
            try:
                args = json.loads(args)
            except json.JSONDecodeError:
                continue
        if not isinstance(args, dict):
            continue
        task_name = args.get("task_name")
        if not isinstance(task_name, str) or task_name not in BEHAVIOR_TASKS | REVIEW_TASKS:
            continue
        found[task_name] = {
            "model": args.get("model"),
            "fork_turns": args.get("fork_turns"),
            "reasoning_effort": args.get("reasoning_effort"),
            "launch_record_present": True,
            "encrypted_task_message_present": bool(args.get("message")),
            "task_message_retained": False,
        }
    return found


def add_bytes(tar: tarfile.TarFile, name: str, data: bytes) -> None:
    info = tarfile.TarInfo(name)
    info.size = len(data)
    info.mtime = 0
    tar.addfile(info, io.BytesIO(data))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sessions-root", required=True, type=Path)
    parser.add_argument("--parent-session", required=True, type=Path)
    parser.add_argument("--output-root", required=True, type=Path)
    args = parser.parse_args()
    out_root = args.output_root.resolve()
    out_root.mkdir(parents=True, exist_ok=False)

    parent_raw = args.parent_session.read_bytes()
    launches = spawn_provenance(parent_raw)
    grouped: dict[str, list[tuple[str, Path, dict[str, Any], bytes]]] = {k: [] for k in BRANCHES}
    reviewer_sessions: list[tuple[str, Path, dict[str, Any], bytes]] = []
    for path in args.sessions_root.rglob("*.jsonl"):
        try:
            meta, raw = load_session(path)
        except (OSError, ValueError, json.JSONDecodeError, IndexError):
            continue
        branch = meta.get("git", {}).get("branch")
        agent_path = meta.get("agent_path") or ""
        if branch not in BRANCHES or not agent_path.startswith("/root/"):
            continue
        task = agent_path.rsplit("/", 1)[-1]
        item = (task, path, meta, raw)
        if task in REVIEW_TASKS:
            reviewer_sessions.append(item)
        elif task in BEHAVIOR_TASKS:
            grouped[branch].append(item)

    counts = {}
    for branch, run_id in BRANCHES.items():
        sessions = sorted(grouped[branch], key=lambda x: x[0])
        if len(sessions) < 2:
            raise ValueError(f"Fewer than two worker session logs for {branch}: {len(sessions)}")
        archive_path = out_root / f"runs/{run_id}/worker-sessions.tar.gz"
        archive_path.parent.mkdir(parents=True, exist_ok=True)
        index: dict[str, Any] = {
            "variant_branch": branch,
            "variant_id": run_id,
            "common_start_sha": BASE_SHA,
            "worker_session_count": len(sessions),
            "workers": [],
            "privacy": {
                "local_absolute_path_roots_redacted": True,
                "credential_fields_and_bearer_values_redacted": True,
                "runtime_base_instructions_omitted": True,
                "system_and_developer_messages_omitted": True,
            },
            "limitations": [
                "Sanitized session records preserve user/assistant messages, tool calls, tool outputs and execution events; system/developer prompts and runtime base instructions are omitted.",
                "The task message in the parent spawn record is encrypted by the platform and is not retained as readable prompt text.",
                "No host-level filesystem containment or exact skill activation trace is established by these logs.",
            ],
        }
        archive_buffer = io.BytesIO()
        with gzip.GzipFile(fileobj=archive_buffer, mode="wb", compresslevel=9, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for number, (task, path, meta, raw) in enumerate(sessions, start=1):
                    sanitized, trace = sanitize_jsonl(raw)
                    filename = f"worker-{number:02d}.jsonl"
                    add_bytes(tar, filename, sanitized)
                    launch = launches.get(task, {})
                    index["workers"].append({
                        "archive_file": filename,
                        "task_alias": f"worker-{number:02d}",
                        "agent_task_name": task,
                        "session_id": meta.get("session_id") or meta.get("id"),
                        "git_branch_at_launch": meta.get("git", {}).get("branch"),
                        "git_commit_at_launch": meta.get("git", {}).get("commit_hash"),
                        "model_from_parent_launch_record": launch.get("model"),
                        "fork_turns_from_parent_launch_record": launch.get("fork_turns"),
                        "launch_record_present": launch.get("launch_record_present", False),
                        "source_session_sha256": digest(raw),
                        **trace,
                    })
                index_bytes = json.dumps(index, indent=2, ensure_ascii=False).encode("utf-8") + b"\n"
                add_bytes(tar, "INDEX.json", index_bytes)
        archive_bytes = archive_buffer.getvalue()
        archive_path.write_bytes(archive_bytes)
        index_path = archive_path.with_name("worker-session-index.json")
        index_path.write_bytes(index_bytes)
        counts[run_id] = {
            "workers": len(sessions),
            "archive_sha256": digest(archive_bytes),
            "index_sha256": digest(index_bytes),
        }

    if reviewer_sessions:
        reviewer_dir = out_root / "runs/07-combined/reviewer-session-logs"
        reviewer_dir.mkdir(parents=True, exist_ok=True)
        review_index = {"reviewer_sessions": [], "privacy": {"local_absolute_path_roots_redacted": True}}
        for number, (task, _path, meta, raw) in enumerate(sorted(reviewer_sessions, key=lambda x: x[0]), start=1):
            sanitized, trace = sanitize_jsonl(raw)
            path = reviewer_dir / f"reviewer-{number:02d}.jsonl.gz"
            compressed = gzip.compress(sanitized, compresslevel=9, mtime=0)
            path.write_bytes(compressed)
            review_index["reviewer_sessions"].append({
                "task_alias": f"reviewer-{number:02d}",
                "agent_task_name": task,
                "session_id": meta.get("session_id") or meta.get("id"),
                "source_session_sha256": digest(raw),
                "sanitized_sha256": trace["sanitized_sha256"],
                "archive_sha256": digest(compressed),
                "model_from_parent_launch_record": launches.get(task, {}).get("model"),
                **trace,
            })
        (reviewer_dir / "reviewer-session-index.json").write_text(
            json.dumps(review_index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )

    coordinator, coordinator_trace = sanitize_jsonl(
        parent_raw,
        start_at_phrase="CEOX PMO – Round 4: izolált, kumulatív kísérlet",
    )
    coordinator_path = out_root / "runs/07-combined/coordinator-session-r4.jsonl.gz"
    coordinator_path.parent.mkdir(parents=True, exist_ok=True)
    coordinator_gz = gzip.compress(coordinator, compresslevel=9, mtime=0)
    coordinator_path.write_bytes(coordinator_gz)
    coordinator_index = {
        "task_thread_id": "01a143fc-c0ff-7bc3-b3b3-259c24318a3c",
        "common_start_sha": BASE_SHA,
        "source_session_sha256": digest(parent_raw),
        **coordinator_trace,
        "gzip_sha256": digest(coordinator_gz),
        "privacy": {
            "local_absolute_path_roots_redacted": True,
            "credential_fields_and_bearer_values_redacted": True,
            "runtime_base_instructions_omitted": True,
            "system_and_developer_messages_omitted": True,
        },
    }
    (coordinator_path.with_name("coordinator-session-index.json")).write_text(
        json.dumps(coordinator_index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (out_root / "session-package-summary.json").write_text(
        json.dumps({"variants": counts, "coordinator": coordinator_index}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"variants": counts, "coordinator_gzip_sha256": digest(coordinator_gz)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
