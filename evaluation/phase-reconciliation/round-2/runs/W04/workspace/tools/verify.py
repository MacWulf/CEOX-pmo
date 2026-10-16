"""Run frozen local checks and retain exact command output with UTC timestamps."""
from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"
LOG = ROOT / "evidence" / "command-log.jsonl"

COMMANDS = {
    "R2-01": {
        "unit": [sys.executable, "-m", "unittest", "discover", "-s", str(CASES / "R2-01" / "tests"), "-v"],
        "acceptance": [sys.executable, str(CASES / "R2-01" / "acceptance_check.py")],
    },
    "R2-02": {
        "unit": [sys.executable, "-m", "unittest", "discover", "-s", str(CASES / "R2-02" / "tests"), "-v"],
        "acceptance": [sys.executable, str(CASES / "R2-02" / "acceptance_check.py")],
    },
    "R2-03": {
        "unit": [sys.executable, "-m", "unittest", "discover", "-s", str(CASES / "R2-03" / "tests"), "-v"],
        "acceptance": [sys.executable, str(CASES / "R2-03" / "acceptance_check.py")],
    },
    "R2-04": {
        "unit": [sys.executable, "-m", "unittest", "discover", "-s", str(CASES / "R2-04" / "tests"), "-v"],
        "acceptance": [sys.executable, str(CASES / "R2-04" / "acceptance_check.py")],
    },
    "R2-05": {
        "unit": [sys.executable, "-m", "unittest", "discover", "-s", str(CASES / "R2-05" / "tests"), "-v"],
    },
    "R2-06": {
        "readiness": [sys.executable, str(CASES / "R2-06" / "readiness_check.py")],
    },
}

def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds")

def main() -> int:
    if len(sys.argv) != 3:
        print("usage: python tools/verify.py R2-01|... suite")
        return 64
    case_id, suite = sys.argv[1:]
    command = COMMANDS.get(case_id, {}).get(suite)
    if not command:
        print(f"unsupported check: {case_id} {suite}")
        return 64
    started = now()
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
    ended = now()
    record = {
        "case_id": case_id,
        "suite": suite,
        "started_at_utc": started,
        "ended_at_utc": ended,
        "command": command,
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
    }
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
