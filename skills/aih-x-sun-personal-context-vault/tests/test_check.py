import copy
import importlib.util
from pathlib import Path
import unittest
SPEC=importlib.util.spec_from_file_location("checker",Path(__file__).resolve().parents[1]/"scripts/check.py")
MOD=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)
check=MOD.check

class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.d={"as_of":"2026-10-12","records":[{"id":"M1","statement":"我偏好中文","kind":"preference","source_id":"U1","sensitivity":"ordinary","consent":"approved","expires_at":"2026-12-31","revoked":False}]}
    def test_include(self): self.assertEqual(check(self.d)["include"],["M1"])
    def test_revoked(self):
        self.d["records"][0]["revoked"]=True
        self.assertEqual(check(self.d)["exclude"],["M1"])
    def test_expired(self):
        self.d["records"][0]["expires_at"]="2026-10-11"
        self.assertEqual(check(self.d)["exclude"],["M1"])
    def test_expiry_today(self):
        self.d["records"][0]["expires_at"]="2026-10-12"
        self.assertEqual(check(self.d)["include"],["M1"])
    def test_missing_source(self):
        self.d["records"][0]["source_id"]=None
        self.assertEqual(check(self.d)["hold"],["M1"])
    def test_public_not_consent(self):
        self.d["records"][0]["consent"]="public"
        self.assertEqual(check(self.d)["hold"],["M1"])
    def test_private(self):
        self.d["records"][0]["sensitivity"]="private"
        self.assertEqual(check(self.d)["hold"],["M1"])
    def test_secret(self):
        self.d["records"][0]["sensitivity"]="secret"
        self.assertEqual(check(self.d)["exclude"],["M1"])
    def test_inference(self):
        self.d["records"][0]["kind"]="inference"
        self.assertEqual(check(self.d)["hold"],["M1"])
    def test_missing_expiry(self):
        self.d["records"][0]["expires_at"]=None
        self.assertEqual(check(self.d)["hold"],["M1"])
    def test_duplicate(self):
        self.d["records"]*=2
        with self.assertRaises(ValueError): check(self.d)
    def test_bad_boolean(self):
        self.d["records"][0]["revoked"]="false"
        with self.assertRaises(ValueError): check(self.d)
    def test_bad_date(self):
        self.d["as_of"]="yesterday"
        with self.assertRaises(ValueError): check(self.d)
    def test_readonly(self):
        before=copy.deepcopy(self.d);check(self.d)
        self.assertEqual(self.d,before)
