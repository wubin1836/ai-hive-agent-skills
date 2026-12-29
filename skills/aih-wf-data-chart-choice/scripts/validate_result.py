#!/usr/bin/env python3
"""Offline structural gate, NOT a factual/business acceptance test. Python 3.9+."""
import argparse
import json
import os
from pathlib import Path

LIMIT = 2 * 1024 * 1024
STATES = {'draft', 'blocked', 'ready_for_review', 'verified'}

def check(contract, result):
    errors = []
    if not isinstance(result, dict):
        return ['result_must_be_object']
    if result.get('task_slug') != contract['slug']:
        errors.append('wrong_task_slug')
    if result.get('status') not in STATES:
        errors.append('invalid_status')
    rows = result.get('records')
    if not isinstance(rows, list) or not rows:
        errors.append('records_must_be_nonempty_list')
    else:
        fields = contract['field_schema']
        for i, row in enumerate(rows):
            if not isinstance(row, dict):
                errors.append(f'row_{i}_must_be_object')
                continue
            if set(row) != set(fields):
                errors.append(f'row_{i}_field_set_mismatch')
            for value in row.values():
                if value is not None and (not isinstance(value, str) or not value.strip()):
                    errors.append(f'row_{i}_values_must_be_nonempty_strings_or_null')
            if all(v is None for v in row.values()):
                errors.append(f'row_{i}_has_no_content')
            if result.get('status') == 'verified' and any(v is None for v in row.values()):
                errors.append(f'row_{i}_verified_has_unknowns')
    for key in ('evidence', 'limitations'):
        if not isinstance(result.get(key), list) or any(not isinstance(s, str) or not s.strip() for s in result.get(key, [])):
            errors.append(f'{key}_must_be_string_list')
    if result.get('status') == 'verified' and not result.get('evidence'):
        errors.append('verified_requires_evidence')
    if result.get('status') == 'blocked' and not result.get('limitations'):
        errors.append('blocked_requires_reason')
    if any(isinstance(r, dict) and any(v is None for v in r.values()) for r in (rows if isinstance(rows, list) else [])) and not result.get('limitations'):
        errors.append('unknown_fields_require_limitations')
    secret = os.environ.get('AI_HIVE_API_KEY')
    if secret and secret in json.dumps(result, ensure_ascii=False):
        errors.append('credential_detected_do_not_share')
    return sorted(set(errors))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    source = Path(args.input)
    if source.stat().st_size > LIMIT:
        raise ValueError('oversized')
    contract = json.loads((Path(__file__).resolve().parents[1] / 'references/task.json').read_text(encoding='utf-8'))
    result = json.loads(source.read_text(encoding='utf-8'))
    errors = check(contract, result)
    print(json.dumps({'structural_pass': not errors, 'errors': errors, 'business_acceptance': 'not_evaluated', 'network_calls': 0}, ensure_ascii=False))
    return 2 if errors else 0

if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError, KeyError, TypeError):
        print(json.dumps({'structural_pass': False, 'error': 'local_input_error', 'business_acceptance': 'not_evaluated'}))
        raise SystemExit(2)
