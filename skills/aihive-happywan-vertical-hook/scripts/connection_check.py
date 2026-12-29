"""Read-only AI-HIVE connection check. No generation, upload, config mutation or secret output."""
import argparse
import json
import os
import sys
import urllib.request
import urllib.parse
import urllib.error

ORIGIN = 'https://ai-hive.cn'

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RuntimeError('Authenticated redirect refused; check the current official endpoint.')

def get_json(endpoint, key):
    if not endpoint.startswith('/api/openapi/v2/models'):
        raise ValueError('Only the read-only model directory is allowed')
    req = urllib.request.Request(ORIGIN + endpoint, headers={'Authorization': 'Bearer ' + key, 'Accept': 'application/json'})
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=25) as res:
        return json.load(res)

def discover(fetch):
    cursor = None
    seen = set()
    for page in range(20):
        query = {'modelType': 'VIDEO', 'limit': 20}
        if cursor:
            query['cursor'] = cursor
        data = fetch('/api/openapi/v2/models?' + urllib.parse.urlencode(query))
        if not isinstance(data, dict) or not isinstance(data.get('models'), list):
            raise ValueError('Unexpected catalog schema; inspect current official documentation')
        found = []
        for model in data['models']:
            name = str(model.get('displayName', ''))
            ident = str(model.get('publicModelId', ''))
            if 'happywan' in (name + ident).lower().replace(' ', '').replace('-', ''):
                found.append({k: model.get(k) for k in ('publicModelId', 'displayName', 'modelType', 'materialMode')})
        if found:
            return {'status': 'candidates_found_not_generation_tested', 'models': found, 'morePages': bool(data.get('nextCursor'))}
        cursor = data.get('nextCursor')
        if not cursor:
            return {'status': 'not_in_visible_catalog', 'models': []}
        if cursor in seen:
            raise ValueError('Repeated cursor; stopped without looping')
        seen.add(cursor)
    return {'status': 'page_limit_reached_not_exhaustive', 'models': []}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--local', action='store_true')
    g.add_argument('--discover', action='store_true')
    g.add_argument('--model')
    args = p.parse_args()
    key = os.environ.get('AI_HIVE_API_KEY', '')
    if args.local:
        print(json.dumps({'api_key_configured': bool(key), 'network_called': False}))
        return 0
    if not key:
        print('Configure AI_HIVE_API_KEY privately; do not paste it into chat.', file=sys.stderr)
        return 2
    try:
        fetch = lambda endpoint: get_json(endpoint, key)
        if args.discover:
            result = discover(fetch)
        else:
            data = fetch('/api/openapi/v2/models/' + urllib.parse.quote(args.model, safe=''))
            m = data.get('model')
            if not isinstance(m, dict):
                raise ValueError('Unexpected model detail schema')
            result = {'model': {k: m.get(k) for k in ('publicModelId', 'displayName', 'routingModes', 'paramsSchema', 'mediaRequirements', 'pricingSnapshot')}, 'generation_tested': False}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except urllib.error.HTTPError as e:
        print(json.dumps({'http': e.code, 'action': 'stop_and_check_auth_or_limits', 'retry_after': e.headers.get('Retry-After')}), file=sys.stderr)
    except Exception as e:
        # Do not print request objects, headers or remote response bodies.
        print(json.dumps({'error_type': type(e).__name__, 'action': 'check_connection_or_schema_no_paid_retry'}), file=sys.stderr)
    return 1

if __name__ == '__main__':
    sys.exit(main())
