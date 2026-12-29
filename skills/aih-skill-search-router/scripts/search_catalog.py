# -*- coding: utf-8 -*-
"""Offline retrieval over explicit task mappings. No network or execution."""
import argparse
import json
import re
import unicodedata
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=16384)
def _normalize_text(value):
    text = unicodedata.normalize('NFKC', value).casefold()
    return ''.join(c for c in text if c.isalnum())


def normalize(value):
    return _normalize_text(str(value))


@lru_cache(maxsize=8192)
def _name_pattern(alias):
    return re.compile(r'(?<![a-z0-9])' + re.escape(alias) + r'(?![a-z0-9])')


def contains_name(query, alias):
    q, a = normalize(query), normalize(alias)
    if not a:
        return False
    if q == a:
        return True
    if len(a) < 3:
        return False
    # Latin names must not match inside another word (Shop / workshop).
    return bool(_name_pattern(a).search(q))


def capability_score(query, skill):
    q = normalize(query)
    aliases = skill.get('terms', []) + [skill['title'], skill['slug']]
    score = 0
    reasons = []
    for alias in aliases:
        a = normalize(alias)
        if q == a:
            score = max(score, 500)
            reasons.append('能力词精确命中:' + alias)
        elif len(a) >= 2 and contains_name(query, alias):
            score = max(score, 240 + min(len(a), 30))
            reasons.append('能力词命中:' + alias)
        elif len(q) >= 2 and q in a:
            score = max(score, 110)
            reasons.append('能力词部分命中:' + alias)
    # Match meaningful query tokens, not every character independently.
    bag = normalize(' '.join(aliases + [skill.get('description', '')]))
    tokens = re.findall(r'[a-zA-Z0-9_-]{2,}|[\u3400-\u9fff]{2,}', query)
    hits = [t for t in tokens if len(normalize(t)) >= 2 and normalize(t) in bag]
    if hits:
        score = max(score, 60 + 10 * len(hits))
        reasons.append('任务文本:' + ','.join(hits))
    return score, reasons[:3]


def search(index, query, mode='all', limit=12):
    if mode not in ('all', 'skills', 'products', 'leads'):
        raise ValueError('unknown mode')
    if not 1 <= limit <= 100:
        raise ValueError('limit must be 1..100')
    q = normalize(query)
    result = {'query': query, 'skills': [], 'products': [], 'leads': [],
              'notice': '本地检索和任务映射；不是已上线、已集成或搜索引擎已收录。'}
    if not q:
        return result
    products = index['products']
    product_hits = []
    for p in products:
        hits = [a for a in [p['name']] + p.get('aliases', []) if contains_name(query, a)]
        if hits:
            score = 400 if any(q == normalize(a) for a in hits) else 220
            product_hits.append((score, p, hits))
    boosts = {}
    for _, p, hits in product_hits:
        for slug in p.get('skills', []):
            boosts.setdefault(slug, []).append(p['name'])
    ranked = []
    for s in index['skills']:
        score, why = capability_score(query, s)
        if s['slug'] in boosts:
            score += 200
            why.append('产品关联任务:' + ','.join(boosts[s['slug']]))
        if score:
            ranked.append(dict(slug=s['slug'], title=s['title'], group=s['group'], score=score,
                               description=s['description'], reasons=why, kind=s['kind'],
                               package=s['package'], status=s['status']))
    ranked.sort(key=lambda s: (-s['score'], s['slug']))
    product_hits.sort(key=lambda x: (-x[0], x[1]['id']))
    if mode in ('all', 'skills'):
        result['skills'] = ranked[:limit]
    if mode in ('all', 'products'):
        result['products'] = [dict(p, matched_aliases=hits, score=score)
                              for score, p, hits in product_hits[:limit]]
    if mode in ('all', 'leads'):
        mapped_ids = {p['id'] for p in products}
        leads = []
        for p in index.get('directory', []):
            if p['id'] in mapped_ids:
                continue
            n = normalize(p['name'])
            if q == n or (len(q) >= 3 and q in n):
                leads.append(dict(p, status='directory_only_unmapped', skills=[]))
        leads.sort(key=lambda p: (normalize(p['name']) != q, p['id']))
        result['leads'] = leads[:limit]
    result['totals'] = {'skills_matched': len(ranked), 'products_matched': len(product_hits)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query')
    here = Path(__file__).resolve().parent
    candidates = [here/'search-index.json', here/'delivery/search-index.json', here.parent/'references/search-index.json']
    default_index = next((p for p in candidates if p.is_file()), candidates[0])
    parser.add_argument('--index', type=Path, default=default_index)
    parser.add_argument('--mode', choices=['all', 'skills', 'products', 'leads'], default='all')
    parser.add_argument('--limit', type=int, default=12)
    args = parser.parse_args()
    try:
        index = json.loads(args.index.read_text(encoding='utf-8'))
        print(json.dumps(search(index, args.query, args.mode, args.limit), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, '检索失败: ' + str(exc) + '\n')


if __name__ == '__main__':
    main()
