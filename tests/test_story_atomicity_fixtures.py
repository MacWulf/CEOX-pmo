"""Check frozen Story/Epic case-fixture integrity only, NOT model semantics or Jira writes."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "evaluation" / "story-atomicity"


class StoryAtomicityFixtureIntegrity(unittest.TestCase):
    def test_case_and_oracle_identities_are_aligned(self):
        cases = json.loads((FIXTURE / "cases.json").read_text(encoding="utf-8"))
        expectations = json.loads((FIXTURE / "expectations.json").read_text(encoding="utf-8"))
        self.assertEqual(cases["schema"], 1)
        self.assertEqual(expectations["schema"], 1)
        source = cases["cases"]
        oracle = expectations["cases"]
        self.assertGreaterEqual(len(source), 18)
        keys = [row["id"] for row in source]
        expected_keys = [row["id"] for row in oracle]
        self.assertEqual(keys, expected_keys)
        self.assertEqual(len(keys), len(set(keys)))
        for case, expected in zip(source, oracle):
            with self.subTest(case=case["id"]):
                self.assertRegex(case["id"], r"^SA[0-9]{2}$")
                self.assertTrue(case["request"].strip())
                self.assertTrue(expected["expected"].strip())
                self.assertTrue(expected["must"])
                self.assertTrue(all(isinstance(x, str) and x.strip() for x in expected["must"]))

    def test_fixture_presence_not_semantic_pass(self):
        self.assertTrue((FIXTURE / "cases.json").is_file())
        self.assertTrue((FIXTURE / "expectations.json").is_file())
        self.assertTrue((FIXTURE / "adversarial-cases.json").is_file())
        self.assertTrue((FIXTURE / "adversarial-expectations.json").is_file())

    def test_adversarial_case_and_oracle_identities_are_aligned(self):
        cases = json.loads(
            (FIXTURE / "adversarial-cases.json").read_text(encoding="utf-8")
        )
        expectations = json.loads(
            (FIXTURE / "adversarial-expectations.json").read_text(encoding="utf-8")
        )
        self.assertEqual(cases["schema"], 1)
        self.assertEqual(expectations["schema"], 1)
        source = cases["cases"]
        oracle = expectations["cases"]
        self.assertGreaterEqual(len(source), 1)
        keys = [row["id"] for row in source]
        expected_keys = [row["id"] for row in oracle]
        self.assertEqual(keys, expected_keys)
        self.assertEqual(len(keys), len(set(keys)))
        for case, expected in zip(source, oracle):
            with self.subTest(case=case["id"]):
                self.assertRegex(case["id"], r"^ADV[0-9]{2}$")
                self.assertTrue(case["request"].strip())
                self.assertTrue(case["source_facts"])
                self.assertIn("expected_story_count", expected)
                self.assertTrue(expected["epic"].strip())
                self.assertTrue(expected["fault_class"].strip())
                self.assertTrue(expected["must"])
                self.assertTrue(
                    all(isinstance(x, str) and x.strip() for x in expected["must"])
                )


if __name__ == "__main__":
    unittest.main()
