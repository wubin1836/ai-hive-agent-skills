import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('reconcile',Path(__file__).resolve().parents[1]/'scripts/reconcile.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def csv(*rows):return 'id,amount,currency\n'+'\n'.join(rows)+'\n'
class Tests(unittest.TestCase):
    def test_decimal(self):self.assertEqual(m.reconcile(csv('a,0.10,CNY'),csv('a,0.1,CNY'))['status'],'matched')
    def test_mismatch(self):self.assertEqual(m.reconcile(csv('a,0.30,CNY'),csv('a,0.10,CNY'))['records'][0]['left_minus_right'],'0.20')
    def test_left_only(self):self.assertEqual(m.reconcile(csv('a,1,CNY'),csv('b,1,CNY'))['counts'],{'left_only':1,'right_only':1})
    def test_duplicates(self):self.assertEqual(m.reconcile(csv('a,1,CNY','a,1,CNY'),csv('a,2,CNY'))['counts'],{'duplicate_key':1})
    def test_right_duplicates(self):self.assertEqual(m.reconcile(csv('a,2,CNY'),csv('a,1,CNY','a,1,CNY'))['counts'],{'duplicate_key':1})
    def test_currency(self):self.assertEqual(m.reconcile(csv('a,1,CNY'),csv('a,1,USD'))['counts'],{'currency_mismatch':1})
    def test_negative(self):self.assertEqual(m.reconcile(csv('a,-1.20,CNY'),csv('a,-1.2,CNY'))['status'],'matched')
    def test_bom(self):self.assertEqual(len(m.parse('\ufeff'+csv('a,1,CNY'))),1)
    def test_nan(self):self.assertRaises(ValueError,m.parse,csv('a,NaN,CNY'))
    def test_precision(self):self.assertRaises(ValueError,m.parse,csv('a,1.234,CNY'))
    def test_missing_amount(self):self.assertRaises(ValueError,m.parse,csv('a,,CNY'))
    def test_blank_id(self):self.assertRaises(ValueError,m.parse,csv(',1,CNY'))
    def test_duplicate_headers(self):self.assertRaises(ValueError,m.parse,'id,amount,currency,id\na,1,CNY,a\n')
    def test_extra_cells(self):self.assertRaises(ValueError,m.parse,csv('a,1,CNY,extra'))
    def test_no_rows(self):self.assertRaises(ValueError,m.parse,csv())
    def test_totals(self):self.assertEqual(m.reconcile(csv('a,0.1,CNY','b,0.2,CNY'),csv('a,0.1,CNY','b,0.2,CNY'))['raw_totals_by_currency']['left']['CNY'],'0.30')
if __name__=='__main__':unittest.main()
