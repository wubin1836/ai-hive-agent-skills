import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("helper", ROOT / "scripts/evaluate.py")
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)

class EvidenceTests(unittest.TestCase):
    def baseline(self):
        return json.loads((ROOT / "examples/evidence-complete.synthetic.json").read_text())
    def test_complete(self):
        self.assertEqual(helper.evaluate(self.baseline())["overall"], "evidence_complete")
    def test_empty_unknown(self):
        self.assertEqual(helper.evaluate({"capabilities": {}})["overall"], "incomplete")
    def test_models_only(self):
        data = self.baseline()
        data["capabilities"] = {"models": data["capabilities"]["models"]}
        self.assertEqual(helper.evaluate(data)["capabilities"]["tools"]["state"], "unknown")
    def test_observed_failure(self):
        data = self.baseline()
        data["capabilities"]["inference"]["http_status"] = 404
        self.assertEqual(helper.evaluate(data)["overall"], "blocked")
    def test_tool_id_mismatch(self):
        data = self.baseline()
        data["capabilities"]["tools"]["details"]["tool_result_call_id"] = "other"
        self.assertEqual(helper.evaluate(data)["overall"], "incomplete")
    def test_stream_no_terminal(self):
        data = self.baseline()
        data["capabilities"]["stream"]["details"]["terminal_event"] = False
        self.assertEqual(helper.evaluate(data)["overall"], "incomplete")
    def test_auth_failure_overrides_pass(self):
        for status in (401, 403):
            data = self.baseline()
            data["capabilities"]["inference"]["http_status"] = status
            self.assertEqual(helper.evaluate(data)["overall"], "blocked")
    def test_rate_limit_is_wait(self):
        data = self.baseline()
        data["capabilities"]["inference"]["http_status"] = 429
        self.assertEqual(helper.evaluate(data)["capabilities"]["inference"]["state"], "wait")
    def test_missing_evidence(self):
        data = self.baseline()
        del data["capabilities"]["models"]["evidence_ref"]
        self.assertEqual(helper.evaluate(data)["overall"], "incomplete")
    def test_not_observed(self):
        data = self.baseline()
        data["capabilities"]["models"]["observed"] = False
        self.assertEqual(helper.evaluate(data)["overall"], "incomplete")
    def test_invalid_boolean_status(self):
        data = self.baseline()
        data["capabilities"]["models"]["http_status"] = True
        with self.assertRaises(ValueError):
            helper.evaluate(data)
    def test_invalid_observed_string(self):
        data = self.baseline()
        data["capabilities"]["models"]["observed"] = "true"
        with self.assertRaises(ValueError):
            helper.evaluate(data)
    def test_invalid_capability(self):
        with self.assertRaises(ValueError):
            helper.evaluate({"capabilities": {"universal": {}}})
    def test_duplicate_json_key(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "input.json"
            p.write_text('{"capabilities": {}, "capabilities": {}}')
            with self.assertRaises(ValueError):
                helper.load_json(p)
    def test_malformed_json(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "input.json"
            p.write_text("{")
            with self.assertRaises(ValueError):
                helper.load_json(p)
    def test_claim_without_details(self):
        data = self.baseline()
        data["capabilities"]["inference"]["details"] = {}
        self.assertEqual(helper.evaluate(data)["overall"], "incomplete")

if __name__ == "__main__":
    unittest.main()
