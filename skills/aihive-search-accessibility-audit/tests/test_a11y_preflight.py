import importlib.util
import tempfile
import unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location("a11y", Path(__file__).parents[1] / "scripts/a11y_preflight.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def codes(markup):
    return [i["code"] for i in m.audit_html(markup)["issues"]]

class A11yTests(unittest.TestCase):
    def test_depth_and_size_limits(self):
        for markup in ['<div>'*150+'x'+'</div>'*150, ' '*(5*1024*1024+1)]:
            with self.assertRaises(ValueError):
                m.audit_html(markup)
    def test_valid_labels(self):
        page = '<html lang="zh"><title>报名</title><label for="x">姓名</label><input id="x"><button>提交</button></html>'
        self.assertEqual(codes(page), [])
    def test_missing_and_duplicate(self):
        c = codes('<input id="x"><input id="x"><label for="missing">名字</label><img>')
        self.assertIn("form-label", c)
        self.assertEqual(c.count("duplicate-id"), 2)
        self.assertIn("label-target", c)
        self.assertIn("image-alt-missing", c)
    def test_decorative_and_scripts(self):
        c = codes('<html lang="zh"><title>T</title><img alt=""><button><script>name</script></button></html>')
        self.assertIn("image-alt-empty-review", c)
        self.assertIn("interactive-name", c)
    def test_aria_and_hidden(self):
        c = codes('<html lang="zh"><title>T</title><button aria-labelledby="gone"></button><div hidden><input></div></html>')
        self.assertIn("aria-reference", c)
        self.assertNotIn("form-label", c)
    def test_real_files(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "out"
            report = m.write_report('<html lang="zh"><title>T</title></html>', "demo.html", out)
            self.assertTrue((out / "report.json").is_file())
            self.assertIn("WCAG", (out / "report.md").read_text())
            self.assertTrue(report["not_checked"])
            with self.assertRaises(FileExistsError):
                m.write_report("", "demo.html", out)

if __name__ == "__main__":
    unittest.main()
