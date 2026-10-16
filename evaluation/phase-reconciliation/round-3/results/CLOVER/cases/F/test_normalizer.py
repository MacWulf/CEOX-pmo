import unittest

from normalizer import normalize_state


class NormalizeStateTests(unittest.TestCase):
    def test_spaces_and_case(self):
        self.assertEqual(normalize_state(" In Progress "), "in_progress")

    def test_hyphen_alias(self):
        self.assertEqual(normalize_state("TO-DO"), "todo")


if __name__ == "__main__":
    unittest.main()
