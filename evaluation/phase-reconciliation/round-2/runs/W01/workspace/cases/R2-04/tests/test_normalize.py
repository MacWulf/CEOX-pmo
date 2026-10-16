import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from normalize import normalize_key


class CacheKeyTests(unittest.TestCase):
    def test_trim_and_lower(self):
        self.assertEqual(normalize_key("  A-Key "), "a-key")

    def test_collapse_whitespace(self):
        self.assertEqual(normalize_key("Cache\t  Key"), "cache-key")

    def test_non_string_rejected(self):
        with self.assertRaises(TypeError):
            normalize_key(7)
