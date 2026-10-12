#!/usr/bin/env python3
"""Lightweight offline CEOX skill manifest / reference audit (stdlib only)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOT = ROOT / ".agents" / "skills"
EXPECTED = {
    "ceox-business-analyst",
    "ceox-ticket-architect",
    "ceox-ticket-writer",
    "ceox-jira-governance",
}
NEEDED = [
    ROOT / "AGENTS.md",
    ROOT / "README.md",
    ROOT / "docs" / "architecture.md",
    ROOT / "docs" / "decisions.md",
    ROOT / "docs" / "evaluation-plan.md",
    ROOT / "docs" / "local-codex-setup.md",
]
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def main() -> int:
    errors: list[str] = []

    for path in NEEDED:
        if not path.is_file():
            errors.append(f"Required file missing: {path.relative_to(ROOT)}")

    if not SKILL_ROOT.is_dir():
        errors.append("Missing repository-local .agents/skills directory")
        skills = []
    else:
        skills = sorted(SKILL_ROOT.glob("*/SKILL.md"))
    discovered = {p.parent.name for p in skills}
    for missing in sorted(EXPECTED - discovered):
        errors.append(f"Missing skill manifest: {missing}")
    names: dict[str, Path] = {}

    for path in skills:
        content = path.read_text(encoding="utf-8")
        fm = FRONTMATTER.match(content)
        if not fm:
            errors.append(f"No YAML frontmatter: {path.relative_to(ROOT)}")
            continue
        name = re.search(r"(?m)^name:\s*(\S.*?)\s*$", fm.group(1))
        description = re.search(r"(?m)^description:\s*(\S.*?)\s*$", fm.group(1))
        if not name or not description:
            errors.append(f"Missing name/description: {path.relative_to(ROOT)}")
            continue
        skill_name = name.group(1).strip("'\"")
        if skill_name != path.parent.name:
            errors.append(f"Skill name mismatch: {path.relative_to(ROOT)} = {skill_name}")
        if skill_name in names:
            errors.append(f"Duplicate skill name {skill_name}: {path} and {names[skill_name]}")
        names[skill_name] = path

    paths = list(SKILL_ROOT.rglob("*.md")) if SKILL_ROOT.is_dir() else []
    paths.extend(ROOT.joinpath("docs").rglob("*.md"))
    paths.extend([ROOT / "README.md", ROOT / "AGENTS.md"])

    for path in paths:
        if not path.exists():
            continue
        body = path.read_text(encoding="utf-8")
        for raw_target in LINK.findall(body):
            target = raw_target.split("#", 1)[0].strip()
            if not target or target.startswith(("https://", "http://", "mailto:", "$")):
                continue
            if not (path.parent / target).is_file():
                errors.append(f"Broken relative link {raw_target}: {path.relative_to(ROOT)}")

    if errors:
        print(f"FAILED: {len(errors)} repo validation issue(s)")
        for error in errors:
            print(" -", error)
        return 1
    print(f"PASS: {len(skills)} Codex skill manifests, all required docs and local Markdown links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
