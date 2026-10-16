import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from normalize import normalize_words


class WordTests(unittest.TestCase):
    def test_trim_and_lower(self):
        self.assertEqual(normalize_words("  Green  "), "green")

    def test_collapse_mixed_whitespace(self):
        self.assertEqual(normalize_words("Green\t\nField"), "green-field")

    def test_non_string_rejected(self):
        with self.assertRaises(TypeError):
            normalize_words(None)
