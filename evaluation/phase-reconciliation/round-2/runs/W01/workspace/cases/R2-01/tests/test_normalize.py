import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from normalize import normalize_label


class NormalizeTests(unittest.TestCase):
    def test_lowercase_and_trim(self):
        self.assertEqual(normalize_label("  Hello  "), "hello")

    def test_collapse_whitespace(self):
        self.assertEqual(normalize_label("North\t\nAmerica"), "north-america")

    def test_remove_punctuation(self):
        self.assertEqual(normalize_label("R&D / Tools!"), "rd-tools")

    def test_unicode_compatibility(self):
        self.assertEqual(normalize_label("ＡＢＣ"), "abc")

    def test_non_string_rejected(self):
        with self.assertRaises(TypeError):
            normalize_label(None)
