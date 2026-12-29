import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('flow',Path(__file__).resolve().parents[1]/'scripts/validate_flow.py')
flow=importlib.util.module_from_spec(spec);spec.loader.exec_module(flow)
def q(key,*edges):return {'id':key,'next':list(edges)}
def run(*qs,start='a'):return flow.validate({'start':start,'questions':list(qs)})
def codes(r):return {e['code'] for e in r['errors']}
class Tests(unittest.TestCase):
    def test_single(self):self.assertEqual(run(q('a','END'))['status'],'structurally_valid')
    def test_branch(self):self.assertEqual(run(q('a','b','END'),q('b','END'))['reachable_count'],2)
    def test_diamond(self):self.assertEqual(run(q('a','b','c'),q('b','d'),q('c','d'),q('d','END'))['errors'],[])
    def test_missing(self):self.assertIn('missing_target',codes(run(q('a','b'))))
    def test_self_cycle(self):self.assertIn('cycle',codes(run(q('a','a'))))
    def test_cycle_with_exit(self):self.assertIn('cycle',codes(run(q('a','b','END'),q('b','a'))))
    def test_unreachable(self):self.assertIn('unreachable',codes(run(q('a','END'),q('b','END'))))
    def test_duplicate_id(self):self.assertIn('duplicate_id',codes(run(q('a','END'),q('a','END'))))
    def test_duplicate_edge(self):self.assertIn('duplicate_edge',codes(run(q('a','END','END'))))
    def test_invalid_start(self):self.assertIn('invalid_start',codes(run(q('a','END'),start='z')))
    def test_terminal_reserved(self):self.assertIn('invalid_id',codes(run(q('END','END'))))
    def test_empty_next(self):self.assertIn('invalid_next',codes(run(q('a'))))
    def test_wrong_shape(self):self.assertEqual(codes(flow.validate([])),{'schema'})
    def test_no_questions(self):self.assertEqual(codes(run()),{'question_count'})
    def test_unicode(self):self.assertEqual(run(q('会员','END'),start='会员')['errors'],[])
    def test_limit(self):self.assertEqual(codes(run(*(q(str(i),'END') for i in range(501)),start='0')),{'question_count'})
if __name__=='__main__':unittest.main()
