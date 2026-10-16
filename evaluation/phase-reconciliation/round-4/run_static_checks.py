#!/usr/bin/env python3
"""Run and preserve Round 4 repository checks without overwriting earlier rounds."""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
branch = subprocess.check_output(["git", "branch", "--show-current"], cwd=ROOT, text=True).strip()
if not branch.startswith("experiment/r4-"):
    raise SystemExit(f"Refusing to record checks from unexpected branch: {branch}")
run_name = branch.removeprefix("experiment/r4-")
out = HERE / "runs" / run_name / "static-checks.json"
out.parent.mkdir(parents=True, exist_ok=True)
commands = [
    ("python scripts/validate_repo.py", [sys.executable, "scripts/validate_repo.py"]),
    ("python .agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py --root .", [sys.executable, ".agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py", "--root", "."]),
    ("python -m unittest discover -s tests -v", [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]),
    ("git diff --check", ["git", "diff", "--check"]),
]
results = []
for command_label, command in commands:
    process = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    results.append({
        "command": command_label,
        "exit_code": process.returncode,
        "stdout": process.stdout,
        "stderr": process.stderr,
    })
document = {
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "branch": branch,
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    "results": results,
}
out.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
for result in results:
    print(f"$ {result['command']}\nexit={result['exit_code']}")
    print(result["stdout"], end="")
    print(result["stderr"], end="")
print(f"Saved {out.relative_to(ROOT).as_posix()}")
sys.exit(1 if any(result["exit_code"] for result in results) else 0)
