import copy
import importlib.util
from pathlib import Path
import unittest
SPEC=importlib.util.spec_from_file_location("checker",Path(__file__).resolve().parents[1]/"scripts/check.py")
MOD=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)
check=MOD.check

class BlindTests(unittest.TestCase):
    def setUp(self):
        self.d={"pairs":[{"id":"T1","a":{"score":70,"seconds":100},"b":{"score":80,"seconds":80}},{"id":"T2","a":{"score":90,"seconds":60},"b":{"score":85,"seconds":75}},{"id":"T3","a":{"score":75,"seconds":90},"b":None}]}
    def test_mean(self):
        r=check(self.d);self.assertEqual(r["mean_score_delta_B_minus_A"],2.5)
        self.assertEqual(r["mean_time_saved_seconds_A_minus_B"],2.5)
    def test_counts(self):
        r=check(self.d);self.assertEqual((r["wins"],r["losses"],r["ties"]),(1,1,0))
    def test_missing(self): self.assertEqual(check(self.d)["excluded"],[{"id":"T3","reason":"missing_arm"}])
    def test_empty(self):
        self.assertIsNone(check({"pairs":[]})["mean_score_delta_B_minus_A"])
    def test_failure_retained(self):
        self.d["pairs"][0]["b"]["score"]=0
        self.assertEqual(check(self.d)["n"],2)
        self.assertEqual(check(self.d)["losses"],2)
    def test_bool(self):
        self.d["pairs"][0]["a"]["score"]=True
        with self.assertRaises(ValueError): check(self.d)
    def test_nan(self):
        self.d["pairs"][0]["a"]["score"]=float("nan")
        with self.assertRaises(ValueError): check(self.d)
    def test_infinite(self):
        self.d["pairs"][0]["a"]["seconds"]=float("inf")
        with self.assertRaises(ValueError): check(self.d)
    def test_range(self):
        self.d["pairs"][0]["a"]["score"]=101
        with self.assertRaises(ValueError): check(self.d)
    def test_negative_time(self):
        self.d["pairs"][0]["a"]["seconds"]=-1
        with self.assertRaises(ValueError): check(self.d)
    def test_duplicate(self):
        self.d["pairs"].append(self.d["pairs"][0])
        with self.assertRaises(ValueError): check(self.d)
    def test_readonly(self):
        before=copy.deepcopy(self.d);check(self.d);self.assertEqual(self.d,before)
