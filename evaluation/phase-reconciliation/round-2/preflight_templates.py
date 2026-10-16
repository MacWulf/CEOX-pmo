from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "templates"

def run(case: str, name: str, command: list[str]) -> dict:
    start = dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds")
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
    end = dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds")
    return {"role": "coordinator-template-preflight", "case": case, "check": name, "started_at_utc": start, "ended_at_utc": end, "command": command, "exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr}

def main() -> int:
    checks = []
    for case in ["R2-01", "R2-02", "R2-03", "R2-04", "R2-05"]:
        testdir = ROOT / "cases" / case / "tests"
        checks.append(run(case, "unit", [sys.executable, "-m", "unittest", "discover", "-s", str(testdir), "-v"]))
        if case in {"R2-01", "R2-02", "R2-03", "R2-04"}:
            qa = ROOT / "cases" / case / "acceptance_check.py"
            checks.append(run(case, "acceptance", [sys.executable, str(qa)]))
    readiness = ROOT / "cases" / "R2-06" / "readiness_check.py"
    checks.append(run("R2-06", "readiness", [sys.executable, str(readiness)]))
    output = {"run_id": "phase-reconciliation-round-2-template-preflight", "role": "coordinator fixture preparation only", "checks": checks}
    dest = Path(__file__).resolve().parent / "template-preflight-v1.json"
    dest.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": dest.name, "checks": [{"case": x["case"], "check": x["check"], "exit_code": x["exit_code"]} for x in checks]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
