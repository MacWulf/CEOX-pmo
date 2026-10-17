from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import validate_skill_bundle as validator

EXPECTED = validator.EXPECTED
main = validator.main
validate_bundle = validator.validate_bundle


def audit_bundle(root: Path):
    if hasattr(validator, "audit_bundle"):
        return validator.audit_bundle(root)
    errors, link_count = validator.validate_bundle(root)
    return SimpleNamespace(
        errors=errors,
        link_count=link_count,
        reference_count=0,
        reachable_reference_count=0,
        helper_dependency_count=0,
    )


def make_bundle(root: Path) -> None:
    skills = root / ".agents" / "skills"
    for name in EXPECTED:
        folder = skills / name
        (folder / "references").mkdir(parents=True)
        (folder / "references" / "local.md").write_text(
            "# Local reference\n", encoding="utf-8"
        )
        (folder / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: test skill\n---\n\n"
            "[local](references/local.md)\n",
            encoding="utf-8",
        )


class SkillBundleValidatorTests(unittest.TestCase):
    def test_valid_file_and_anchor_pass(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[anchor](references/local.md#local-reference)\n",
                encoding="utf-8",
            )
            errors, link_count = validate_bundle(root)
            self.assertEqual(errors, [])
            self.assertEqual(link_count, 5)

    def test_missing_anchor_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[missing anchor](references/local.md#not-present)\n",
                encoding="utf-8",
            )
            errors, _ = validate_bundle(root)
            self.assertTrue(any("Missing anchor #not-present" in error for error in errors))

    def test_indirect_reference_is_reachable(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "middle.md").write_text(
                "[leaf](leaf.md#leaf)\n", encoding="utf-8"
            )
            (skill / "references" / "leaf.md").write_text(
                "# Leaf\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[middle](references/middle.md)\n",
                encoding="utf-8",
            )
            audit = audit_bundle(root)
            self.assertEqual(audit.errors, [])
            self.assertEqual(audit.reference_count, 6)
            self.assertEqual(audit.reachable_reference_count, 6)

    def test_orphan_reference_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            orphan = (
                root / ".agents" / "skills" / EXPECTED[0] / "references" / "orphan.md"
            )
            orphan.write_text("Never linked.\n", encoding="utf-8")
            errors, _ = validate_bundle(root)
            self.assertTrue(any("Unreachable reference" in error for error in errors))

    def test_reference_linked_only_in_html_comment_is_orphaned(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "comment-only.md"
            orphan.write_text("# Comment only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<!-- this comment spans lines\n"
                + "[obsolete](references/comment-only.md)\n-->\n",
                encoding="utf-8",
            )
            audit = audit_bundle(root)
            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_html_comment_heading_and_anchor_are_not_targets(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            reference = skill / "references" / "local.md"
            reference.write_text(
                "<!--\n# Hidden heading\n<a id=\"hidden-anchor\"></a>\n-->\n",
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[heading](references/local.md#hidden-heading)\n"
                + "[anchor](references/local.md#hidden-anchor)\n",
                encoding="utf-8",
            )
            errors, _ = validate_bundle(root)
            self.assertTrue(any("Missing anchor #hidden-heading" in error for error in errors))
            self.assertTrue(any("Missing anchor #hidden-anchor" in error for error in errors))

    def test_escaped_html_comment_opener_does_not_hide_a_broken_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n"
                + r"\<!-- [broken](references/missing.md) -->"
                + "\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Broken local link references/missing.md" in error for error in errors))

    def test_escaped_raw_text_opener_does_not_hide_following_comment(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n\\<script <!--\n"
                + "[broken](references/missing-script-comment.md)\n"
                + "-->\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(
                any(
                    "Broken local link references/missing-script-comment.md" in error
                    for error in errors
                )
            )

    def test_escaped_or_unterminated_html_anchor_is_not_a_target(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            reference = skill / "references" / "local.md"
            reference.write_text(
                "\\<a id=\"escaped-anchor\"></a>\n"
                + "<a id=\"unterminated-anchor\"\n",
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[escaped](references/local.md#escaped-anchor)\n"
                + "[unterminated](references/local.md#unterminated-anchor)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Missing anchor #escaped-anchor" in error for error in errors))
            self.assertTrue(
                any("Missing anchor #unterminated-anchor" in error for error in errors)
            )

    def test_anchor_attributes_must_be_exact_attribute_names(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            reference = skill / "references" / "local.md"
            reference.write_text(
                '<div data-id="suffix-fake"></div>\n'
                + '<div title=" id=\'value-fake\'"></div>\n',
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[suffix](references/local.md#suffix-fake)\n"
                + "[value](references/local.md#value-fake)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Missing anchor #suffix-fake" in error for error in errors))
            self.assertTrue(any("Missing anchor #value-fake" in error for error in errors))

    def test_markdown_links_inside_html_attributes_are_not_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "html-attribute-only.md"
            orphan.write_text("# HTML attribute only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + '<span title="[obsolete](references/html-attribute-only.md)">text</span>\n',
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_inline_html_element_does_not_hide_following_broken_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<span>text</span> [broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in errors)
            )

    def test_html_comment_opener_in_attribute_does_not_hide_following_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + '\n<span title="<!--">text</span> '
                + "[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in errors)
            )

    def test_tag_comment_opener_does_not_hide_tilde_fence(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "attribute-fence-only.md"
            orphan.write_text("# Attribute fence only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + '\nText <span title="<!--">x</span>\n'
                + "~~~markdown\n"
                + "[obsolete](references/attribute-fence-only.md)\n"
                + "~~~\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_incomplete_raw_text_opener_does_not_hide_following_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<script\n<!--\n</script>\n"
                + "[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in errors)
            )

    def test_legacy_comment_in_raw_text_does_not_hide_following_fence(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "script-fence-only.md"
            orphan.write_text("# Script fence only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<script>\n<!-- legacy\n</script>\n"
                + "~~~markdown\n"
                + "[obsolete](references/script-fence-only.md)\n"
                + "~~~\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_markdown_links_inside_raw_html_blocks_are_not_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "html-block-only.md"
            orphan.write_text("# HTML block only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<div>\n"
                + "[obsolete](references/html-block-only.md)\n"
                + "</div>\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_markdown_links_after_closing_block_tag_are_not_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "closing-tag-only.md"
            orphan.write_text("# Closing tag only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n</div>\n"
                + "[obsolete](references/closing-tag-only.md)\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_incomplete_raw_text_opener_masks_following_links(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "incomplete-script-only.md"
            orphan.write_text("# Incomplete script only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<script\n"
                + "[obsolete](references/incomplete-script-only.md)\n"
                + "</script>\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_incomplete_raw_text_block_does_not_create_anchors(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "<script\n<div id=\"fake\"></div>\n</script>\n",
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[fake](references/local.md#fake)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Missing anchor #fake" in error for error in errors))

    def test_non_element_html_blocks_do_not_create_anchors(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "<![CDATA[\n<div id=\"cdata-fake\"></div>\n]]>\n"
                "<?target\n<div id=\"processing-fake\"></div>\n?>\n"
                "<!DOCTYPE html\n<div id=\"declaration-fake\"></div>\n>\n",
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[cdata](references/local.md#cdata-fake)\n"
                + "[processing](references/local.md#processing-fake)\n"
                + "[declaration](references/local.md#declaration-fake)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            for anchor in ("cdata-fake", "processing-fake", "declaration-fake"):
                self.assertTrue(
                    any(f"Missing anchor #{anchor}" in error for error in errors)
                )

    def test_incomplete_block_tag_masks_following_links(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "incomplete-div-only.md"
            orphan.write_text("# Incomplete div only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<div\n"
                + "[obsolete](references/incomplete-div-only.md)\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_incomplete_block_tag_with_quoted_greater_than_masks_links(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "quoted-greater-than-only.md"
            orphan.write_text("# Quoted greater than only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<div title=\">\">\n"
                + "[obsolete](references/quoted-greater-than-only.md)\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_incomplete_block_tag_with_attributes_masks_links(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "incomplete-attribute-only.md"
            orphan.write_text("# Incomplete attribute only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + '\n<div title="unterminated\n'
                + "[obsolete](references/incomplete-attribute-only.md)\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_nav_is_a_type_six_html_block(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "nav-only.md"
            orphan.write_text("# Nav only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n<nav>\n"
                + "[obsolete](references/nav-only.md)\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_raw_html_after_thematic_break_is_a_block(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "thematic-html-only.md"
            orphan.write_text("# Thematic HTML only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n***\n<x-foo>\n"
                + "[obsolete](references/thematic-html-only.md)\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_raw_html_block_after_blockquote_boundary_is_a_block(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "quoted-html-only.md"
            orphan.write_text("# Quoted HTML only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n> <x-foo>\n"
                + "> [obsolete](references/quoted-html-only.md)\n"
                + "> </x-foo>\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_raw_html_paragraph_state_resets_at_sibling_list_item(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "sibling-list-html.md"
            orphan.write_text("# Sibling list HTML\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n- Text\n- <x-foo>\n"
                + "  [obsolete](references/sibling-list-html.md)\n\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_markdown_links_inside_raw_html_declaration_blocks_are_not_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            names = ("cdata-only", "processing-only", "declaration-only")
            for name in names:
                (skill / "references" / f"{name}.md").write_text(
                    f"# {name}\n", encoding="utf-8"
                )
            container = skill / "references" / "raw-markup.md"
            container.write_text(
                "<![CDATA[\n"
                "[obsolete](cdata-only.md)\n"
                "]]>\n"
                "<?target\n"
                "[obsolete](processing-only.md)\n"
                "?>\n"
                "<!DOCTYPE html\n"
                "[obsolete](declaration-only.md)\n"
                ">\n",
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[raw markup](references/raw-markup.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertEqual(
                sum("Unreachable reference" in error for error in audit.errors), 3
            )
            self.assertEqual(audit.link_count, 5)

    def test_raw_html_block_inside_wide_ordered_list_item_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            container = skill / "references" / "list-html.md"
            container.write_text(
                "100. item\n\n"
                + "     <div>\n"
                + "     [obsolete](list-html-only.md)\n"
                + "     </div>\n\n",
                encoding="utf-8",
            )
            orphan = skill / "references" / "list-html-only.md"
            orphan.write_text("# List HTML only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[container](references/list-html.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(
                any("Unreachable reference" in error for error in audit.errors)
            )

    def test_standalone_type_seven_html_tag_does_not_interrupt_paragraph(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n<x-foo>\n[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in errors)
            )

    def test_non_one_ordered_marker_does_not_start_raw_html_in_paragraph(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n2. <x-foo>\n"
                + "[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in errors)
            )

    def test_script_blocks_stay_open_across_blanks_and_hide_tag_shaped_text(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            script = skill / "references" / "script.md"
            script.write_text(
                "<script>\n\n"
                + "[obsolete](script-only.md)\n"
                + "const s = '<div id=\"fake\">';\n"
                + "</script>\n",
                encoding="utf-8",
            )
            orphan = skill / "references" / "script-only.md"
            orphan.write_text("# Script only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[script](references/script.md)\n"
                + "[fake](references/script.md#fake)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertTrue(any("Missing anchor #fake" in error for error in audit.errors))

    def test_raw_script_comment_does_not_hide_markdown_after_script(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<script>\n<!--\n</script>\n"
                + "[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in errors)
            )

    def test_link_like_text_inside_title_is_not_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "a(b).md").write_text(
                "# Balanced path\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + '[outer](references/local.md "[nested](references/missing.md)")\n'
                + "[balanced](references/a(b).md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertEqual(audit.errors, [])
            self.assertEqual(audit.link_count, 6)

    def test_indented_list_continuation_keeps_links_visible(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n- item\n\n"
                + "    [broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Broken local link references/missing.md" in error for error in errors))

    def test_heading_link_with_balanced_destination_uses_its_label(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# [Docs](a(b).md)\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[valid](references/local.md#docs)\n"
                + "[invalid](references/local.md#docsmd)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #docs in" in error for error in errors))
            self.assertTrue(any("Missing anchor #docsmd" in error for error in errors))

    def test_frontmatter_links_do_not_make_references_reachable(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "frontmatter-only.md"
            orphan.write_text("# Frontmatter only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            body = manifest.read_text(encoding="utf-8")
            body = body.replace(
                "description: test skill",
                'description: "See [old](references/frontmatter-only.md)"',
            )
            manifest.write_text(body, encoding="utf-8")

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_external_symlinked_package_root_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            package = root / ".agents" / "skills" / EXPECTED[-1]
            external = root / "external-package"
            package.rename(external)
            package.symlink_to(external, target_is_directory=True)

            audit = audit_bundle(root)

            self.assertTrue(
                any("Skill directory leaves bundle" in error for error in audit.errors)
            )

    def test_real_comment_after_inline_code_comment_opener_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "comment-after-code.md"
            orphan.write_text("# Comment target\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n`<!--` <!-- [obsolete](references/comment-after-code.md) -->\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_fence_inside_html_comment_does_not_hide_following_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<!--\n```\n-->\n[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Broken local link references/missing.md" in error for error in errors))

    def test_json_and_python_paths_in_html_comment_are_not_dependencies(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<!-- dependency examples\n"
                + "Run `scripts/missing.py` and `references/missing.json`.\n-->\n",
                encoding="utf-8",
            )
            audit = audit_bundle(root)
            self.assertEqual(audit.errors, [])
            self.assertEqual(audit.helper_dependency_count, 0)

    def test_real_links_outside_html_comments_still_pass(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[real](references/local.md#local-reference)\n"
                + "<!--\n[dead](missing.md#nope)\n`references/missing.json`\n-->\n",
                encoding="utf-8",
            )
            audit = audit_bundle(root)
            self.assertEqual(audit.errors, [])
            self.assertEqual(audit.link_count, 5)
            self.assertEqual(audit.helper_dependency_count, 0)

    def test_links_inside_blockquoted_fences_are_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "quoted-example.md"
            orphan.write_text("# Quoted example\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n> ~~~markdown\n"
                + "> [example](references/quoted-example.md)\n"
                + "> ~~~\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_escaped_link_is_not_a_reference_but_even_escape_parity_is(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "escaped-only.md"
            orphan.write_text("# Escaped only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n"
                + r"\[not a link](references/escaped-only.md)"
                + "\n"
                + r"\\[actual link](references/local.md)"
                + "\n"
                + r"\![escaped marker link](references/missing.md)"
                + "\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in audit.errors)
            )
            self.assertEqual(audit.link_count, 6)

    def test_escaped_backticks_do_not_hide_a_real_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n"
                + r"\`[broken](references/missing.md)\`"
                + "\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Broken local link references/missing.md" in error for error in errors))

    def test_image_target_does_not_make_reference_reachable(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "image-only.md"
            orphan.write_text("# Image only\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "![diagram](references/image-only.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 5)

    def test_backtick_in_fence_info_does_not_hide_following_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n```bad`info\n"
                + "[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Broken local link references/missing.md" in error for error in errors))

    def test_skill_frontmatter_is_not_a_setext_heading(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[metadata](SKILL.md#description-test-skill)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Missing anchor #description-test-skill" in error for error in errors)
            )

    def test_setext_underline_must_share_its_blockquote_depth(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n> ---\n[bogus](SKILL.md#text)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Missing anchor #text" in error for error in errors))

    def test_unquoted_link_after_blockquote_fence_is_still_checked(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n> ```markdown\n"
                + "> quoted code\n"
                + "[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Broken local link references/missing.md" in error for error in errors))

    def test_fenced_code_inside_list_does_not_link_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "list-code.md"
            orphan.write_text("# List code\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n- example\n\n"
                + "    ~~~markdown\n"
                + "    [example](references/list-code.md)\n"
                + "    ~~~\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_five_space_list_padding_keeps_remainder_as_code(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "list-indented-code.md"
            orphan.write_text("# List indented code\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n-     [example](references/list-indented-code.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_list_item_boundary_resets_indented_code_state(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "sibling-list-code.md"
            orphan.write_text("# Sibling list code\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n- Text\n"
                + "-     [example](references/sibling-list-code.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_non_one_ordered_marker_does_not_interrupt_paragraph(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n2.     [broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in errors)
            )

    def test_non_one_ordered_marker_does_not_open_fence_in_paragraph(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n2. ```\n"
                + "   [broken](references/missing.md)\n"
                + "   ```\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Broken local link references/missing.md" in error for error in errors)
            )

    def test_tab_after_list_marker_uses_visual_column_for_fence_continuation(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n-\t~~~\n"
                + "  [broken](references/missing-tab.md)\n"
                + "~~~\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any(
                    "Broken local link references/missing-tab.md" in error
                    for error in errors
                )
            )

    def test_list_item_indentation_separates_offset_from_visual_column(self) -> None:
        marker = validator.LIST_ITEM.match("-\t~~~")

        self.assertIsNotNone(marker)
        indentation = validator._list_item_content_start(marker)

        self.assertEqual(indentation.character_offset, 2)
        self.assertEqual(indentation.visual_column, 4)

    def test_empty_list_marker_does_not_interrupt_open_paragraph(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n- \n"
                + "      [broken](references/missing-empty.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any(
                    "Broken local link references/missing-empty.md" in error
                    for error in errors
                )
            )

    def test_eol_empty_ordered_item_keeps_following_indented_code(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "orphan.md"
            orphan.write_text("# Orphan\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n1. Text\n1.\n"
                + "       [obsolete](references/orphan.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any("Unreachable reference" in error and "orphan.md" in error for error in errors)
            )

    def test_eol_empty_ordered_item_uses_marker_width_plus_one_indent(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n1. Text\n1.\n"
                + "      [broken](references/missing-eol-list-item.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any(
                    "Broken local link references/missing-eol-list-item.md" in error
                    for error in errors
                )
            )

    def test_empty_sibling_list_item_keeps_following_indented_code(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n- Text\n- \n"
                + "      [example](references/local.md#missing)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #missing" in error for error in errors))

    def test_tabbed_list_html_block_uses_visual_column_for_continuation(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n-\t<x-foo>\n"
                + "  [broken](references/missing-html-tab.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any(
                    "Broken local link references/missing-html-tab.md" in error
                    for error in errors
                )
            )

    def test_heading_anchor_list_context_uses_visual_column(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "-\tText\n  ---\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[invalid](references/local.md#text)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Missing anchor #text" in error for error in errors))

    def test_indented_code_directly_after_heading_does_not_link_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "heading-code.md"
            orphan.write_text("# Heading code\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n# Example\n"
                + "    [example](references/heading-code.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_indented_code_directly_after_thematic_break_does_not_link_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "thematic-break-code.md"
            orphan.write_text("# Thematic break code\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n***\n"
                + "    [example](references/thematic-break-code.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_indented_code_directly_after_html_comment_does_not_link_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "comment-code.md"
            orphan.write_text("# Comment code\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n<!-- ended block -->\n"
                + "    [example](references/comment-code.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_heading_slug_preserves_inline_code_text(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# Use `foo` now\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[valid](references/local.md#use-foo-now)\n"
                + "[invalid](references/local.md#use-now)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(
                sum("Missing anchor #use-now" in error for error in errors), 1
            )
            self.assertFalse(any("Missing anchor #use-foo-now" in error for error in errors))

    def test_multiline_setext_heading_uses_all_paragraph_lines(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "First line\nsecond line\n---\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#first-line-second-line)\n"
                + "[incorrect](references/local.md#second-line)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(
                any("Missing anchor #first-line-second-line" in error for error in errors)
            )
            self.assertTrue(any("Missing anchor #second-line" in error for error in errors))

    def test_non_one_ordered_marker_remains_in_setext_heading_text(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "Text\n2. Heading\n   ---\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#text-2-heading)\n"
                + "[incorrect](references/local.md#heading)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(
                any("Missing anchor #text-2-heading" in error for error in errors)
            )
            self.assertTrue(any("Missing anchor #heading" in error for error in errors))

    def test_setext_heading_stops_at_previous_list_item(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "- First\n- Second\n  ---\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#second)\n"
                + "[incorrect](references/local.md#first-second)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #second" in error for error in errors))
            self.assertTrue(any("Missing anchor #first-second" in error for error in errors))

    def test_setext_heading_stops_at_thematic_break(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "Prior\n***\nActual\n---\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#actual)\n"
                + "[incorrect](references/local.md#prior-actual)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #actual" in error for error in errors))
            self.assertTrue(
                any("Missing anchor #prior-actual" in error for error in errors)
            )

    def test_anchor_inside_pre_element_is_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "<pre>\n<a id=\"inside\"></a>\n</pre>\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[anchor](references/local.md#inside)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_link_syntax_inside_heading_code_span_is_literal(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# `[Docs](page.md)`\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#docspagemd)\n"
                + "[incorrect](references/local.md#docs)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #docspagemd" in error for error in errors))
            self.assertTrue(any("Missing anchor #docs" in error for error in errors))

    def test_html_character_reference_in_anchor_is_decoded(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                '<div id="a&amp;b"></div>\n', encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#a%26b)\n"
                + "[incorrect](references/local.md#a%26amp%3Bb)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #a&b" in error for error in errors))
            self.assertTrue(any("Missing anchor #a&amp;b" in error for error in errors))

    def test_html_character_reference_in_link_destination_resolves(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "a&b.md").write_text(
                "# Ampersand\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[ampersand](references/a&amp;b.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_invalid_url_authority_is_reported_without_aborting(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[external](http://[bad)\n"
                + "[broken](references/missing.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Malformed Markdown link target" in error for error in errors))
            self.assertTrue(any("Broken local link references/missing.md" in error for error in errors))

    def test_indented_code_inside_blockquote_does_not_link_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "quoted-code.md"
            orphan.write_text("# Quoted code\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n>     [example](references/quoted-code.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_tab_after_blockquote_marker_preserves_indented_code_columns(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + ">\t  [broken](references/missing-quote-tab.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(
                any("Broken local link references/missing-quote-tab.md" in error for error in errors)
            )

    def test_tab_after_blockquote_marker_does_not_start_false_fence(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + ">\t  ~~~\n"
                + ">  [broken](references/missing-quote-fence.md)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(
                any(
                    "Broken local link references/missing-quote-fence.md" in error
                    for error in errors
                )
            )

    def test_blockquote_boundary_allows_indented_code_after_paragraph(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            orphan = skill / "references" / "quoted-after-paragraph.md"
            orphan.write_text("# Quoted after paragraph\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\nText\n"
                + ">     [example](references/quoted-after-paragraph.md)\n",
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertTrue(any("Unreachable reference" in error for error in audit.errors))
            self.assertEqual(audit.link_count, 4)

    def test_duplicate_headings_use_github_suffix(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# Repeated\n\n# Repeated\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[second](references/local.md#repeated-1)\n",
                encoding="utf-8",
            )
            errors, _ = validate_bundle(root)
            self.assertEqual(errors, [])

    def test_github_heading_punctuation_and_raw_html_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# What's changed?\n\n<a id=\"custom-anchor\"></a>\n",
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[slug](references/local.md#whats-changed)\n"
                + "[html](references/local.md#custom-anchor)\n",
                encoding="utf-8",
            )
            errors, _ = validate_bundle(root)
            self.assertEqual(errors, [])

    def test_self_closing_html_tags_preserve_anchors_and_heading_slugs(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                '# <span/>Visible\n\n<a id="self-close"/>\n',
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[anchor](references/local.md#self-close)\n"
                + "[heading](references/local.md#visible)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_github_heading_slugs_keep_uri_and_email_autolink_text(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# <https://example.com>\n\n# <user@example.com>\n",
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[uri](references/local.md#httpsexamplecom)\n"
                + "[email](references/local.md#userexamplecom)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_heading_slug_distinguishes_entity_text_from_invalid_tag_markup(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# &lt;span&gt;\n\n# <span!>\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[entity text](references/local.md#span)\n"
                + "[invalid tag text](references/local.md#span-1)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_invalid_html_attribute_is_not_anchor_or_removed_from_heading_slug(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                '<div foo! id="fake"></div>\n\n'
                '<span foo! id="fake-visible"></span>\n'
                '# <span foo! id="visible">\n',
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[invalid anchor](references/local.md#fake)\n"
                + "[visible heading text](references/local.md#span-foo-idvisible)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Missing anchor #fake" in error for error in errors))
            self.assertFalse(
                any("Missing anchor #span-foo-idvisible" in error for error in errors)
            )

    def test_colon_is_not_valid_in_html_tag_names(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                '<m:abc id="fake"></m:abc>\n# <m:abc>\n',
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[invalid anchor](references/local.md#fake)\n"
                + "[visible text](references/local.md#mabc)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Missing anchor #fake" in error for error in errors))
            self.assertFalse(any("Missing anchor #mabc" in error for error in errors))

    def test_escaped_raw_text_opener_does_not_hide_html_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                '\\<script\n<a id="real"></a>\n</script>\n', encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[real](references/local.md#real)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #real" in error for error in errors))

    def test_name_anchor_is_only_collected_from_anchor_elements(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                '<div name="fake"></div>\n<a name="real"></a>\n',
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[real](references/local.md#real)\n"
                + "[fake](references/local.md#fake)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #real" in error for error in errors))
            self.assertTrue(any("Missing anchor #fake" in error for error in errors))

    def test_html_anchor_shaped_text_in_indented_code_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "    <div id=\"fake\"></div>\n"
                + '<div id="real"></div>\n',
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[real](references/local.md#real)\n"
                + "[fake](references/local.md#fake)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #real" in error for error in errors))
            self.assertTrue(any("Missing anchor #fake" in error for error in errors))

    def test_incomplete_raw_opener_text_inside_attribute_does_not_hide_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                '<span title="<script >"><a id="real"></a></span>\n',
                encoding="utf-8",
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[real](references/local.md#real)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_github_heading_slug_preserves_boundary_hyphens(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# --help\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[slug](references/local.md#--help)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_heading_slug_preserves_literal_intraword_underscores(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# foo_bar\n\n# _italic_\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[underscore](references/local.md#foo_bar)\n"
                + "[italic](references/local.md#italic)\n"
                + "[invalid](references/local.md#foobar)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #foo_bar in" in error for error in errors))
            self.assertFalse(any("Missing anchor #italic in" in error for error in errors))
            self.assertTrue(any("Missing anchor #foobar in" in error for error in errors))

    def test_single_underscore_emphasis_preserves_inner_underscore(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# _foo_bar_\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#foo_bar)\n"
                + "[incorrect](references/local.md#_foo_bar_)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #foo_bar" in error for error in errors))
            self.assertTrue(any("Missing anchor #_foo_bar_" in error for error in errors))

    def test_heading_slug_removes_double_underscore_emphasis(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "# __Heading__\n\n# __foo_bar__\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#heading)\n"
                + "[incorrect](references/local.md#__heading__)\n"
                + "[underscore](references/local.md#foo_bar)\n"
                + "[incorrect emphasis](references/local.md#__foo_bar__)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #heading" in error for error in errors))
            self.assertTrue(
                any("Missing anchor #__heading__" in error for error in errors)
            )
            self.assertFalse(any("Missing anchor #foo_bar" in error for error in errors))
            self.assertTrue(
                any("Missing anchor #__foo_bar__" in error for error in errors)
            )

    def test_heading_slug_removes_quote_aware_html_tags(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                '# A <span title="x>y">B</span>\n', encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[correct](references/local.md#a-b)\n"
                + "[incorrect](references/local.md#a-yb)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertFalse(any("Missing anchor #a-b" in error for error in errors))
            self.assertTrue(any("Missing anchor #a-yb" in error for error in errors))

    def test_escaped_parentheses_in_link_destination_resolve(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "a(b).md").write_text(
                "# Parentheses\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + r"[paren](references/a\(b\).md)"
                + "\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_multiline_inline_code_heading_is_not_an_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "`\n# Fake\n`\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[fake](references/local.md#fake)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertTrue(any("Missing anchor #fake" in error for error in errors))

    def test_atx_heading_inside_list_item_creates_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "- # Actual heading\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[go](references/local.md#actual-heading)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_atx_heading_on_list_item_continuation_creates_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "local.md").write_text(
                "- item\n    # Actual heading\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[go](references/local.md#actual-heading)\n",
                encoding="utf-8",
            )

            errors, _ = validate_bundle(root)

            self.assertEqual(errors, [])

    def test_percent_encoded_path_and_fragment_resolve(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "references" / "café notes.md").write_text(
                "# Café tea\n", encoding="utf-8"
            )
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + '[encoded](references/caf%C3%A9%20notes.md#caf%C3%A9-tea "title")\n',
                encoding="utf-8",
            )
            errors, _ = validate_bundle(root)
            self.assertEqual(errors, [])

    def test_package_escape_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            (root / "AGENTS.md").write_text("Outside bundle.\n", encoding="utf-8")
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[outside](../../../AGENTS.md)\n",
                encoding="utf-8",
            )
            errors, _ = validate_bundle(root)
            self.assertTrue(any("leaves skill bundle" in error for error in errors))

    def test_link_like_text_inside_fenced_code_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "\n\x60\x60\x60markdown\n[example](missing.md#missing)\n"
                + "\x60\x60\x60\n\n    [indented example](also-missing.md)\n",
                encoding="utf-8",
            )
            errors, link_count = validate_bundle(root)
            self.assertEqual(errors, [])
            self.assertEqual(link_count, 4)

    def test_explicit_json_and_python_dependencies_are_checked(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            skill = root / ".agents" / "skills" / EXPECTED[0]
            (skill / "scripts").mkdir()
            (skill / "scripts" / "helper.py").write_text("pass\n", encoding="utf-8")
            (skill / "references" / "template.json").write_text("{}\n", encoding="utf-8")
            manifest = skill / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[helper](scripts/helper.py)\n"
                + "[template](references/template.json)\n"
                + "Paths: `scripts/helper.py` and `references/template.json`.\n",
                encoding="utf-8",
            )
            audit = audit_bundle(root)
            self.assertEqual(audit.errors, [])
            self.assertEqual(audit.helper_dependency_count, 2)

    def test_html_attribute_code_paths_are_not_dependencies(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + '\n<span title="`scripts/missing.py`">example</span>\n',
                encoding="utf-8",
            )

            audit = audit_bundle(root)

            self.assertEqual(audit.errors, [])
            self.assertEqual(audit.helper_dependency_count, 0)

    def test_missing_explicit_python_dependency_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "Run `scripts/missing.py`.\n",
                encoding="utf-8",
            )
            errors, _ = validate_bundle(root)
            self.assertTrue(any("Missing local JSON/Python dependency" in e for e in errors))

    def test_external_http_links_are_not_fetched_or_checked(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8")
                + "[external](https://example.invalid/missing#nope)\n",
                encoding="utf-8",
            )
            errors, link_count = validate_bundle(root)
            self.assertEqual(errors, [])
            self.assertEqual(link_count, 4)

    def test_structural_pass_does_not_claim_semantic_success(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            output = io.StringIO()
            manifest = root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md"
            manifest.write_text(
                manifest.read_text(encoding="utf-8") + "Behavior result: `NOT VERIFIED`.\n",
                encoding="utf-8",
            )
            with patch.object(sys, "argv", ["validate_skill_bundle.py", "--root", str(root)]):
                with contextlib.redirect_stdout(output):
                    exit_code = main()
            self.assertEqual(exit_code, 0)
            self.assertIn("STRUCTURAL PASS", output.getvalue())
            self.assertIn("Semantic/runtime behavior was not evaluated.", output.getvalue())
            self.assertNotIn("SEMANTIC PASS", output.getvalue())

    def test_missing_skill_manifest_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_bundle(root)
            (root / ".agents" / "skills" / EXPECTED[0] / "SKILL.md").unlink()
            errors, _ = validate_bundle(root)
            self.assertTrue(any("Missing skill manifest" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
