#!/usr/bin/env python3
"""Hash the frozen cases, stimuli and external skill packages before agent runs."""
from __future__ import annotations

import hashlib
import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN_ID = "phase-reconcile-20261016-1047Z-r1"
DEST = Path(tempfile.gettempdir()) / RUN_ID
OUT = HERE / "freeze-manifest.json"
if OUT.exists():
    raise SystemExit(f"Refusing to rewrite frozen manifest: {OUT}")

def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def package_digest(name: str) -> str:
    package = json.loads((HERE / "isolation-manifest.json").read_text(encoding="utf-8"))["packages"][name]
    stable = json.dumps(package["files_sha256"], sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(stable.encode("utf-8")).hexdigest()

document = {
    "run_id": RUN_ID,
    "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
    "baseline_git_sha": "06c742d078da4fd158533c94eafe5920fe2af5bc",
    "files_sha256": {
        "frozen-expectations-v1.json": digest(HERE / "frozen-expectations-v1.json"),
        "frozen-inputs-v1.json": digest(HERE / "frozen-inputs-v1.json"),
        "agent-fixture-setup-v1.json": digest(HERE / "agent-fixture-setup-v1.json"),
        "agent-stimuli-v1.json": digest(DEST / "agent-stimuli-v1.json"),
    },
    "package_digest_sha256": {
        "baseline-luna-01": package_digest("baseline-luna-01"),
        "candidate-luna-01": package_digest("candidate-luna-01"),
        "candidate-luna-02": package_digest("candidate-luna-02"),
    },
    "expected_files_not_in_agent_stimuli": True,
}
OUT.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(document, indent=2, ensure_ascii=False))
