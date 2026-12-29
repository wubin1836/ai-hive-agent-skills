#!/usr/bin/env python3
"""Bounded, read-only ECHOT REST client. Python standard library only."""
import argparse
import getpass
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, HTTPRedirectHandler, build_opener

ORIGIN = 'https://data.damai.cc'
BASE = ORIGIN + '/echot'
PATHS = {'feed': '/api/feed', 'digest': '/api/digest', 'usage': '/api/usage',
         'creators': '/api/creators', 'rss': '/rss.xml'}
ALLOWED = {
    'feed': {'q','category','platform','market','kind','sort','days','min_likes',
             'limit','offset','availability','source','creator_id','min_followers','author_type','ids'},
    'creators': {'q','platform','commerce_category','account_type','scope','sort','page',
                 'followers','min_followers','max_followers'},
    'digest': set(), 'usage': set(), 'rss': set(),
}
MAX_BYTES = 8 * 1024 * 1024

class ClientError(Exception):
    def __init__(self, code, status=None, retry_after=None):
        self.code, self.status, self.retry_after = code, status, retry_after
        super().__init__(code)
    def as_dict(self):
        result = {'error': self.code, 'status': self.status, 'retried': False}
        if self.retry_after:
            result['retry_after'] = self.retry_after
        return result

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ClientError('redirect_blocked', code)

def checked_filters(endpoint, filters):
    if endpoint not in PATHS or not isinstance(filters, dict):
        raise ClientError('invalid_endpoint_or_filters')
    if set(filters) - ALLOWED[endpoint]:
        raise ClientError('unsupported_filter')
    result = {}
    for k, v in filters.items():
        if isinstance(v, bool) or not isinstance(v, (str, int)):
            raise ClientError('invalid_filter_type')
        s = str(v)
        if len(s) > 1000 or any(c in s for c in ('\n','\r','\x00')):
            raise ClientError('invalid_filter_value')
        if 'echot_' in s or 'Bearer ' in s:
            raise ClientError('credential_in_filter')
        if k in {'offset','days','min_likes','min_followers','max_followers'}:
            if not s.isdigit():
                raise ClientError('invalid_numeric_filter')
        if k == 'limit' and (not s.isdigit() or not 1 <= int(s) <= 24):
            raise ClientError('limit_must_be_1_to_24')
        if k == 'page' and (not s.isdigit() or not 1 <= int(s) <= 10000):
            raise ClientError('invalid_page')
        result[k] = s
    if endpoint == 'feed':
        result.setdefault('limit', '20')
        result.setdefault('offset', '0')
        if result.get('sort', 'smart') not in {'smart','heat','published','recent'}:
            raise ClientError('invalid_feed_sort')
        if result.get('kind', 'video') not in {'video','article','news','policy'}:
            raise ClientError('invalid_kind')
        if result.get('platform') == 'TikTok' and result.get('market') == 'domestic':
            raise ClientError('conflicting_market_and_platform')
    if ('min_followers' in result and 'max_followers' in result and
            int(result['min_followers']) > int(result['max_followers'])):
        raise ClientError('inverted_follower_range')
    return result

def make_request(endpoint, filters, key):
    if not key or not key.strip():
        raise ClientError('missing_echot_api_key')
    if any(c in key for c in ('\n', '\r', '\x00')):
        raise ClientError('invalid_key')
    query = urlencode(checked_filters(endpoint, filters))
    url = BASE + PATHS[endpoint] + ('?' + query if query else '')
    return Request(url, headers={'Authorization': 'Bearer '+key.strip(),
                                 'Accept': 'application/rss+xml' if endpoint == 'rss' else 'application/json'},
                   method='GET')

def fetch(endpoint, filters, key, opener=None):
    req = make_request(endpoint, filters, key)
    opener = opener or build_opener(NoRedirect())
    try:
        with opener.open(req, timeout=20) as response:
            body = response.read(MAX_BYTES + 1)
            if len(body) > MAX_BYTES:
                raise ClientError('response_too_large')
            if endpoint == 'rss':
                return body.decode('utf-8')
            payload = json.loads(body)
            if not isinstance(payload, dict):
                raise ClientError('unexpected_response_shape')
            if endpoint in {'feed','creators'}:
                if not isinstance(payload.get('items'), list) or not isinstance(payload.get('hasMore'), bool):
                    raise ClientError('unexpected_list_shape')
            return payload
    except HTTPError as exc:
        code = {401:'authentication_required',403:'access_denied',429:'rate_limited'}.get(exc.code, 'http_error')
        if exc.code == 429:
            try:
                payload = json.loads(exc.read(4096))
                if payload.get('error') == 'quota_exceeded': code = 'quota_exceeded'
            except (ValueError, AttributeError):
                pass
        retry = exc.headers.get('Retry-After') if exc.headers else None
        if retry and (len(retry) > 100 or '\n' in retry or '\r' in retry): retry = None
        raise ClientError(code, exc.code, retry) from None
    except (URLError, TimeoutError, OSError):
        raise ClientError('network_error_no_retry') from None
    except (ValueError, UnicodeError):
        raise ClientError('invalid_response_encoding_or_json') from None

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('endpoint', choices=PATHS)
    parser.add_argument('--filters', default='{}', help='JSON object; never include credentials')
    parser.add_argument('--prompt-key', action='store_true', help='Read Key privately for this invocation')
    args = parser.parse_args(argv)
    try:
        try: filters = json.loads(args.filters)
        except ValueError: raise ClientError('invalid_filter_json') from None
        key = (getpass.getpass('ECHOT API Key（仅本次，不回显）: ') if args.prompt_key else os.environ.get('ECHOT_API_KEY', '')).strip()
        result = fetch(args.endpoint, filters, key)
        output = result if isinstance(result, str) else json.dumps(result, ensure_ascii=False, indent=2)
        # Do not echo a credential even if an unexpected upstream response contains it.
        if key: output = output.replace(key, '[REDACTED]')
        print(output)
        return 0
    except ClientError as exc:
        print(json.dumps(exc.as_dict(), ensure_ascii=False), file=sys.stderr)
        return 2
    except (EOFError, KeyboardInterrupt):
        print('{"error":"cancelled"}', file=sys.stderr)
        return 2

if __name__ == '__main__':
    sys.exit(main())
