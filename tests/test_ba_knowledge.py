"""Offline regression checks for the BA evidence and question-record CLI."""
import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / ".agents/skills/ceox-business-analyst"
SCRIPT = SKILL / "scripts/knowledge.py"


class BAKnowledgeTests(unittest.TestCase):
    def setUp(self):
        guide = (SKILL / "references/research-preparation.md").read_text(encoding="utf-8")
        self.record = json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S)[1])
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "record.json"

    def run_cli(self, command="validate", *args):
        self.path.write_text(json.dumps(self.record), encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), command, str(self.path), *args],
                              capture_output=True, text=True, check=False)

    def test_documented_sample_and_exact_retrieval(self):
        self.assertEqual(self.run_cli().returncode, 0)
        by_id = self.run_cli("lookup", "--id", "E-1", "--verified-only")
        by_tag = self.run_cli("lookup", "--tag", "retention", "--verified-only")
        self.assertEqual((by_id.returncode, by_tag.returncode), (0, 0))
        self.assertEqual(by_id.stdout, by_tag.stdout)
        self.assertEqual(json.loads(by_id.stdout)[0]["sources"][0]["locator"], "Retention limits")

    def test_update_preserves_previous_facts_and_sort_order(self):
        self.record["evidence"].insert(0, {"id": "E-10", "state": "proposal",
            "scope": self.record["scope"], "claim": "Extend review",
            "source_ids": [], "tags": ["retention"]})
        result = self.run_cli("lookup", "--tag", "retention")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([x["id"] for x in json.loads(result.stdout)], ["E-1", "E-10"])
        result = self.run_cli("lookup", "--id", "E-1", "--id", "E-10", "--verified-only")
        self.assertEqual(result.returncode, 1)
        self.assertIn("not verified", result.stderr)

    def test_conflict_cannot_support_covered_area_or_verified_lookup(self):
        self.record["evidence"][0]["state"] = "conflicted"
        self.assertIn("covered areas need verified evidence", self.run_cli().stderr)
        self.record["coverage"][0]["state"] = "gap"
        self.assertEqual(self.run_cli().returncode, 0)
        result = self.run_cli("lookup", "--id", "E-1", "--verified-only")
        self.assertEqual(result.returncode, 1)
        self.assertIn("not verified", result.stderr)

    def test_verified_evidence_requires_known_source(self):
        for references, failure in (([], "verified evidence needs a source"),
                                    (["S-999"], "unknown source ID")):
            with self.subTest(references=references):
                self.record["evidence"][0]["source_ids"] = references
                result = self.run_cli()
                self.assertEqual(result.returncode, 1)
                self.assertIn(failure, result.stderr)

    def test_questions_advance_from_pending_to_sourced_answer(self):
        self.record["questions"] = [
            {"id": "Q-1", "state": "asked", "text": "Which team?"},
            {"id": "Q-2", "state": "open", "text": "Which region?"},
            {"id": "Q-3", "state": "skipped", "history": [{"reason": "Not essential"}]},
            {"id": "Q-4", "state": "superseded", "history": [{"reason": "Scope changed"}]},
        ]
        self.assertEqual(self.run_cli().returncode, 0)
        self.record["questions"][0].update(state="answered", answer="Support", provenance="User reply, round 2")
        self.record["questions"][1]["state"] = "asked"
        self.assertEqual(self.run_cli().returncode, 0)

    def test_invalid_question_lists_are_rejected(self):
        pending = {"id": "Q-1", "state": "asked"}
        answered = {"id": "Q-2", "state": "answered", "answer": "EU", "provenance": "User reply"}
        for questions, failure in (
            ([pending, dict(answered, id="Q-1")], "Duplicate ID: Q-1"),
            ([pending, dict(pending, id="Q-3")], "Multiple questions awaiting an answer"),
            ([dict(answered, answer=" ")], "non-empty answer"),
            ([dict(answered, provenance=None)], "non-empty provenance"),
            ([dict(pending, state="done")], "unknown question state"),
        ):
            with self.subTest(failure=failure):
                self.record["questions"] = copy.deepcopy(questions)
                for command in [("validate",), ("lookup", "--id", "E-1", "--verified-only")]:
                    result = self.run_cli(*command)
                    self.assertEqual(result.returncode, 1)
                    self.assertIn(failure, result.stderr)


if __name__ == "__main__":
    unittest.main()
