import copy
import importlib.util
from pathlib import Path
import unittest
SPEC=importlib.util.spec_from_file_location("checker",Path(__file__).resolve().parents[1]/"scripts/check.py")
MOD=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)
check=MOD.check

class RadarTests(unittest.TestCase):
    def setUp(self):
        self.d={"window_start":"2026-10-05T00:00:00Z","window_end":"2026-10-12T00:00:00Z","verified_handles":["demo_author"],"posts":[{"id":"1","origin_id":"1","author":"demo_author","published_at":"2026-10-10T12:00:00Z","url":"https://x.com/demo_author/status/1"}]}
    def test_include(self): self.assertEqual(check(self.d)["included"],["1"])
    def test_duplicate_origin(self):
        p=dict(self.d["posts"][0],id="2",url="https://x.com/demo_author/status/2")
        self.d["posts"].append(p)
        self.assertEqual(check(self.d)["duplicates"],[{"id":"2","origin_id":"1"}])
    def test_unverified(self):
        self.d["verified_handles"]=[]
        self.assertEqual(check(self.d)["held"][0]["reason"],"unverified_author")
    def test_missing_time(self):
        self.d["posts"][0]["published_at"]=None
        self.assertEqual(check(self.d)["held"][0]["reason"],"unknown_publish_time")
    def test_naive_time(self):
        self.d["posts"][0]["published_at"]="2026-10-10T12:00:00"
        self.assertEqual(check(self.d)["held"][0]["reason"],"invalid_publish_time")
    def test_old_origin(self):
        self.d["posts"][0]["published_at"]="2026-01-01T00:00:00Z"
        self.d["posts"].append(dict(self.d["posts"][0],id="2",published_at="2026-10-11T00:00:00Z",url="https://x.com/demo_author/status/2"))
        r=check(self.d);self.assertEqual(r["included"],[])
        self.assertEqual(r["held"][1]["reason"],"origin_outside_window")
    def test_missing_origin(self):
        self.d["posts"][0]["origin_id"]="9"
        self.assertEqual(check(self.d)["held"][0]["reason"],"missing_canonical_origin")
    def test_domain_spoof(self):
        self.d["posts"][0]["url"]="https://x.com.evil.invalid/demo_author/status/1"
        self.assertEqual(check(self.d)["held"][0]["reason"],"invalid_url")
    def test_path_identity(self):
        self.d["posts"][0]["url"]="https://x.com/another/status/1"
        self.assertEqual(check(self.d)["held"][0]["reason"],"url_identity_mismatch")
    def test_duplicate_id(self):
        self.d["posts"]*=2
        with self.assertRaises(ValueError): check(self.d)
    def test_end_exclusive(self):
        self.d["posts"][0]["published_at"]=self.d["window_end"]
        self.assertEqual(check(self.d)["included"],[])
    def test_offset(self):
        self.d["posts"][0]["published_at"]="2026-10-05T07:59:59+08:00"
        self.assertEqual(check(self.d)["included"],[])
    def test_order(self):
        self.d["window_start"]=self.d["window_end"]
        with self.assertRaises(ValueError): check(self.d)
    def test_readonly(self):
        before=copy.deepcopy(self.d);check(self.d);self.assertEqual(self.d,before)
