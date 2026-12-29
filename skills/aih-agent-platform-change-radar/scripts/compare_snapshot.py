"""Compare official structured snapshots, without fetching or scheduling."""
import argparse
from datetime import date
import json
from pathlib import Path
from urllib.parse import urlsplit

def compare(d):
    before, after = d['before'], d['after']
    today = date.fromisoformat(d['as_of']); age = d['max_age_days']
    if type(age) is not int or age < 0: raise ValueError('nonnegative integer max_age_days required')
    if not before.get('product_id') or before['product_id'] != after.get('product_id'):
        raise ValueError('product identity mismatch')
    trusted = before.get('trusted_hosts')
    if not isinstance(trusted, list) or not trusted or after.get('trusted_hosts') != trusted:
        return {'status': 'blocked_identity', 'reason': 'trust list changed or missing', 'scheduled': False}
    issues = []
    for label, snap in (('before', before), ('after', after)):
        url = urlsplit(snap['source_url'])
        if url.scheme != 'https' or url.hostname not in trusted or url.username or url.password:
            return {'status': 'blocked_identity', 'reason': label + ': source outside trusted hosts', 'scheduled': False}
        observed = date.fromisoformat(snap['observed_at'])
        if observed > today: issues.append(label + ': future observation')
        if label == 'after' and (today - observed).days > age: issues.append('after: expired observation')
        if snap.get('source_kind') not in ('official_documentation', 'official_product_page'):
            issues.append(label + ': not official evidence')
        if snap.get('availability') not in ('ga', 'beta', 'waitlist', 'retired', 'unknown'):
            raise ValueError('invalid availability')
        if not isinstance(snap.get('capabilities'), dict): raise ValueError('capabilities must be an object')
    if date.fromisoformat(after['observed_at']) < date.fromisoformat(before['observed_at']):
        issues.append('observation moved backwards')
    changes = []
    if before['availability'] != after['availability']:
        changes.append({'field': 'availability', 'before': before['availability'], 'after': after['availability']})
    for k in sorted(set(before['capabilities']) | set(after['capabilities'])):
        a, b = before['capabilities'].get(k), after['capabilities'].get(k)
        if a != b: changes.append({'field': k, 'before': a, 'after': b})
    if after['availability'] == 'unknown': issues.append('availability unverified')
    status = 'unverified' if issues else ('needs_retest' if changes else 'unchanged')
    return {'status': status, 'changes': changes, 'issues': issues,
            'availability': after['availability'], 'affected_skills': sorted(set(before.get('affected_skills', []) + after.get('affected_skills', []))),
            'live_capability_tested': False, 'scheduled': False}

def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('snapshots', type=Path); a = p.parse_args()
    try: out = compare(json.loads(a.snapshots.read_text()))
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as e:
        print(json.dumps({'valid': False, 'error': str(e)})); return 2
    print(json.dumps({'valid': True, **out}, ensure_ascii=False, indent=2)); return 0
if __name__ == '__main__': raise SystemExit(main())
