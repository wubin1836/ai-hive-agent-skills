"""Contact IDs only. Any opt-out/complaint overrides an allowed record."""
import json
import sys

def analyze(data):
    groups = {}
    for row in data['records']:
        ident = row['contact_id']
        if not isinstance(ident,str) or not ident.strip():raise ValueError('non-empty contact_id required')
        groups.setdefault(ident,[]).append(row)
    result = []
    for ident, rows in sorted(groups.items()):
        states = {r.get('state','unknown') for r in rows}
        blocked = states & {'unsubscribed','complaint','blocked'}
        allowed = all(r.get('state')=='subscribed' and r.get('consent_ref') for r in rows)
        result.append({'contact_id':ident,'decision':'suppress' if blocked else ('eligible_for_review' if allowed else 'hold'),
                       'reason':','.join(sorted(blocked)) if blocked else ('documented_consent' if allowed else 'missing_or_conflicting_consent')})
    return {'contacts':result,'sending_performed':False,'eligibility_is_not_send_authorization':True}

if __name__ == '__main__':
    try:print(json.dumps(analyze(json.load(sys.stdin)),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'error':str(exc)}));sys.exit(2)
