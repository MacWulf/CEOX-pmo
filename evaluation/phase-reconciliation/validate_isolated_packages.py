#!/usr/bin/env python3
"""Validate the isolated baseline/candidate skill bundles and preserve results."""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
manifest = json.loads((HERE / "isolation-manifest.json").read_text(encoding="utf-8"))
results = []
for package in manifest["packages"].values():
    root = Path(package["absolute_root"])
    validator = root / ".agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py"
    run = subprocess.run(
        [sys.executable, str(validator), "--root", str(root)],
        cwd=root,
        text=True,
        capture_output=True,
        check=False,
    )
    results.append({
        "root": str(root),
        "exit_code": run.returncode,
        "stdout": run.stdout,
        "stderr": run.stderr,
        "top_level": sorted(path.name for path in root.iterdir()),
        "agents_md_present": any(p.name.lower() == "agents.md" for p in root.rglob("*")),
    })

document = {
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "packages": results,
    "limitations": [
        "This proves package contents and internal links only; it does not prove host-agent instruction loading or file-open traces."
    ],
}
(HERE / "isolated-package-validation.json").write_text(
    json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
for item in results:
    print(f"{item['root']} exit={item['exit_code']} AGENTS.md={item['agents_md_present']} top={item['top_level']}")
    print(item["stdout"], end="")
    print(item["stderr"], end="")
sys.exit(1 if any(item["exit_code"] for item in results) else 0)
