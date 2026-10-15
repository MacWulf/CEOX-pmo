from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from validate_skill_bundle import EXPECTED, validate_bundle


def make_bundle(root: Path) -> None:
    skills = root / ".agents" / "skills"
    for name in EXPECTED:
        folder = skills / name
        (folder / "references").mkdir(parents=True)
        (folder / "references" / "local.md").write_text("Local reference.\n", encoding="utf-8")
        (folder / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: test skill\n---\n\n"
            "[local](references/local.md)\n",
            encoding="utf-8",
        )


class SkillBundleValidatorTests(unittest.TestCase):
    def test_valid_four_skill_bundle_passes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            errors, link_count = validate_bundle(root)
            self.assertEqual(errors, [])
            self.assertEqual(link_count, 4)

    def test_missing_skill_manifest_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            (root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md").unlink()
            errors, _ = validate_bundle(root)
            self.assertTrue(any("Missing skill manifest" in error for error in errors))

    def test_broken_local_link_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(manifest.read_text(encoding="utf-8") + "[missing](missing.md)\n", encoding="utf-8")
            errors, _ = validate_bundle(root)
            self.assertTrue(any("Broken local link" in error for error in errors))

    def test_link_outside_skill_bundle_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            (root / "AGENTS.md").write_text("Outside file.\n", encoding="utf-8")
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8") + "[outside](../../../AGENTS.md)\n",
                encoding="utf-8",
            )
            errors, _ = validate_bundle(root)
            self.assertTrue(any("leaves skill bundle" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
