#!/usr/bin/env python3
"""Run required structural and repository tests, preserving exact output and exit codes."""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "static-checks.json"
COMMANDS = [
    [sys.executable, "scripts/validate_repo.py"],
    [sys.executable, ".agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py", "--root", "."],
    [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
    ["git", "diff", "--check"],
]

results = []
for command in COMMANDS:
    run = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    results.append({
        "command": command,
        "exit_code": run.returncode,
        "stdout": run.stdout,
        "stderr": run.stderr,
    })

document = {
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "branch": subprocess.check_output(["git", "branch", "--show-current"], cwd=ROOT, text=True).strip(),
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    "results": results,
}
OUT.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
for result in results:
    print(f"$ {' '.join(result['command'])}\nexit={result['exit_code']}")
    print(result["stdout"], end="")
    print(result["stderr"], end="")
print(f"Saved {OUT}")
sys.exit(1 if any(result["exit_code"] for result in results) else 0)
