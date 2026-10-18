#!/usr/bin/env python3
"""Validate the portable CEOX skill bundle without parsing Markdown.

This is a packaging check, not a Markdown renderer or a behavioral test.
Required supporting files are declared explicitly rather than discovered
through prose links, HTML anchors or inferred reference graphs.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

EXPECTED = (
    "ceox-business-analyst",
    "ceox-jira-governance",
    "ceox-ticket-architect",
    "ceox-ticket-writer",
)

# Contractual runtime support files, not a generated Markdown link graph.
# Update this inventory deliberately when the shipped skill bundle changes.
REQUIRED_SUPPORT = {
    "ceox-business-analyst": (
        "references/discovery-record.md",
        "references/discovery.md",
        "references/research-preparation.md",
    ),
    "ceox-jira-governance": (
        "references/company-core.md",
        "references/conflict-escalation.md",
        "references/labels-and-fields.md",
        "references/lifecycle-reconciliation.md",
        "references/phase-reconciliation.md",
        "references/project-bootstrap.md",
        "references/project-profile.md",
        "references/workflow-and-transitions.md",
    ),
    "ceox-ticket-architect": (
        "references/change-record-template.json",
        "references/continuous-conformance.md",
        "references/coupled-change-and-ownership.md",
        "references/deliverability-and-sizing.md",
        "references/graph-handoff.md",
        "references/placement-and-links.md",
        "references/pre-implementation-requirement-verification.md",
        "references/readiness-and-revision.md",
        "references/requirements-and-readiness.md",
        "references/skill-bundle-contract.md",
        "references/story-atomicity-and-epic-boundary.md",
        "scripts/persist_change_record.py",
        "scripts/validate_change_record.py",
        "scripts/validate_graph.py",
    ),
    "ceox-ticket-writer": (
        "references/artifact-lifecycle.md",
        "references/design-and-bug-semantics.md",
        "references/execution-reporting.md",
        "references/issue-contracts.md",
        "references/test-case-contract.md",
    ),
}
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)


@dataclass(frozen=True)
class BundleAudit:
    errors: list[str]
    manifest_count: int
    required_support_count: int
    markdown_file_count: int


def _within(path: Path, parent: Path) -> bool:
    return path == parent or parent in path.parents


def audit_bundle(root: Path) -> BundleAudit:
    root = root.resolve()
    skill_root = root / ".agents" / "skills"
    errors: list[str] = []
    manifests = 0
    checked_required = 0
    markdown_files = 0

    if not skill_root.is_dir() or not _within(skill_root.resolve(), root):
        return BundleAudit(["Missing or escaped .agents/skills directory"], 0, 0, 0)

    actual = {item.name for item in skill_root.glob("ceox-*") if item.is_dir()}
    for name in sorted(set(EXPECTED) - actual):
        errors.append(f"Missing CEOX skill directory: {name}")
    for name in sorted(actual - set(EXPECTED)):
        errors.append(f"Unexpected CEOX skill directory: {name}")

    for name in EXPECTED:
        package = skill_root / name
        if not package.is_dir():
            continue
        package_real = package.resolve()
        if not _within(package_real, skill_root.resolve()):
            errors.append(f"Skill directory leaves bundle: {package.relative_to(root)}")
            continue

        required = ("SKILL.md",) + REQUIRED_SUPPORT[name]
        for rel in required:
            target = package / rel
            checked_required += 1
            if not _within(target.resolve(), package_real):
                errors.append(f"Required file leaves skill package: {target.relative_to(root)}")
            elif not target.is_file():
                errors.append(f"Required skill file missing: {target.relative_to(root)}")

        manifest = package / "SKILL.md"
        if manifest.is_file() and _within(manifest.resolve(), package_real):
            try:
                content = manifest.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:
                errors.append(f"Cannot read skill manifest {manifest.relative_to(root)}: {exc}")
            else:
                manifests += 1
                match = FRONTMATTER.match(content)
                if match is None:
                    errors.append(f"No YAML frontmatter: {manifest.relative_to(root)}")
                else:
                    fm = match.group(1)
                    named = re.search(r"(?m)^name:\s*(.*?)\s*$", fm)
                    described = re.search(r"(?m)^description:\s*(.*?)\s*$", fm)
                    if named is None or named.group(1).strip().strip("'\"") != name:
                        errors.append(f"Skill name mismatch: {manifest.relative_to(root)}")
                    if described is None or not described.group(1).strip().strip("'\""):
                        errors.append(f"Missing skill description: {manifest.relative_to(root)}")

        # Check containment and readability, never interpret Markdown content.
        for path in package.rglob("*"):
            if not _within(path.resolve(), package_real):
                errors.append(f"Skill entry leaves package: {path.relative_to(root)}")
                continue
            if path.is_file() and path.suffix.lower() == ".md":
                markdown_files += 1
                try:
                    path.read_text(encoding="utf-8")
                except (OSError, UnicodeError) as exc:
                    errors.append(f"Cannot read Markdown file {path.relative_to(root)}: {exc}")

    return BundleAudit(errors, manifests, checked_required, markdown_files)


def validate_bundle(root: Path) -> tuple[list[str], int]:
    """Preserve the prior caller interface; link count is deliberately zero."""
    return audit_bundle(root).errors, 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[4])
    args = parser.parse_args()
    audit = audit_bundle(args.root)
    if audit.errors:
        print(f"STRUCTURAL FAIL: {len(audit.errors)} issue(s)")
        for error in audit.errors:
            print(f" - {error}")
        return 1
    print(
        f"STRUCTURAL PASS: {audit.manifest_count} manifests, "
        f"{audit.required_support_count} required files, "
        f"{audit.markdown_file_count} readable Markdown files. "
        "Markdown links/anchors and runtime behavior NOT VERIFIED."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
