from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path

BASELINE = "06c742d078da4fd158533c94eafe5920fe2af5bc"
CANDIDATE = "effcd8c95965ff1f68e221eed0879161e22b44d7"
SKILL_ROOTS = [
    ".agents/skills/ceox-business-analyst",
    ".agents/skills/ceox-jira-governance",
    ".agents/skills/ceox-ticket-architect",
    ".agents/skills/ceox-ticket-writer",
]
RUNS = [
    {"worker": "W01", "agent": "lifecycle_round2_worker_01", "source": "baseline", "sha": BASELINE},
    {"worker": "W02", "agent": "lifecycle_round2_worker_02", "source": "candidate", "sha": CANDIDATE},
    {"worker": "W03", "agent": "lifecycle_round2_worker_03", "source": "baseline", "sha": BASELINE},
    {"worker": "W04", "agent": "lifecycle_round2_worker_04", "source": "candidate", "sha": CANDIDATE},
]

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, type=Path)
    ap.add_argument("--external-root", required=True, type=Path)
    args = ap.parse_args()
    repo = args.repo.resolve()
    external_root = args.external_root.resolve()
    templates = Path(__file__).resolve().parent / "templates"
    if external_root == repo or repo in external_root.parents:
        raise SystemExit("external-root must be outside the repository")
    if external_root.exists():
        raise SystemExit(f"refusing to overwrite existing external root: {external_root}")
    external_root.mkdir(parents=True)

    manifest = {
        "experiment": "phase-reconciliation-round-2",
        "repo": "MacWulf/CEOX-pmo",
        "baseline_sha": BASELINE,
        "candidate_sha": CANDIDATE,
        "external_root_ref": f"OS-local-temp/{external_root.name}",
        "runs": [],
    }
    private_manifest = {**manifest, "external_root": str(external_root), "runs": []}
    for run in RUNS:
        run_root = external_root / run["worker"]
        skills_root = run_root / "skill-package"
        workspace = run_root / "workspace"
        skills_root.mkdir(parents=True)
        workspace.mkdir(parents=True)
        archive = subprocess.run(
            ["git", "-C", str(repo), "archive", "--format=tar", run["sha"], *SKILL_ROOTS],
            check=True,
            capture_output=True,
        ).stdout
        with tarfile.open(fileobj=__import__("io").BytesIO(archive), mode="r:") as tar:
            members = tar.getmembers()
            for member in members:
                target = (skills_root / member.name).resolve()
                if skills_root.resolve() not in target.parents and target != skills_root.resolve():
                    raise SystemExit(f"unsafe archive member: {member.name}")
            tar.extractall(skills_root, members=members)
        shutil.copytree(templates, workspace, dirs_exist_ok=True)
        files = {}
        for p in sorted(skills_root.rglob("*")):
            if p.is_file():
                rel = p.relative_to(skills_root).as_posix()
                files[rel] = sha256(p.read_bytes())
        digest = sha256(json.dumps(files, sort_keys=True, separators=(",", ":")).encode())
        top = sorted(p.name for p in skills_root.iterdir())
        root_names = sorted(p.name for p in (skills_root / ".agents" / "skills").iterdir())
        if top != [".agents"]:
            raise SystemExit(f"unexpected package top-level: {top}")
        if root_names != sorted(Path(x).name for x in SKILL_ROOTS):
            raise SystemExit(f"unexpected skill roots: {root_names}")
        if any(p.name.lower() == "agents.md" for p in skills_root.rglob("*")):
            raise SystemExit("AGENTS.md found in isolated package")
        if any(part.lower() in {"hooks", "evaluations", "round-2"} for p in skills_root.rglob("*") for part in p.parts):
            raise SystemExit("forbidden runtime/evaluation content found in package")
        item = {
            "worker": run["worker"],
            "agent_name": run["agent"],
            "variant_private": run["source"],
            "source_sha": run["sha"],
            "package_relative_path": f"{run['worker']}/skill-package",
            "workspace_relative_path": f"{run['worker']}/workspace",
            "file_count": len(files),
            "package_digest": digest,
            "files_sha256": files,
            "top_level": top,
            "skill_roots": root_names,
            "agents_md_present": False,
            "other_skill_or_hook_roots_present": False,
            "host_process_access_enforced": False,
        }
        manifest["runs"].append(item)
        private_manifest["runs"].append({
            **item,
            "package_path": str(skills_root),
            "workspace_path": str(workspace),
        })
    (repo / "evaluation/phase-reconciliation/round-2/package-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    (external_root / "runtime-manifest.private.json").write_text(
        json.dumps(private_manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"external_root": str(external_root), "runs": [{k: r[k] for k in ("worker", "source_sha", "package_digest", "file_count", "package_path", "workspace_path", "agents_md_present")} for r in private_manifest["runs"]]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
