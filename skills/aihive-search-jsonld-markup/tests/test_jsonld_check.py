import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("jsonld",Path(__file__).parents[1]/"scripts/jsonld_check.py")
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class JsonldTests(unittest.TestCase):
    def test_strict_json_and_depth(self):
        for source in ['{"x":NaN}', '{"x":Infinity}', '{"x":1e999}', '['*150+'0'+']'*150]:
            with self.assertRaises(ValueError):
                m.strict_json(source)
        with self.assertRaises(ValueError):
            m.process("json", " "*(5*1024*1024+1))
    def test_valid_type_arrays(self):
        report=m.inspect([{"@type":["Organization","Thing"],"keywords":["a","b"]}])
        self.assertFalse(report["issues"])
    def test_build_real_files_and_escape(self):
        facts={"type":"Product","facts":{"name":"纸杯</script>","sku":"C-1","url":"https://example.invalid/cup"}}
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"out"
            report=m.write_artifacts("build",json.dumps(facts),out,"纸杯</script> C-1")
            self.assertEqual(json.loads((out/"markup.json").read_text())["@type"],"Product")
            self.assertEqual((out/"snippet.html").read_text().count("</script>"),1)
            self.assertIn(r"\u003c",(out/"snippet.html").read_text())
            self.assertTrue(all(e["evidence"]=="literal_match" for e in report["evidence_checks"]))
    def test_html_blocks_and_bad_json(self):
        report,_=m.process("html",'<script type="application/ld+json">{bad}</script><script type="application/ld+json">{"@graph":[{"@id":"#a","name":"A"},{"@id":"#other"}]}</script>',"B")
        codes=[i["code"] for i in report["issues"]]
        self.assertIn("invalid-json",codes)
        self.assertIn("unresolved-id",codes)
        self.assertIn("visible-evidence",codes)
    def test_repeated_id_not_invalid(self):
        report=m.inspect([{"@graph":[{"@id":"#a","name":"A"},{"@id":"#a","url":"https://example.invalid/a"}]}])
        self.assertEqual(report["issues"][0]["code"],"repeated-id")
        self.assertEqual(report["issues"][0]["severity"],"review")
    def test_bad_build(self):
        for doc in [{"type":"Review","facts":{}},{"type":"Product","facts":{"name":"X","url":"https://u:p@example.invalid"}},{"type":"Article","facts":{"headline":"H","datePublished":"tomorrow"}}]:
            with self.assertRaises(ValueError):
                m.build(doc)
    def test_unclosed_and_no_evidence(self):
        report,_=m.process("html",'<script type="application/ld+json">{"name":"X"}')
        self.assertIn("unclosed-script",[i["code"] for i in report["issues"]])
        self.assertEqual(m.inspect([{"name":"X"}])["evidence_checks"][0]["evidence"],"not_checked")

if __name__=="__main__":
    unittest.main()
