import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("timeline_audit", Path(__file__).resolve().parents[1] / "scripts/timeline_audit.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class TimelineAuditTests(unittest.TestCase):
    def setUp(self):
        self.doc = {"mode": "gapless_speed1", "sources": [{"id": "src", "duration": 20}],
                    "clips": [{"id": "one", "source": "src", "in": 1, "out": 4, "start": 0},
                              {"id": "two", "source": "src", "in": 10, "out": 12, "start": 3}]}
    def invalid(self):
        with self.assertRaises(ValueError):
            mod.audit(self.doc)
    def test_trimmed_duration(self):
        self.assertEqual(mod.audit(self.doc)["duration_seconds"], "5")
    def test_decimal_seconds(self):
        self.doc["clips"][0]["out"] = "4.1"
        self.doc["clips"][1]["start"] = "3.1"
        self.assertEqual(mod.audit(self.doc)["duration_seconds"], "5.1")
    def test_gap(self):
        self.doc["clips"][1]["start"] = 4
        self.invalid()
    def test_overlap(self):
        self.doc["clips"][1]["start"] = 2
        self.invalid()
    def test_unknown_source(self):
        self.doc["clips"][0]["source"] = "missing"
        self.invalid()
    def test_out_of_bounds(self):
        self.doc["clips"][1]["out"] = 21
        self.invalid()
    def test_reversed_range(self):
        self.doc["clips"][1]["out"] = 9
        self.invalid()
    def test_empty_range(self):
        self.doc["clips"][1]["out"] = 10
        self.invalid()
    def test_negative(self):
        self.doc["clips"][0]["in"] = -1
        self.invalid()
    def test_nonfinite(self):
        self.doc["sources"][0]["duration"] = "Infinity"
        self.invalid()
    def test_duplicate_clip(self):
        self.doc["clips"][1]["id"] = "one"
        self.invalid()
    def test_duplicate_source(self):
        self.doc["sources"].append({"id": "src", "duration": 10})
        self.invalid()
    def test_speed_ramp_rejected(self):
        self.doc["clips"][0]["speed"] = 2
        self.invalid()
    def test_missing_mode(self):
        del self.doc["mode"]
        self.invalid()
    def test_empty(self):
        self.doc["clips"] = []
        self.invalid()
    def test_no_mutation(self):
        original = copy.deepcopy(self.doc)
        mod.audit(self.doc)
        self.assertEqual(self.doc, original)
    def test_transition_field_not_ignored(self):
        self.doc["clips"][0]["transition"] = "dissolve"
        self.invalid()
    def test_boolean_time(self):
        self.doc["clips"][0]["in"] = True
        self.invalid()

if __name__ == "__main__":
    unittest.main()
