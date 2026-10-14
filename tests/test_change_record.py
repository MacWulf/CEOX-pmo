"""Meaningful corrupt-record controls for retained decisions and operation evidence."""
import copy
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".agents/skills/ceox-ticket-architect/scripts/validate_change_record.py"
SPEC = importlib.util.spec_from_file_location("change_record", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ChangeRecordIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.record = {"scope": "synthetic offline scope", "record_revision": 1,
                       "requirement_sources": [{"id": "LOCAL-REPORT", "revision": "R1"}],
                       "changes": [{"id": "C-1", "source": "Add JSON export", "before": "CSV only",
                                    "after": "Additional JSON output", "classification": "CR/extension",
                                    "impact": "MISSING: output contract needs owner clarification",
                                    "affected": ["LOCAL-REPORT/AC-1@R1"], "decision": {"state": "pending"},
                                    "proposed_operations": [], "operation_results": [],
                                    "implementation_evidence": [], "verification": []}]}

    def test_pending_with_explicit_unknown_is_complete_not_approved(self):
        self.assertEqual(MODULE.validate(self.record), [])
        self.assertEqual(self.record["changes"][0]["decision"]["state"], "pending")

    def test_observed_missing_impact_is_rejected(self):
        del self.record["changes"][0]["impact"]
        self.assertTrue(MODULE.validate(self.record))

    def test_duplicate_change_identity_is_rejected(self):
        self.record["changes"].append(copy.deepcopy(self.record["changes"][0]))
        self.assertTrue(MODULE.validate(self.record))

    def test_approval_without_provenance_is_rejected(self):
        self.record["changes"][0]["decision"] = {"state": "approved", "approved_content": "JSON names array"}
        self.assertTrue(MODULE.validate(self.record))

    def test_claimed_operation_without_receipt_is_rejected(self):
        self.record["changes"][0]["operation_results"] = [{"operation": "local write", "state": "verified"}]
        self.assertTrue(MODULE.validate(self.record))

    def test_blank_provenance_cannot_support_approval(self):
        self.record["changes"][0]["decision"] = {"state": "approved", "approved_content": "JSON names", "provenance": "   "}
        self.assertTrue(MODULE.validate(self.record))

    def test_null_execution_facts_are_not_explicit_not_run(self):
        self.record["changes"][0]["implementation_evidence"] = None
        self.record["changes"][0]["verification"] = None
        self.assertTrue(MODULE.validate(self.record))

    def test_empty_ac_and_revision_reference_is_rejected(self):
        self.record["changes"][0]["affected"] = ["x/@"]
        self.assertTrue(MODULE.validate(self.record))

    def test_receipt_without_an_operation_is_rejected(self):
        self.record["changes"][0]["operation_results"] = [{"evidence": "x"}]
        self.assertTrue(MODULE.validate(self.record))

    def test_non_text_source_or_classification_is_rejected(self):
        for field, value in (("source", 12), ("classification", False), ("classification", ["CR"])):
            with self.subTest(field=field, value=value):
                record = copy.deepcopy(self.record)
                record["changes"][0][field] = value
                self.assertTrue(MODULE.validate(record))

    def test_unlabelled_scalar_expectation_or_impact_is_rejected(self):
        for field, value in (("before", False), ("after", 7), ("impact", True)):
            with self.subTest(field=field):
                record = copy.deepcopy(self.record)
                record["changes"][0][field] = value
                self.assertTrue(MODULE.validate(record))

    def test_numeric_provenance_cannot_support_approval(self):
        self.record["changes"][0]["decision"] = {"state": "approved", "approved_content": "JSON names", "provenance": 12}
        self.assertTrue(MODULE.validate(self.record))

    def test_unlabelled_approval_content_is_rejected(self):
        self.record["changes"][0]["decision"] = {"state": "approved", "approved_content": True, "provenance": "fixture owner turn"}
        self.assertTrue(MODULE.validate(self.record))


if __name__ == "__main__":
    unittest.main()
