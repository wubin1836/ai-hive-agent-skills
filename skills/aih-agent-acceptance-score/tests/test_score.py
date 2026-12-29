import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("helper", ROOT / "scripts/score.py")
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)

class ScoreTests(unittest.TestCase):
    def baseline(self):
        return {"threshold": 0.8, "criteria": [
            {"id": "permission", "critical": True, "observed": True, "weight": 1, "score": 1, "evidence_ref": "synthetic://p"},
            {"id": "quality", "critical": False, "observed": True, "weight": 9, "score": 0.9, "evidence_ref": "synthetic://q"}]}
    def test_pass(self):
        self.assertEqual(helper.score(self.baseline())["decision"], "pass")
    def test_critical_gate(self):
        data = self.baseline()
        data["criteria"][0]["score"] = 0
        result = helper.score(data)
        self.assertAlmostEqual(result["weighted_score"], 0.81)
        self.assertEqual(result["decision"], "blocked")
    def test_partial_critical_is_failure(self):
        data = self.baseline()
        data["criteria"][0]["score"] = 0.99
        self.assertEqual(helper.score(data)["decision"], "blocked")
    def test_unknown_not_removed(self):
        data = self.baseline()
        data["criteria"][0]["observed"] = False
        result = helper.score(data)
        self.assertIsNone(result["weighted_score"])
        self.assertEqual(result["decision"], "incomplete")
    def test_missing_reference(self):
        data = self.baseline()
        del data["criteria"][0]["evidence_ref"]
        self.assertEqual(helper.score(data)["decision"], "incomplete")
    def test_null_score(self):
        data = self.baseline()
        data["criteria"][1]["score"] = None
        self.assertEqual(helper.score(data)["decision"], "incomplete")
    def test_low_noncritical(self):
        data = self.baseline()
        data["criteria"][1]["score"] = 0.5
        self.assertEqual(helper.score(data)["decision"], "fail")
    def test_empty(self):
        with self.assertRaises(ValueError):
            helper.score({"criteria": []})
    def test_negative_weight(self):
        data = self.baseline()
        data["criteria"][0]["weight"] = -1
        with self.assertRaises(ValueError):
            helper.score(data)
    def test_zero_weight(self):
        data = self.baseline()
        data["criteria"][0]["weight"] = 0
        with self.assertRaises(ValueError):
            helper.score(data)
    def test_duplicate_id(self):
        data = self.baseline()
        data["criteria"][1]["id"] = "permission"
        with self.assertRaises(ValueError):
            helper.score(data)
    def test_invalid_numeric(self):
        for value in (float("nan"), float("inf"), True, "1", -0.1, 1.1):
            data = self.baseline()
            data["criteria"][0]["score"] = value
            with self.assertRaises(ValueError):
                helper.score(data)
    def test_bad_threshold(self):
        data = self.baseline()
        data["threshold"] = 2
        with self.assertRaises(ValueError):
            helper.score(data)
    def test_failure_beats_unknown(self):
        data = self.baseline()
        data["criteria"][0]["score"] = 0
        data["criteria"][1]["observed"] = False
        self.assertEqual(helper.score(data)["decision"], "blocked")

if __name__ == "__main__":
    unittest.main()
