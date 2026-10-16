#!/usr/bin/env python3
"""Read back Round 4 branch heads and deterministic session evidence from origin."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROUND = "evaluation/phase-reconciliation/round-4"
BRANCHES = {
    "00-control": "experiment/r4-00-control",
    "01-project-roles": "experiment/r4-01-project-roles",
    "02-requirement-authority": "experiment/r4-02-requirement-authority",
    "03-phase-oracle": "experiment/r4-03-phase-oracle",
    "04-connector-preflight": "experiment/r4-04-connector-preflight",
    "05-roles-authority": "experiment/r4-05-roles-authority",
    "06-roles-authority-phase": "experiment/r4-06-roles-authority-phase",
    "07-combined": "experiment/r4-07-combined",
}


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=ROOT, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    return result.stdout.decode("utf-8").strip()


def remote_blob(ref: str, path: str) -> bytes:
    return subprocess.check_output(["git", "cat-file", "blob", f"{ref}:{path}"], cwd=ROOT)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    summary_path = ROOT / ROUND / "runs/07-combined/session-package-summary.json"
    package_summary = json.loads(summary_path.read_text(encoding="utf-8"))
    branch_results: dict[str, dict[str, object]] = {}
    all_verified = True

    for variant, branch in BRANCHES.items():
        local_ref = f"origin/{branch}"
        local_tracking_sha = git("rev-parse", local_ref)
        local_branch_sha = git("rev-parse", f"refs/heads/{branch}")
        remote_line = git("ls-remote", "origin", f"refs/heads/{branch}")
        remote_sha = remote_line.split()[0] if remote_line else ""
        run_dir = f"{ROUND}/runs/{variant}"
        archive_path = f"{run_dir}/worker-sessions.tar.gz"
        index_path = f"{run_dir}/worker-session-index.json"
        archive_sha = sha256(remote_blob(local_ref, archive_path))
        index_sha = sha256(remote_blob(local_ref, index_path))
        expected = package_summary["variants"][variant]
        attr_text = remote_blob(local_ref, f"{ROUND}/.gitattributes").decode("utf-8")
        archive_ok = archive_sha == expected["archive_sha256"]
        index_ok = index_sha == expected["index_sha256"]
        attr_ok = "*.gz -text !eol" in attr_text.splitlines()
        head_ok = remote_sha == local_tracking_sha == local_branch_sha
        verified = head_ok and archive_ok and index_ok and attr_ok
        all_verified &= verified
        branch_results[variant] = {
            "branch": branch,
            "local_branch_sha": local_branch_sha,
            "local_tracking_ref_sha": local_tracking_sha,
            "remote_ls_remote_sha": remote_sha,
            "remote_head_matches_local_and_tracking_refs": head_ok,
            "worker_archive_sha256_from_remote_blob": archive_sha,
            "worker_archive_sha256_from_package_summary": expected["archive_sha256"],
            "worker_archive_matches_deterministic_package": archive_ok,
            "worker_index_sha256_from_remote_blob": index_sha,
            "worker_index_sha256_from_package_summary": expected["index_sha256"],
            "worker_index_matches_deterministic_package": index_ok,
            "round_gzip_binary_attribute_present": attr_ok,
            "verified": verified,
        }

    result = {
        "audit_kind": "remote publication read-back; no behavior test rerun",
        "scope_note": "Branch heads are a snapshot before the commit that stores this report; the final 07 tip is verified again after push and reported separately to avoid self-reference.",
        "remote": "origin",
        "all_eight_branch_heads_and_session_blobs_verified": all_verified,
        "variants": branch_results,
    }
    out = ROOT / ROUND / "branch-publication-audit.json"
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "all_eight_branch_heads_and_session_blobs_verified": all_verified,
        "branch_count": len(branch_results),
        "output": out.relative_to(ROOT).as_posix(),
    }, indent=2))
    return 0 if all_verified else 1


if __name__ == "__main__":
    raise SystemExit(main())
