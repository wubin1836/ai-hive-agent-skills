import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("events",Path(__file__).parents[1]/"scripts/event_audit.py")
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def contract():
    return {"events":{"signup":{"required":{"event_id":"string","timestamp":"datetime","plan":"string"},"enums":{"plan":["free","pro"]}}},"expectations":[{"case_id":"flow1","event":"signup","min":1,"max":1}]}
def row(**updates):
    r={"event":"signup","event_id":"one","case_id":"flow1","timestamp":"2026-09-13T08:00:00Z","plan":"free"}
    r.update(updates)
    return json.dumps(r)

class EventTests(unittest.TestCase):
    def test_deep_or_nonfinite_row(self):
        r=m.audit(contract(),['['*150+'0'+']'*150, row().replace('"free"','1e999')])
        self.assertEqual(r["invalid_rows"],2)
        self.assertTrue(all(i["code"]=="invalid-json" for i in r["issues"]))
    def test_valid_and_output(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"out"
            r=m.write_artifacts(contract(),[row()],out)
            self.assertEqual(r["valid_rows"],1)
            self.assertTrue(r["expectation_results"][0]["passed"])
            self.assertTrue((out/"report.md").is_file())
    def test_duplicate_and_values_redacted(self):
        r=m.audit(contract(),[row(),row(email="real-secret@example.invalid")])
        self.assertIn("duplicate-identity",[x["code"] for x in r["issues"]])
        self.assertIn("unexpected-field",[x["code"] for x in r["issues"]])
        self.assertNotIn("real-secret",json.dumps(r))
        self.assertEqual(r["valid_rows"],1)
    def test_bad_lines_types_timezone(self):
        r=m.audit(contract(),["broken","[]",row(timestamp="2026-09-13T08:00:00",plan=True)])
        self.assertEqual(r["invalid_rows"],3)
        self.assertFalse(r["expectation_results"][0]["passed"])
    def test_bad_contract(self):
        doc=contract()
        doc["events"]["signup"]["required"]["plan"]="unsupported"
        with self.assertRaises(ValueError):
            m.audit(doc,[])
    def test_no_invented_missing(self):
        doc=contract()
        del doc["expectations"]
        self.assertEqual(m.audit(doc,[])["expectation_results"],[])
    def test_finite_number_and_boolean(self):
        self.assertFalse(m.has_type(True,"integer"))
        self.assertFalse(m.has_type(float("nan"),"number"))
        self.assertTrue(m.has_type(10**400,"number"))
        self.assertFalse(m.has_type(True,"number"))
        self.assertTrue(m.has_type(False,"boolean"))

if __name__=="__main__":
    unittest.main()
