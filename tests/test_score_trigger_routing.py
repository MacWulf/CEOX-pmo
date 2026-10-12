"""Observation-integrity checks for the routing scorer; no model/Jira calls."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("routing_score", Path(__file__).resolve().parents[1] / "scripts" / "score_trigger_routing.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ScoreIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.expect = self.root / "expected.json"
        self.write(self.expect, {"cases": [{"id": "C1", "allowed_primary": ["WRITE"]}]})
        for variant in ("baseline", "candidate"):
            for run in (1, 2):
                selection = {"variant": variant, "run": run,
                             "cases": [{"id": "C1", "primary": "WRITE"}]}
                reviewed = {"variant": variant, "run": run,
                            "cases": [{"id": "C1", "final_primary": "WRITE"}]}
                self.write(self.root / f"{variant}-{run}-selection.json", selection)
                self.write(self.root / f"{variant}-{run}-result.json", reviewed)

    def tearDown(self):
        self.tmp.cleanup()

    @staticmethod
    def write(path, data):
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_known_full_name_is_same_role(self):
        path = self.root / "candidate-2-selection.json"
        data = json.loads(path.read_text())
        data["cases"][0]["primary"] = "ceox-ticket-writer"
        self.write(path, data)
        result = MODULE.score(self.root, self.expect)
        self.assertEqual(result["aggregate"]["candidate"]["description_hits"], 2)

    def test_duplicate_case_rejected(self):
        path = self.root / "baseline-1-selection.json"
        data = json.loads(path.read_text())
        data["cases"].append(data["cases"][0].copy())
        self.write(path, data)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            MODULE.score(self.root, self.expect)

    def test_missing_case_rejected(self):
        path = self.root / "candidate-1-selection.json"
        data = json.loads(path.read_text())
        data["cases"] = []
        self.write(path, data)
        with self.assertRaisesRegex(ValueError, "Missing"):
            MODULE.score(self.root, self.expect)

    def test_unknown_role_rejected(self):
        path = self.root / "baseline-2-selection.json"
        data = json.loads(path.read_text())
        data["cases"][0]["primary"] = "made-up-skill"
        self.write(path, data)
        with self.assertRaisesRegex(ValueError, "Unsupported role"):
            MODULE.score(self.root, self.expect)

    def test_wrong_variant_rejected(self):
        path = self.root / "candidate-1-result.json"
        data = json.loads(path.read_text())
        data["variant"] = "baseline"
        self.write(path, data)
        with self.assertRaisesRegex(ValueError, "Wrong reviewed identity"):
            MODULE.score(self.root, self.expect)

    def test_manifest_correction_counted_separately(self):
        path = self.root / "baseline-1-selection.json"
        data = json.loads(path.read_text())
        data["cases"][0]["primary"] = "ARCH"
        self.write(path, data)
        result = MODULE.score(self.root, self.expect)
        self.assertEqual(result["aggregate"]["baseline"]["description_hits"], 1)
        self.assertEqual(result["aggregate"]["baseline"]["manifest_hits"], 2)
        self.assertEqual(result["runs"][0]["manifest_route_changes"], [{"id": "C1", "before": "ARCH", "after": "WRITE"}])


if __name__ == "__main__":
    unittest.main()
