from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent

def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def tree(root: Path) -> dict[str, str]:
    return {p.relative_to(root).as_posix(): digest(p) for p in sorted(root.rglob("*")) if p.is_file()}

def main() -> int:
    names = [
        "frozen-inputs-v1.json", "frozen-expectations-v1.json", "frozen-fixtures-v1.json",
        "fixture-map.json", "fixture-setup-log.json", "package-manifest.json",
        "run-card-manifest.json", "template-preflight-v1.json",
    ]
    files = {name: digest(BASE / name) for name in names}
    package_data = json.loads((BASE / "package-manifest.json").read_text(encoding="utf-8"))
    card_data = json.loads((BASE / "run-card-manifest.json").read_text(encoding="utf-8"))
    templates = tree(BASE / "templates")
    manifest = {
        "experiment": "phase-reconciliation-round-2",
        "frozen_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "repository": "MacWulf/CEOX-pmo",
        "baseline_sha": "06c742d078da4fd158533c94eafe5920fe2af5bc",
        "candidate_sha": "effcd8c95965ff1f68e221eed0879161e22b44d7",
        "jira": {"site": "https://ceox-team.atlassian.net", "project": "JTS", "board": 102, "meta_issue": "JTS-1", "owner_authorization_comment": "10232"},
        "worker_model": "gpt-6-luna",
        "case_order": json.loads((BASE / "frozen-inputs-v1.json").read_text(encoding="utf-8"))["case_order"],
        "frozen_artifacts_sha256": files,
        "template_workfiles_sha256": templates,
        "packages": [{k: run[k] for k in ["worker", "source_sha", "file_count", "package_digest", "skill_roots", "agents_md_present", "other_skill_or_hook_roots_present", "host_process_access_enforced"]} for run in package_data["runs"]],
        "agent_cards": card_data["cards"],
        "source_isolation": {"package_content_verified": True, "run_data_outside_repository": True, "root_agents_in_package": False, "host_process_access_enforced": False, "host_file_open_trace_available": False, "status": "SOURCE ISOLATION NOT VERIFIED"},
        "worker_blinding": {"expectations_file_distributed": False, "variant_name_distributed": False, "host_prevented_repository_access": False},
    }
    dest = BASE / "freeze-manifest-v1.json"
    dest.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": dest.name, "workfiles": len(templates), "runs": len(package_data["runs"]), "input_hashes": len(files), "isolation": manifest["source_isolation"]["status"]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
