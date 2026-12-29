#!/usr/bin/env python3
"""Analyze an explicitly saved ECHOT sample locally. No network, no keys."""
import argparse
import json
import math
from pathlib import Path
import statistics
import sys
from collections import Counter, defaultdict

MAX_BYTES = 8 * 1024 * 1024


def valid_number(value):
    return (isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value) and value >= 0)


def metric(rows, key):
    values = [r[key] for r in rows if valid_number(r.get(key))]
    return {'valid_n': len(values), 'missing_or_invalid_n': len(rows)-len(values),
            'missing_or_invalid_ratio': (len(rows)-len(values))/len(rows) if rows else None,
            'median': statistics.median(values) if values else None,
            'min': min(values) if values else None,
            'max': max(values) if values else None}


def analyze(payload, kind='video'):
    if kind not in ('video', 'creators'):
        raise ValueError('unsupported_kind')
    if not isinstance(payload, dict) or not isinstance(payload.get('items'), list):
        raise ValueError('expected_object_with_items_list')
    if 'error' in payload:
        raise ValueError('error_response_is_not_a_sample')
    if 'hasMore' in payload and not isinstance(payload['hasMore'], bool):
        raise ValueError('invalid_hasMore')
    if any(not isinstance(r, dict) for r in payload['items']):
        raise ValueError('all_items_must_be_objects')
    rows, seen, missing_identity, duplicate_n = [], set(), 0, 0
    # Same platform+ID may carry conflicting snapshots: keep the first supplied,
    # count duplicates, never silently add engagements or merge metric maxima.
    for r in payload['items']:
        rid, platform = r.get('id'), r.get('platform')
        known_platform = isinstance(platform, str) and bool(platform.strip())
        known_id = isinstance(rid, (str, int)) and not isinstance(rid, bool) and str(rid) != ''
        if known_id and known_platform:
            key = (platform, str(rid))
            if key in seen:
                duplicate_n += 1
                continue
            seen.add(key)
        else:
            missing_identity += 1
        rows.append(r)
    grouped = defaultdict(list)
    for row in rows:
        p = row.get('platform')
        grouped[p if isinstance(p, str) and p else 'unknown'].append(row)
    result = {'kind': kind, 'input_n': len(payload['items']), 'retained_n': len(rows),
              'duplicate_n': duplicate_n, 'identity_incomplete_n': missing_identity,
              'hasMore': payload.get('hasMore'),
              'scope': 'provided_sample_only',
              'deduplication': 'first_seen_per_platform_id; incomplete identities retained',
              'warnings': ['Not a full-population, sales, ROI, or growth estimate.'],
              'platforms': {}}
    if result['hasMore'] is not False:
        result['warnings'].append('Pagination incomplete or unknown; do not infer total coverage.')
    for platform, subset in sorted(grouped.items()):
        fields = ['likes','comments','shares'] if kind == 'video' else ['followers','video_count','high_count']
        group = {'sample_n': len(subset), 'metrics': {k:metric(subset,k) for k in fields}}
        if kind == 'video':
            # Only a stable ID can support concentration. Names are not identities.
            authors = [str(r['author_id']) for r in subset
                       if isinstance(r.get('author_id'), (str,int))
                       and not isinstance(r.get('author_id'), bool) and str(r['author_id'])]
            counts = Counter(authors)
            group['authors'] = {'known_id_n': len(authors), 'unknown_id_n': len(subset)-len(authors),
                                'distinct_known_ids': len(counts),
                                'top_author_share_within_known': max(counts.values())/len(authors) if authors else None}
        else:
            ratios = []
            for r in subset:
                v,h = r.get('video_count'),r.get('high_count')
                if valid_number(v) and valid_number(h) and v>0 and h<=v:
                    ratios.append({'ratio':h/v})
            group['high_interaction_share_of_collected_videos'] = metric(ratios,'ratio')
            group['high_interaction_share_of_collected_videos']['eligible_accounts_n'] = len(ratios)
            group['high_interaction_share_of_collected_videos']['ineligible_accounts_n'] = len(subset)-len(ratios)
            group['high_interaction_share_of_collected_videos']['scope'] = 'collected_videos_not_all_account_posts'
        result['platforms'][platform] = group
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('--kind',choices=['video','creators'],default='video')
    args=p.parse_args()
    try:
        with args.input.open('rb') as stream:
            raw=stream.read(MAX_BYTES+1)
        if len(raw)>MAX_BYTES: raise ValueError('input_too_large')
        result=analyze(json.loads(raw),args.kind)
        # Only calculated fields are emitted; input text/credentials are not echoed.
        print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))
        return 0
    except (ValueError, OSError, UnicodeError):
        print('{"error":"invalid_local_sample","network_access":false}',file=sys.stderr)
        return 2


if __name__=='__main__':
    sys.exit(main())
