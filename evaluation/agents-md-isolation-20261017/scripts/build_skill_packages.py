#!/usr/bin/env python3
"""Build two isolated copies of the four CEOX skills from a fetched Git ref."""

from __future__ import annotations

import argparse
import hashlib
import json
import posixpath
import re
import subprocess
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
EVIDENCE = ROOT / "evaluation" / "agents-md-isolation-20261017"
SKILLS = (
    "ceox-business-analyst",
    "ceox-jira-governance",
    "ceox-ticket-architect",
    "ceox-ticket-writer",
)
AGENTS = ("lifecycle", "scope")
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def git_bytes(ref: str, path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=ROOT)


def git_blob_id(ref: str, path: str) -> str:
    return subprocess.check_output(
        ["git", "rev-parse", f"{ref}:{path}"], cwd=ROOT, text=True
    ).strip()


def skill_path(path: str) -> bool:
    return any(path.startswith(f".agents/skills/{name}/") for name in SKILLS)


def discover_sources(ref: str) -> list[str]:
    pending = [f".agents/skills/{name}/SKILL.md" for name in SKILLS]
    visited: set[str] = set()
    while pending:
        source = pending.pop()
        if source in visited:
            continue
        if not skill_path(source):
            raise ValueError(f"Source escapes the four CEOX skill directories: {source}")
        body = git_bytes(ref, source).decode("utf-8")
        visited.add(source)
        if not source.lower().endswith(".md"):
            continue
        for raw in LINK.findall(body):
            target = raw.strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            relative = unquote(parsed.path)
            resolved = posixpath.normpath(
                str(PurePosixPath(source).parent / relative)
            )
            if not skill_path(resolved):
                raise ValueError(f"Linked source escapes the bundle: {raw} from {source}")
            git_bytes(ref, resolved)
            if resolved.lower().endswith(".md"):
                pending.append(resolved)
            else:
                visited.add(resolved)
    return sorted(visited)


def build(ref: str) -> dict[str, object]:
    commit = subprocess.check_output(
        ["git", "rev-parse", ref], cwd=ROOT, text=True
    ).strip()
    sources = discover_sources(ref)
    files = []
    for source in sources:
        content = git_bytes(ref, source)
        files.append(
            {
                "path": source,
                "blob": git_blob_id(ref, source),
                "sha256": hashlib.sha256(content).hexdigest(),
                "bytes": len(content),
            }
        )
    packages = {}
    for agent in AGENTS:
        package_root = EVIDENCE / "packages" / agent
        for item in files:
            destination = package_root / item["path"]
            destination.parent.mkdir(parents=True, exist_ok=True)
            content = git_bytes(ref, item["path"])
            destination.write_bytes(content)
            if hashlib.sha256(destination.read_bytes()).hexdigest() != item["sha256"]:
                raise RuntimeError(f"Package hash mismatch: {agent}/{item['path']}")
        packages[agent] = len(files)
    manifest = {
        "source_ref": ref,
        "source_commit": commit,
        "package_scope": "four CEOX SKILL.md entrypoints and recursively linked local sources only",
        "files": files,
        "packages": packages,
    }
    (EVIDENCE / "package-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-ref", required=True)
    args = parser.parse_args()
    manifest = build(args.source_ref)
    print(
        json.dumps(
            {
                "source_ref": manifest["source_ref"],
                "source_commit": manifest["source_commit"],
                "linked_file_count": len(manifest["files"]),
                "packages": manifest["packages"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
