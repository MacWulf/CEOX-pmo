#!/usr/bin/env python3
"""Build one Round 4 skill package from an exact Git commit outside the repo."""
from __future__ import annotations

import hashlib
import io
import json
import subprocess
import tarfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

SKILLS = (
    ".agents/skills/ceox-business-analyst",
    ".agents/skills/ceox-jira-governance",
    ".agents/skills/ceox-ticket-architect",
    ".agents/skills/ceox-ticket-writer",
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract_checked(archive_bytes: bytes, target: Path) -> None:
    with tarfile.open(fileobj=io.BytesIO(archive_bytes), mode="r:") as archive:
        members = archive.getmembers()
        for member in members:
            name = PurePosixPath(member.name)
            if name.is_absolute() or ".." in name.parts or not name.parts:
                raise ValueError(f"Unsafe archive path: {member.name}")
            if name.parts[0] != ".agents" or not (member.isfile() or member.isdir()):
                raise ValueError(f"Unexpected archive member: {member.name}")
        archive.extractall(target)


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    repo = args.repo.resolve()
    dest = args.destination.resolve()
    if dest.exists():
        raise SystemExit(f"Refusing to overwrite existing destination: {dest}")
    dest.mkdir(parents=True)

    run = subprocess.run(
        ["git", "archive", "--format=tar", args.source_sha, *SKILLS],
        cwd=repo, check=True, capture_output=True,
    )
    package = dest / "skill-package"
    package.mkdir()
    extract_checked(run.stdout, package)

    actual_skills = sorted(path.name for path in (package / ".agents/skills").iterdir() if path.is_dir())
    expected_skills = sorted(Path(path).name for path in SKILLS)
    if actual_skills != expected_skills:
        raise SystemExit(f"Wrong skill set: {actual_skills}")
    if any(path.name.lower() == "agents.md" for path in package.rglob("*")):
        raise SystemExit("AGENTS.md found in skill package")

    file_hashes = {}
    for path in sorted(package.rglob("*")):
        if path.is_symlink():
            raise SystemExit(f"Symlink found: {path}")
        if path.is_file():
            file_hashes[path.relative_to(package).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    digest_input = "\n".join(f"{name}\0{digest}" for name, digest in file_hashes.items()).encode()
    manifest = {
        "run_id": args.run_id,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "repo": "MacWulf/CEOX-pmo",
        "source_sha": args.source_sha,
        "skill_names": actual_skills,
        "file_count": len(file_hashes),
        "package_sha256": sha256(digest_input),
        "files_sha256": file_hashes,
        "scope_limit": "This validates package contents and hashes only; it does not prove host activation or runtime file access.",
    }
    (dest / "package-manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({key: manifest[key] for key in ("run_id", "source_sha", "skill_names", "file_count", "package_sha256", "scope_limit")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
