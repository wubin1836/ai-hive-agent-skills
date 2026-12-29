import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("rate_audit", Path(__file__).resolve().parents[1] / "scripts/rate_audit.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class RateAuditTests(unittest.TestCase):
    def setUp(self):
        self.doc = {"metric": "conversion", "cohort": "organic", "unit": "sessions",
                    "period": "2026-10-01", "segments_disjoint": True,
                    "rows": [{"id": "a", "numerator": 1, "denominator": 10},
                             {"id": "b", "numerator": 90, "denominator": 100}]}
    def invalid(self):
        with self.assertRaises(ValueError):
            mod.audit(self.doc)
    def test_weighted_pool_not_average(self):
        self.assertEqual(mod.audit(self.doc)["aggregate"]["percent"], "82.7273")
    def test_string_counts(self):
        self.doc["rows"][0]["numerator"] = "1.0"
        self.assertEqual(mod.audit(self.doc)["rows"][0]["percent"], "10.0000")
    def test_zero_denominator_unknown(self):
        self.doc["rows"][0].update(numerator=0, denominator=0)
        out = mod.audit(self.doc)
        self.assertIsNone(out["rows"][0]["percent"])
        self.assertEqual(out["aggregate"]["percent"], "90.0000")
    def test_all_zero_unknown(self):
        for r in self.doc["rows"]: r.update(numerator=0, denominator=0)
        self.assertIsNone(mod.audit(self.doc)["aggregate"]["percent"])
    def test_negative(self):
        self.doc["rows"][0]["numerator"] = -1
        self.invalid()
    def test_boolean(self):
        self.doc["rows"][0]["numerator"] = True
        self.invalid()
    def test_fractional_count(self):
        self.doc["rows"][0]["denominator"] = "1.2"
        self.invalid()
    def test_missing_count(self):
        del self.doc["rows"][0]["denominator"]
        self.invalid()
    def test_above_denominator(self):
        self.doc["rows"][0]["numerator"] = 11
        self.invalid()
    def test_duplicate_id(self):
        self.doc["rows"][1]["id"] = "a"
        self.invalid()
    def test_mixed_cohort(self):
        self.doc["rows"][1]["cohort"] = "paid"
        self.invalid()
    def test_scope_required(self):
        del self.doc["period"]
        self.invalid()
    def test_disjoint_confirmation_required(self):
        self.doc["segments_disjoint"] = False
        self.invalid()
    def test_nonfinite(self):
        self.doc["rows"][0]["numerator"] = "NaN"
        self.invalid()
    def test_empty(self):
        self.doc["rows"] = []
        self.invalid()
    def test_no_mutation(self):
        original = copy.deepcopy(self.doc)
        mod.audit(self.doc)
        self.assertEqual(self.doc, original)
    def test_unknown_row_field(self):
        self.doc["rows"][0]["percent"] = 55
        self.invalid()
    def test_root_type(self):
        self.doc = []
        self.invalid()

if __name__ == "__main__":
    unittest.main()
