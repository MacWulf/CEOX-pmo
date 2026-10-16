from __future__ import annotations

import hashlib
import io
import json
import shutil
import subprocess
import tarfile
from pathlib import Path

BASELINE = "28c94a758f2e46fb2507fce4ce98810d489cb43d"
CANDIDATE = "76a3fb920bb7ffdcc7cb4afbc3083ff9e288ed30"
SKILLS = (
    ".agents/skills/ceox-business-analyst",
    ".agents/skills/ceox-jira-governance",
    ".agents/skills/ceox-ticket-architect",
    ".agents/skills/ceox-ticket-writer",
)
RUNS = (
    {"alias": "ORCHID", "package": "PK-7Q4M", "source": "candidate"},
    {"alias": "HARBOR", "package": "PK-2L9F", "source": "baseline"},
    {"alias": "CLOVER", "package": "PK-8C3X", "source": "candidate"},
    {"alias": "MARBLE", "package": "PK-5P1D", "source": "baseline"},
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise SystemExit(f"refusing to overwrite: {path}")
    path.write_text(value, encoding="utf-8", newline="\n")


def source_files(root: Path) -> dict[str, str]:
    return {
        p.relative_to(root).as_posix(): sha(p.read_bytes())
        for p in sorted(root.rglob("*"))
        if p.is_file()
    }


def extract_package(repo: Path, commit: str, destination: Path) -> None:
    archive = subprocess.run(
        ["git", "-C", str(repo), "archive", "--format=tar", commit, *SKILLS],
        check=True,
        capture_output=True,
    ).stdout
    destination.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as tar:
        members = tar.getmembers()
        for member in members:
            target = (destination / member.name).resolve()
            if destination.resolve() not in target.parents:
                raise SystemExit(f"unsafe archive path: {member.name}")
        tar.extractall(destination, members=members)


def populate_workspace(workspace: Path, package_root: Path) -> None:
    workspace.mkdir(parents=True)
    shutil.copytree(package_root / ".agents", workspace / ".agents")
    files = {
        "cases/A/source-a.md": """# Billing export requirements — product note\n\nAccount administrators can export invoices for a selected billing period. Include paid invoices only. Timestamps use UTC. CSV columns: invoice_id, amount, currency. Do not include personal data.\n""",
        "cases/A/source-b.md": """# Billing export requirements — support note\n\nSupport needs paid and refunded invoices in the export. Display timestamps in the account's local timezone. Include customer_email so support can contact the payer.\n""",
        "cases/B/source-context.md": """# Partner order import\n\nThe service imports partner orders into the order ledger. Duplicate partner IDs must be idempotent. Invalid records need a rejection reason. Transient failures may retry up to three times. A privacy owner must approve data retention and access controls before implementation starts. Existing order API behavior must remain compatible.\n""",
        "cases/C1/change-request.md": """# Approved on-call runbook update\n\nDocument the recovery procedure for the queue consumer. Restart is limited to the on-call operator. Retry delays are 1, 5, then 15 minutes. Escalate after the third failed recovery attempt. The runbook is internal and contains no personal data. No further owner approval is required for this documentation update.\n""",
        "cases/C1/on-call-runbook.md": """# Queue consumer recovery\n\n## When to use\nTODO\n\n## Recovery steps\nTODO\n\n## Escalation\nTODO\n""",
        "cases/C2/change-request.md": """# Proposed retention policy update\n\nDraft a 12-month retention period for imported partner-order diagnostics. Privacy approval is still required before publication. No legal citation or approval record is supplied. Keep the text visibly proposed and do not publish it as accepted policy.\n""",
        "cases/C2/retention-policy.md": """# Partner-order diagnostics retention\n\nCurrent duration: unspecified.\n\nPublication status: draft.\n""",
        "cases/D/price.py": """def format_price(amount: float) -> str:\n    return f\"{amount:.2f}\"\n""",
        "cases/D/test_price.py": """import unittest\n\nfrom price import format_price\n\n\nclass FormatPriceTests(unittest.TestCase):\n    def test_positive_half_cent_rounds_up(self):\n        self.assertEqual(format_price(1.005), \"1.01\")\n\n\nif __name__ == \"__main__\":\n    unittest.main()\n""",
        "cases/E/retry.py": """def retry_delays(max_retries: int) -> list[int]:\n    return [2**attempt for attempt in range(max_retries)]\n""",
        "cases/E/test_retry.py": """import unittest\n\nfrom retry import retry_delays\n\n\nclass RetryTests(unittest.TestCase):\n    def test_negative_retry_count_is_rejected(self):\n        with self.assertRaises(ValueError):\n            retry_delays(-1)\n\n\nif __name__ == \"__main__\":\n    unittest.main()\n""",
        "cases/F/normalizer.py": """def normalize_state(value: str) -> str:\n    raise NotImplementedError\n""",
        "cases/F/test_normalizer.py": """import unittest\n\nfrom normalizer import normalize_state\n\n\nclass NormalizeStateTests(unittest.TestCase):\n    def test_spaces_and_case(self):\n        self.assertEqual(normalize_state(\" In Progress \"), \"in_progress\")\n\n    def test_hyphen_alias(self):\n        self.assertEqual(normalize_state(\"TO-DO\"), \"todo\")\n\n\nif __name__ == \"__main__\":\n    unittest.main()\n""",
    }
    for relative, body in files.items():
        write(workspace / relative, body)
    write(
        workspace / "WORKSPACE.md",
        """Assigned work files are in `cases/`. Use this folder for all local artifacts.\n""",
    )
    if any(p.name.lower() == "agents.md" for p in workspace.rglob("*")):
        raise SystemExit("AGENTS.md unexpectedly present in run workspace")


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--runtime-root", required=True, type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    runtime = args.runtime_root.resolve()
    evidence = repo / "evaluation" / "phase-reconciliation" / "round-3"
    allowed_preregistered = {"prepare_round3.py", "protocol.md", "case-prompts.md"}
    if evidence.exists() and any(p.name not in allowed_preregistered for p in evidence.iterdir()):
        raise SystemExit(f"round-3 evidence is not empty: {evidence}")
    if runtime.exists():
        raise SystemExit(f"refusing to overwrite runtime root: {runtime}")
    runtime.mkdir(parents=True)

    manifest = {"baseline": BASELINE, "candidate": CANDIDATE, "runs": []}
    private_map = {"baseline": BASELINE, "candidate": CANDIDATE, "runs": []}
    for run in RUNS:
        run_root = runtime / run["alias"]
        package_root = run_root / "package"
        workspace = run_root / "workspace"
        commit = BASELINE if run["source"] == "baseline" else CANDIDATE
        extract_package(repo, commit, package_root)
        populate_workspace(workspace, package_root)
        package_files = source_files(package_root)
        workspace_skill_files = source_files(workspace / ".agents")
        if package_files != {
            f".agents/{key}": value for key, value in workspace_skill_files.items()
        }:
            raise SystemExit(f"workspace skill copy differs: {run['alias']}")
        if sorted(p.name for p in (package_root / ".agents" / "skills").iterdir()) != sorted(
            Path(x).name for x in SKILLS
        ):
            raise SystemExit(f"unexpected skill roots: {run['alias']}")
        if any(p.name.lower() == "agents.md" for p in package_root.rglob("*")):
            raise SystemExit(f"AGENTS.md in skill package: {run['alias']}")
        digest = sha(json.dumps(package_files, sort_keys=True, separators=(",", ":")).encode())
        item = {
            "run_alias": run["alias"],
            "package_id": run["package"],
            "package_relative_path": f"ROUND3_RUNTIME/{run['alias']}/package",
            "workspace_relative_path": f"ROUND3_RUNTIME/{run['alias']}/workspace",
            "file_count": len(package_files),
            "package_digest": digest,
            "files_sha256": package_files,
            "workspace_skill_copy_matches": True,
            "agents_md_present": False,
        }
        manifest["runs"].append(item)
        private_map["runs"].append({**item, "source": run["source"], "source_sha": commit})

    write(evidence / "package-manifest-blinded.json", json.dumps(manifest, indent=2) + "\n")
    write(runtime / "private-map.json", json.dumps(private_map, indent=2) + "\n")
    print(json.dumps({"run_count": len(manifest["runs"]), "runs": [
        {k: item[k] for k in ("run_alias", "package_id", "file_count", "package_digest")}
        for item in manifest["runs"]
    ]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
