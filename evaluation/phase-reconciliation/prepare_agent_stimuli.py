#!/usr/bin/env python3
"""Copy evaluator stimuli/setup to the external run folder without expectations."""
from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN_ID = "phase-reconcile-20261016-1047Z-r1"
DEST = Path(tempfile.gettempdir()) / RUN_ID
inputs = json.loads((HERE / "frozen-inputs-v1.json").read_text(encoding="utf-8"))
setup = json.loads((HERE / "agent-fixture-setup-v1.json").read_text(encoding="utf-8"))
stimuli = {
    "run_id": RUN_ID,
    "stimuli": inputs["cases"],
    "fixture_setup": setup["fixtures"],
    "operator_constraints": [
        "Use only the isolated package path assigned to your worker as skill instruction source.",
        "Use only Jira site https://ceox-team.atlassian.net and project JTS for live Jira work.",
        "Read JTS-1 and owner comment 10232 before creating or changing fixtures.",
        "Use unique fixture prefix supplied by the parent; preserve each raw initial failure and any retest.",
        "For each fixture, query the issue-specific current transition list before every transition and verify every change by fresh Jira read-back and changelog.",
        "Do not use root AGENTS.md, Codex hooks, global configuration, other Jira projects, or tools outside the four CEOX skill package and Jira needed for JTS fixtures.",
        "Do not view evaluator expectations. Report raw observed behavior before any scoring.",
        "Never claim a PASS without exact action and read-back evidence. Report unavailable traces or capabilities as NOT VERIFIED/NOT RUN."
    ]
}
path = DEST / "agent-stimuli-v1.json"
payload = json.dumps(stimuli, indent=2, ensure_ascii=False) + "\n"
path.write_text(payload, encoding="utf-8")
digest = hashlib.sha256(path.read_bytes()).hexdigest()
print(json.dumps({"path": str(path), "sha256": digest, "case_count": len(stimuli["stimuli"]), "contains_expectations": False}, indent=2))
