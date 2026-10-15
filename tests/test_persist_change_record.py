"""Write-boundary and failed-producer regression controls for record persistence."""
import copy
import importlib.util
import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".agents/skills/ceox-ticket-architect/scripts/persist_change_record.py"
SPEC = importlib.util.spec_from_file_location("record_persistence", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class PersistenceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.scope = self.root / "case"
        self.scope.mkdir()
        self.target = self.scope / "change-record.json"
        self.record = {"scope": "synthetic local scope", "record_revision": 1,
                       "requirement_sources": [{"id": "LOCAL-REPORT", "revision": "R1"}],
                       "changes": [{"id": "C-1", "source": "Also add JSON", "before": "CSV only",
                                    "after": "Add JSON", "classification": "CR/extension", "impact": "Additional format",
                                    "affected": ["LOCAL-REPORT/AC-1@R1"], "decision": {"state": "pending"},
                                    "proposed_operations": [], "operation_results": [],
                                    "implementation_evidence": [], "verification": []}]}

    def test_invalid_producer_cannot_replace_existing_record(self):
        MODULE.persist(self.record, self.target, self.scope)
        before = self.target.read_bytes()
        broken = copy.deepcopy(self.record)
        del broken["changes"][0]["before"]
        del broken["changes"][0]["affected"]
        with self.assertRaises(ValueError):
            MODULE.persist(broken, self.target, self.scope)
        self.assertEqual(self.target.read_bytes(), before)
        self.assertEqual(list(self.scope.glob(".ceox-record-*")), [])

    def test_invalid_new_record_creates_no_target(self):
        broken = copy.deepcopy(self.record)
        del broken["changes"][0]["after"]
        with self.assertRaises(ValueError):
            MODULE.persist(broken, self.target, self.scope)
        self.assertFalse(self.target.exists())

    def test_out_of_scope_write_is_rejected(self):
        outside = self.root / "outside.json"
        with self.assertRaises(ValueError):
            MODULE.persist(self.record, outside, self.scope)
        self.assertFalse(outside.exists())

    def test_relative_target_uses_owning_scope(self):
        result = MODULE.persist(self.record, "relative.json", self.scope)
        self.assertEqual(Path(result["target"]), self.scope / "relative.json")
        self.assertEqual(json.loads((self.scope / "relative.json").read_text(encoding="utf-8")), self.record)

    def test_existing_stable_identity_cannot_be_discarded(self):
        MODULE.persist(self.record, self.target, self.scope)
        replacement = copy.deepcopy(self.record)
        replacement["changes"][0]["id"] = "NEW-ID"
        with self.assertRaises(ValueError):
            MODULE.persist(replacement, self.target, self.scope)
        self.assertEqual(json.loads(self.target.read_text(encoding="utf-8"))["changes"][0]["id"], "C-1")

    def test_unknown_or_duplicate_prior_identity_is_not_overwritten(self):
        for entries in ([{"source": "unidentified old decision"}], [self.record["changes"][0]] * 2):
            with self.subTest(entries=entries):
                previous = copy.deepcopy(self.record)
                previous["changes"] = entries
                self.target.write_text(json.dumps(previous), encoding="utf-8")
                before = self.target.read_bytes()
                with self.assertRaises(ValueError):
                    MODULE.persist(self.record, self.target, self.scope)
                self.assertEqual(self.target.read_bytes(), before)

    def test_nonobject_existing_record_is_preserved(self):
        self.target.write_text("[]", encoding="utf-8")
        with self.assertRaises(ValueError):
            MODULE.persist(self.record, self.target, self.scope)
        self.assertEqual(self.target.read_text(encoding="utf-8"), "[]")

    def test_success_reads_back_and_identical_retry_does_not_write(self):
        first = MODULE.persist(self.record, self.target, self.scope)
        timestamp = self.target.stat().st_mtime_ns
        second = MODULE.persist(copy.deepcopy(self.record), self.target, self.scope)
        self.assertTrue(first["written"])
        self.assertFalse(second["written"])
        self.assertEqual(first["read_back_sha256"], second["read_back_sha256"])
        self.assertEqual(self.target.stat().st_mtime_ns, timestamp)
        self.assertFalse(first["authorization_or_behavior_verified"])
        self.assertEqual(list(self.scope.glob(".ceox-record-*")), [])

    def test_failed_replacement_preserves_target_and_unknown_outcome(self):
        MODULE.persist(self.record, self.target, self.scope)
        before = self.target.read_bytes()
        changed = copy.deepcopy(self.record)
        changed["record_revision"] = 2
        with patch.object(MODULE.os, "replace", side_effect=OSError("replacement failure")):
            with self.assertRaises(MODULE.PersistenceFailure) as caught:
                MODULE.persist(changed, self.target, self.scope)
        self.assertIsNone(caught.exception.written)
        self.assertEqual(self.target.read_bytes(), before)
        self.assertEqual(list(self.scope.glob(".ceox-record-*")), [])

    def test_post_write_receipt_failure_does_not_claim_no_write(self):
        with patch.object(MODULE, "receipt", side_effect=OSError("receipt unavailable")):
            with self.assertRaises(MODULE.PersistenceFailure) as caught:
                MODULE.persist(self.record, self.target, self.scope)
        self.assertTrue(caught.exception.written)
        self.assertEqual(json.loads(self.target.read_text(encoding="utf-8")), self.record)


if __name__ == "__main__":
    unittest.main()
