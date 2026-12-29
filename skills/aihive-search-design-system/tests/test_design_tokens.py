import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location("tokens", Path(__file__).parents[1] / "scripts/design_tokens.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class TokenTests(unittest.TestCase):
    def test_font_syntax(self):
        with self.assertRaises(ValueError):
            m.compile_tokens({"tokens":{"font.body":{"type":"fontFamily","value":"'unterminated"}}})
    def test_output_and_alias(self):
        doc = {"tokens": {"color.brand": {"type": "color", "value": "#123456"}, "color.link": {"type": "color", "value": "{color.brand}"}, "space.sm": {"type": "dimension", "value": "8px"}}, "migrations": {"--old-brand": "color.brand"}}
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "result"
            m.write_artifacts(doc, out)
            self.assertIn("--aihive-color-link: #123456", (out / "tokens.css").read_text())
            self.assertEqual(json.loads((out / "tokens.json").read_text())["tokens"]["color.link"]["value"], "#123456")
            self.assertIn("--old-brand", (out / "migration.csv").read_text())
            self.assertIn('lang="zh-CN"', (out / "preview.html").read_text())
            with self.assertRaises(FileExistsError):
                m.write_artifacts(doc, out)
    def test_cycle_and_missing(self):
        for tokens in [{"a":{"type":"color","value":"{b}"},"b":{"type":"color","value":"{a}"}},{"a":{"type":"color","value":"{missing}"}}]:
            with self.assertRaises(ValueError):
                m.compile_tokens({"tokens":tokens})
    def test_collision(self):
        with self.assertRaises(ValueError):
            m.compile_tokens({"tokens":{"a.b":{"type":"number","value":1},"a-b":{"type":"number","value":2}}})
    def test_bad_value_and_type(self):
        for value in ["red;}</style><script>x</script>", "#12345", "url(https://x)", float("nan")]:
            with self.assertRaises(ValueError):
                m.compile_tokens({"tokens":{"brand":{"type":"color","value":value}}})
        with self.assertRaises(ValueError):
            m.compile_tokens({"tokens":{"x":{"type":"number","value":True}}})
    def test_alias_type(self):
        with self.assertRaises(ValueError):
            m.compile_tokens({"tokens":{"x":{"type":"dimension","value":"{y}"},"y":{"type":"color","value":"#fff"}}})

if __name__ == "__main__":
    unittest.main()
