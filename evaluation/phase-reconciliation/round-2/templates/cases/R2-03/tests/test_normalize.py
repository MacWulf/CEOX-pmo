import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from normalize import normalize_display_name


class DisplayNameTests(unittest.TestCase):
    def test_trim_and_case(self):
        self.assertEqual(normalize_display_name("  North  "), "north")

    def test_collapse_spaces(self):
        self.assertEqual(normalize_display_name("North   Star"), "north-star")

    def test_non_string_rejected(self):
        with self.assertRaises(TypeError):
            normalize_display_name(None)
