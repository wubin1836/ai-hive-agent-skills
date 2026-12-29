import copy
import importlib.util
import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('snapshot',ROOT/'scripts/compare_snapshot.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class SnapshotTests(unittest.TestCase):
    def setUp(self): self.d=json.loads((ROOT/'examples/request.json').read_text())
    def result(self): return m.compare(self.d)
    def test_ga_to_waitlist_regression(self):
        r=self.result(); self.assertEqual(r['status'],'needs_retest'); self.assertEqual(r['availability'],'waitlist')
        self.assertFalse(r['scheduled'])
    def test_runtime_change_visible(self):
        self.assertTrue(any(x['field']=='execution' for x in self.result()['changes']))
    def test_typo_domain_blocked(self):
        self.d['after']['source_url']='https://examp1e.com/docs'; self.assertEqual(self.result()['status'],'blocked_identity')
    def test_untrusted_subdomain(self):
        self.d['after']['source_url']='https://example.com.attacker.invalid/docs'
        self.assertEqual(self.result()['status'],'blocked_identity')
    def test_allowlist_change_blocked(self):
        self.d['after']['trusted_hosts']=['new.example.com']
        self.assertEqual(self.result()['status'],'blocked_identity')
    def test_stale_is_unverified(self):
        self.d['as_of']='2026-12-12'; self.assertEqual(self.result()['status'],'unverified')
    def test_news_not_primary(self):
        self.d['after']['source_kind']='third_party'; self.assertEqual(self.result()['status'],'unverified')
    def test_future_snapshot(self):
        self.d['after']['observed_at']='2027-01-01'; self.assertEqual(self.result()['status'],'unverified')
    def test_no_change(self):
        self.d['after']=copy.deepcopy(self.d['before']); self.assertEqual(self.result()['status'],'unchanged')
    def test_unknown_is_not_retired(self):
        self.d['after']['availability']='unknown'
        r=self.result(); self.assertEqual(r['status'],'unverified'); self.assertEqual(r['availability'],'unknown')
