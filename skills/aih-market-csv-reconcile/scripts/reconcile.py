"""Read-only exact-key reconciliation with Decimal amounts and duplicate isolation."""
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter,defaultdict
from decimal import Decimal
from pathlib import Path

def parse(text):
    reader=csv.DictReader(io.StringIO(text.lstrip('\ufeff')))
    fields=reader.fieldnames or []
    if len(fields)!=len(set(fields)) or not {'id','amount','currency'}<=set(fields):
        raise ValueError('headers')
    rows=[]
    for r in reader:
        if None in r or any(r.get(k) is None for k in ('id','amount','currency')):raise ValueError('row_shape')
        key=r['id'];amt=r['amount'];ccy=r['currency']
        if not key or key!=key.strip():raise ValueError('invalid_id')
        if not re.fullmatch(r'[+-]?\d{1,20}(?:\.\d{1,2})?',amt):raise ValueError('invalid_amount')
        if not re.fullmatch(r'[A-Z]{3}',ccy):raise ValueError('invalid_currency')
        rows.append({'id':key,'amount':amt,'currency':ccy})
    if not rows:raise ValueError('no_rows')
    return rows

def reconcile(left_text,right_text):
    left,right=parse(left_text),parse(right_text)
    maps=[];totals=[]
    for rows in (left,right):
        by_id=defaultdict(list);sums=defaultdict(Decimal)
        for r in rows:
            by_id[r['id']].append(r);sums[r['currency']]+=Decimal(r['amount'])
        maps.append(by_id);totals.append({k:format(v,'.2f') for k,v in sorted(sums.items())})
    results=[]
    for key in sorted(set(maps[0])|set(maps[1])):
        a,b=maps[0].get(key,[]),maps[1].get(key,[])
        if len(a)>1 or len(b)>1:status='duplicate_key'
        elif not a:status='right_only'
        elif not b:status='left_only'
        elif a[0]['currency']!=b[0]['currency']:status='currency_mismatch'
        elif Decimal(a[0]['amount'])!=Decimal(b[0]['amount']):status='amount_mismatch'
        else:status='matched'
        row={'id':key,'status':status,'left':a,'right':b}
        if status in ('matched','amount_mismatch'):
            row['left_minus_right']=format(Decimal(a[0]['amount'])-Decimal(b[0]['amount']),'.2f')
        results.append(row)
    counts=dict(sorted(Counter(r['status'] for r in results).items()))
    return {'status':'matched' if all(r['status']=='matched' for r in results) else 'review_required',
            'counts':counts,'left_rows':len(left),'right_rows':len(right),
            'raw_totals_by_currency':{'left':totals[0],'right':totals[1]},'records':results,
            'limitations':['Totals include all raw rows, including duplicates. No FX conversion, posting or fuzzy matching.']}

def main():
    try:
        if len(sys.argv)!=3:raise ValueError('two_inputs_required')
        a,b=(Path(p).read_bytes() for p in sys.argv[1:])
        result=reconcile(a.decode('utf-8-sig'),b.decode('utf-8-sig'))
        result['input_sha256']={'left':hashlib.sha256(a).hexdigest(),'right':hashlib.sha256(b).hexdigest()}
    except (OSError,UnicodeError,csv.Error,ValueError) as e:
        # Do not print file contents or an uncontrolled exception message.
        result={'status':'invalid','error_type':type(e).__name__}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result['status']=='matched' else (1 if result['status']=='review_required' else 2)

if __name__=='__main__':sys.exit(main())
