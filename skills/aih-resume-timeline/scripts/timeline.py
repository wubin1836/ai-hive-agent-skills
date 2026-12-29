"""Read JSON from stdin; report overlapping [start,end) dates, never fraud."""
import datetime as dt
import json
import sys

def analyze(data):
    as_of = dt.date.fromisoformat(data['as_of'])
    items = data['entries']
    seen, valid, errors = set(), [], []
    for item in items:
        ident = item['id']
        if ident in seen: raise ValueError('duplicate id')
        seen.add(ident)
        try:
            start = dt.date.fromisoformat(item['start'])
            end = dt.date.fromisoformat(item['end']) if item.get('end') else as_of
            if end <= start: raise ValueError('end must follow start')
            valid.append((ident,start,end))
        except (ValueError,TypeError,KeyError) as exc:
            errors.append({'id':ident,'error':str(exc)})
    overlaps = []
    for i,(a,s,e) in enumerate(valid):
        for b,t,u in valid[i+1:]:
            left,right = max(s,t),min(e,u)
            if left < right:
                overlaps.append({'ids':[a,b],'start':str(left),'end_exclusive':str(right),'days':(right-left).days,'status':'needs_explanation'})
    return {'overlaps':overlaps,'invalid_entries':errors,'as_of':str(as_of),'convention':'[start,end), date granularity; overlap is not evidence of fraud'}

if __name__ == '__main__':
    try: print(json.dumps(analyze(json.load(sys.stdin)),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'error':str(exc)}));sys.exit(2)
