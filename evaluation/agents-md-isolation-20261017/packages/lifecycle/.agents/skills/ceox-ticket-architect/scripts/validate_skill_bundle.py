#!/usr/bin/env python3
"""Validate only the four-skill CEOX package boundary and its local Markdown links."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

EXPECTED = (
    "ceox-business-analyst",
    "ceox-jira-governance",
    "ceox-ticket-architect",
    "ceox-ticket-writer",
)
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def validate_bundle(root: Path) -> tuple[list[str], int]:
    root = root.resolve()
    skill_root = root / ".agents" / "skills"
    package_dirs = tuple(skill_root / name for name in EXPECTED)
    errors: list[str] = []

    if not skill_root.is_dir():
        return ["Missing .agents/skills directory"], 0

    actual_ceox = {
        directory.name for directory in skill_root.glob("ceox-*") if directory.is_dir()
    }
    expected_ceox = set(EXPECTED)
    for unexpected in sorted(actual_ceox - expected_ceox):
        errors.append(f"Unexpected CEOX skill directory: {unexpected}")
    for missing in sorted(expected_ceox - actual_ceox):
        errors.append(f"Missing CEOX skill directory: {missing}")

    for directory in package_dirs:
        manifest = directory / "SKILL.md"
        if not manifest.is_file():
            errors.append(f"Missing skill manifest: {manifest.relative_to(root)}")
            continue
        content = manifest.read_text(encoding="utf-8")
        frontmatter = FRONTMATTER.match(content)
        if not frontmatter:
            errors.append(f"No YAML frontmatter: {manifest.relative_to(root)}")
            continue
        name = re.search(r"(?m)^name:\s*(\S.*?)\s*$", frontmatter.group(1))
        description = re.search(r"(?m)^description:\s*(\S.*?)\s*$", frontmatter.group(1))
        if not name or name.group(1).strip("'\"") != directory.name:
            errors.append(f"Skill name mismatch: {manifest.relative_to(root)}")
        if not description or not description.group(1).strip("'\""):
            errors.append(f"Missing skill description: {manifest.relative_to(root)}")

    link_count = 0
    package_roots = tuple(directory.resolve() for directory in package_dirs)
    for directory in package_dirs:
        if not directory.is_dir():
            continue
        for source in directory.rglob("*.md"):
            body = source.read_text(encoding="utf-8")
            for raw_target in LINK.findall(body):
                target = raw_target.strip().split("#", 1)[0]
                if not target or target.startswith(("https://", "http://", "mailto:", "$")):
                    continue
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc:
                    continue
                link_count += 1
                destination = (source.parent / unquote(parsed.path)).resolve()
                if not any(
                    _is_within(destination, package_root)
                    for package_root in package_roots
                ):
                    errors.append(
                        f"Link leaves skill bundle: {raw_target}: {source.relative_to(root)}"
                    )
                    continue
                if not destination.is_file():
                    errors.append(f"Broken local link {raw_target}: {source.relative_to(root)}")

    return errors, link_count


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
    except ValueError:
        return False
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[4],
        help="repository root containing .agents/skills (defaults to this skill's repository)",
    )
    args = parser.parse_args()
    errors, link_count = validate_bundle(args.root)
    if errors:
        print(f"STRUCTURAL FAIL: {len(errors)} issue(s), {link_count} local link(s) checked")
        for error in errors:
            print(f" - {error}")
        return 1
    print(
        f"STRUCTURAL PASS: {len(EXPECTED)} CEOX skill manifests; "
        f"{link_count} local Markdown link(s) resolve inside the skill bundle"
    )
    print("Semantic/runtime behavior was not evaluated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
