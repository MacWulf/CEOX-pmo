from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import validate_skill_bundle as validator


def make_bundle(root: Path) -> None:
    base = root / ".agents" / "skills"
    for name in validator.EXPECTED:
        package = base / name
        package.mkdir(parents=True)
        for relative in validator.REQUIRED_SUPPORT[name]:
            file = package / relative
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("# Required support\n" if file.suffix == ".md" else "{}\n", encoding="utf-8")
        (package / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: Valid test skill\n---\n\n# Skill\n",
            encoding="utf-8",
        )


class SkillBundleStructuralTests(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        make_bundle(self.root)

    def skill(self, name: str | None = None) -> Path:
        return self.root / ".agents" / "skills" / (name or validator.EXPECTED[0])

    def test_valid_bundle_passes(self) -> None:
        audit = validator.audit_bundle(self.root)
        self.assertEqual(audit.errors, [])
        self.assertEqual(audit.manifest_count, 4)
        self.assertEqual(audit.required_support_count, sum(len(v) + 1 for v in validator.REQUIRED_SUPPORT.values()))

    def test_missing_bundle_root_fails(self) -> None:
        audit = validator.audit_bundle(self.root / "absent")
        self.assertTrue(any("Missing or escaped" in err for err in audit.errors))

    def test_missing_skill_directory_fails(self) -> None:
        import shutil
        shutil.rmtree(self.skill())
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("Missing CEOX skill directory" in err for err in audit.errors))

    def test_unexpected_skill_directory_fails(self) -> None:
        (self.root / ".agents" / "skills" / "ceox-extra").mkdir()
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("Unexpected CEOX skill directory" in err for err in audit.errors))

    def test_missing_manifest_fails(self) -> None:
        (self.skill() / "SKILL.md").unlink()
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("Required skill file missing" in err for err in audit.errors))

    def test_missing_support_file_fails(self) -> None:
        required = validator.REQUIRED_SUPPORT[validator.EXPECTED[0]][0]
        (self.skill() / required).unlink()
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("Required skill file missing" in err for err in audit.errors))

    def test_missing_frontmatter_fails(self) -> None:
        (self.skill() / "SKILL.md").write_text("# No frontmatter\n", encoding="utf-8")
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("No YAML frontmatter" in err for err in audit.errors))

    def test_wrong_skill_name_fails(self) -> None:
        path = self.skill() / "SKILL.md"
        path.write_text(path.read_text().replace(f"name: {validator.EXPECTED[0]}", "name: other"), encoding="utf-8")
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("Skill name mismatch" in err for err in audit.errors))

    def test_empty_description_fails(self) -> None:
        path = self.skill() / "SKILL.md"
        path.write_text(path.read_text().replace("description: Valid test skill", "description: "), encoding="utf-8")
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("Missing skill description" in err for err in audit.errors))

    def test_invalid_markdown_encoding_fails(self) -> None:
        path = self.skill() / validator.REQUIRED_SUPPORT[validator.EXPECTED[0]][0]
        path.write_bytes(b"\xff")
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("Cannot read Markdown file" in err for err in audit.errors))

    def test_markdown_syntax_is_deliberately_not_validated(self) -> None:
        path = self.skill() / "SKILL.md"
        path.write_text(
            path.read_text()
            + "\n[missing](not-present.md#anchor)\n<a id=\"broken\"/ >\n"
            + "<script/>\n# &copy\n",
            encoding="utf-8",
        )
        audit = validator.audit_bundle(self.root)
        self.assertEqual(audit.errors, [])

    def test_symlink_escape_is_rejected(self) -> None:
        outside = self.root / "outside.md"
        outside.write_text("# Outside\n", encoding="utf-8")
        path = self.skill() / validator.REQUIRED_SUPPORT[validator.EXPECTED[0]][0]
        path.unlink()
        try:
            path.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("Symlinks unavailable")
        audit = validator.audit_bundle(self.root)
        self.assertTrue(any("leaves skill package" in err for err in audit.errors))

    def test_validate_bundle_preserves_legacy_result_shape(self) -> None:
        errors, links = validator.validate_bundle(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(links, 0)

    def test_cli_reports_structural_only(self) -> None:
        captured = io.StringIO()
        with patch.object(sys, "argv", ["validator", "--root", str(self.root)]):
            with contextlib.redirect_stdout(captured):
                result = validator.main()
        self.assertEqual(result, 0)
        self.assertIn("STRUCTURAL PASS", captured.getvalue())
        self.assertIn("runtime behavior NOT VERIFIED", captured.getvalue())


if __name__ == "__main__":
    unittest.main()
