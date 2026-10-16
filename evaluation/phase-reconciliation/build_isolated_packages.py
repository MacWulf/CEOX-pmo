#!/usr/bin/env python3
"""Build frozen baseline/candidate packages outside the repository root."""
from __future__ import annotations

import hashlib
import io
import json
import shutil
import subprocess
import tarfile
import tempfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
RUN_ID = "phase-reconcile-20261016-1047Z-r1"
BASELINE_SHA = "06c742d078da4fd158533c94eafe5920fe2af5bc"
SKILLS = (
    ".agents/skills/ceox-business-analyst",
    ".agents/skills/ceox-jira-governance",
    ".agents/skills/ceox-ticket-architect",
    ".agents/skills/ceox-ticket-writer",
)
DEST = Path(tempfile.gettempdir()) / RUN_ID
TARGETS = ("baseline-luna-01", "candidate-luna-01", "candidate-luna-02")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def files_under(bundle: Path) -> dict[str, str]:
    result = {}
    for path in sorted(bundle.rglob("*")):
        if path.is_symlink():
            raise SystemExit(f"Symlink is not allowed in isolated bundle: {path}")
        if path.is_file():
            result[path.relative_to(bundle).as_posix()] = sha256(path)
    return result


def safe_extract(raw: bytes, destination: Path) -> None:
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as archive:
        for member in archive.getmembers():
            name = PurePosixPath(member.name)
            if name.is_absolute() or ".." in name.parts or not name.parts or name.parts[0] != ".agents":
                raise SystemExit(f"Unexpected archive member: {member.name}")
            if not (member.isfile() or member.isdir()):
                raise SystemExit(f"Non-regular archive member: {member.name}")
        archive.extractall(destination)


if DEST.exists():
    raise SystemExit(f"Refusing to overwrite existing isolated run directory: {DEST}")
DEST.mkdir(parents=True)

archive = subprocess.run(
    ["git", "archive", "--format=tar", BASELINE_SHA, *SKILLS],
    cwd=ROOT,
    check=True,
    capture_output=True,
)
baseline_root = DEST / "baseline-luna-01"
baseline_root.mkdir()
safe_extract(archive.stdout, baseline_root)

for target in TARGETS[1:]:
    package_root = DEST / target
    package_root.mkdir()
    for rel in SKILLS:
        shutil.copytree(ROOT / rel, package_root / rel)

manifest = {
    "run_id": RUN_ID,
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "repo_root": str(ROOT),
    "baseline_source_sha": BASELINE_SHA,
    "candidate_source": "experiment/portable-phase-reconciliation-20261016 working tree",
    "packages": {},
}
for target in TARGETS:
    package_root = DEST / target
    skills_root = package_root / ".agents" / "skills"
    actual = sorted(p.name for p in skills_root.iterdir() if p.is_dir())
    expected = sorted(Path(s).name for s in SKILLS)
    if actual != expected:
        raise SystemExit(f"Wrong skill set in {target}: {actual}")
    if any(p.name.lower() == "agents.md" for p in package_root.rglob("*")):
        raise SystemExit(f"AGENTS.md included in {target}")
    file_hashes = files_under(package_root)
    manifest["packages"][target] = {
        "absolute_root": str(package_root),
        "skill_names": actual,
        "file_count": len(file_hashes),
        "files_sha256": file_hashes,
    }

(Path(__file__).resolve().parent / "isolation-manifest.json").write_text(
    json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
print(json.dumps({k: {"absolute_root": v["absolute_root"], "skill_names": v["skill_names"], "file_count": v["file_count"]} for k, v in manifest["packages"].items()}, indent=2))
