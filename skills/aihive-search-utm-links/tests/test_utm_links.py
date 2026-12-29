import importlib.util
import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs,urlsplit
spec=importlib.util.spec_from_file_location("utm",Path(__file__).parents[1]/"scripts/utm_links.py")
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def row(url="https://example.invalid/a?x=1#part"):
    return {"url":url,"utm_source":"公众号","utm_medium":"social feed","utm_campaign":"活动&A"}

class UtmTests(unittest.TestCase):
    def test_size_limit(self):
        with self.assertRaises(ValueError):
            m.process_csv(" "*(10*1024*1024+1))
    def test_encode_preserve(self):
        url,_=m.generate(row())
        parts=urlsplit(url)
        self.assertEqual(parts.fragment,"part")
        params=parse_qs(parts.query)
        self.assertEqual(params["x"],["1"])
        self.assertEqual(params["utm_campaign"],["活动&A"])
        self.assertEqual(params["utm_medium"],["social feed"])
    def test_conflict_and_override(self):
        with self.assertRaises(ValueError):
            m.generate(row("https://example.invalid/?utm_source=old"))
        url,conflicts=m.generate(row("https://example.invalid/?UTM_Source=old"),True)
        self.assertTrue(conflicts)
        self.assertEqual(parse_qs(urlsplit(url).query)["utm_source"],["公众号"])
    def test_bad_urls(self):
        for url in ["javascript:alert(1)","https://u:p@example.invalid","https://example.invalid/\nfoo","relative/path"]:
            with self.assertRaises(ValueError):
                m.generate(row(url))
    def test_duplicate_id_and_wrong_columns(self):
        csv="id,url,utm_source,utm_medium,utm_campaign\nsame,https://example.invalid,a,b,c\nsame,https://example.invalid,a,b,c\n"
        self.assertEqual(m.process_csv(csv)["ok_rows"],0)
        with self.assertRaises(ValueError):
            m.process_csv("url\nhttps://example.invalid\n")
    def test_real_files_and_formula(self):
        csv="id,url,utm_source,utm_medium,utm_campaign\n=SUM(1),https://example.invalid,a,b,c\n"
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"out"
            self.assertEqual(m.write_artifacts(csv,out)["ok_rows"],1)
            self.assertIn("'=SUM(1)",(out/"links.csv").read_text())
            self.assertTrue((out/"report.json").is_file())
            with self.assertRaises(FileExistsError):
                m.write_artifacts(csv,out)
    def test_duplicate_unprovided_parameter(self):
        with self.assertRaises(ValueError):
            m.generate(row("https://example.invalid/?utm_term=a&utm_term=b"),True)

if __name__=="__main__":
    unittest.main()
