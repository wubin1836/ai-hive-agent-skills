#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Offline CSV record preflight and opt-in one-row JSON splitting. Python 3.9+."""
import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import sys

MAX_BYTES = 25 * 1024 * 1024
MAX_ROWS = 100000

def read_file(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        raise ValueError('input_must_be_regular_non_symlink_file')
    if path.stat().st_size > MAX_BYTES:
        raise ValueError('input_too_large')
    with path.open('rb') as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError('input_too_large')
    return raw

def parse_schema(raw):
    value = json.loads(raw.decode('utf-8-sig'))
    fields = value.get('fields') if isinstance(value, dict) else None
    if not isinstance(fields, list) or not fields or len(fields) > 100:
        raise ValueError('invalid_schema_fields')
    if any(not isinstance(s, str) or not s.strip() for s in fields) or len(set(fields)) != len(fields):
        raise ValueError('invalid_schema_fields')
    if not {'record_id', 'source_ref'}.issubset(fields):
        raise ValueError('schema_requires_record_id_and_source_ref')
    return fields

def inspect_records(raw, fields):
    text = raw.decode('utf-8-sig')
    if '\x00' in text:
        raise ValueError('null_byte_in_csv')
    reader = csv.reader(io.StringIO(text, newline=''), strict=True)
    header = next(reader, None)
    if header is None or len(set(header)) != len(header) or any(not k.strip() for k in header):
        raise ValueError('missing_or_duplicate_header')
    if header != fields:
        raise ValueError('columns_or_order_do_not_match_schema')
    rows, issues, seen = [], [], {}
    previous_line = reader.line_num
    for record_index, values in enumerate(reader, 1):
        line = previous_line + 1
        previous_line = reader.line_num
        if record_index > MAX_ROWS:
            raise ValueError('row_limit_exceeded')
        if len(values) != len(fields):
            issues.append({'line': line, 'code': 'wrong_column_count'})
            continue
        row = dict(zip(fields, values))
        for key, val in row.items():
            if not val.strip():
                issues.append({'line': line, 'field': key, 'code': 'missing_value'})
            if val.lstrip().startswith(('=', '+', '-', '@')):
                issues.append({'line': line, 'field': key, 'code': 'spreadsheet_formula_prefix_review'})
        record_id = row['record_id'].strip()
        if record_id:
            if record_id in seen:
                issues.append({'line': line, 'field': 'record_id', 'code': 'duplicate_id', 'first_line': seen[record_id]})
            else:
                seen[record_id] = line
        rows.append(row)
    if not rows:
        issues.append({'code': 'no_records'})
    return rows, {'schema_version': 1, 'rows': len(rows), 'issue_count': len(issues),
                  'issues': issues, 'source_sha256': hashlib.sha256(raw).hexdigest(),
                  'status': 'needs_review' if issues else 'structure_pass',
                  'scope': 'Only CSV structure, nonempty fields, unique IDs, formula-like prefixes and supplied source references. Not truth, accounting, calendar, privacy or business-rule verification.'}

def write_new_json(path, value):
    # Never overwrite an existing file or follow an output-file symlink.
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    fd = os.open(str(path), flags, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')

def split_rows(rows, output):
    output = Path(output)
    # Caller chooses a fresh directory; no recursive cleanup and no overwrites.
    output.mkdir(mode=0o700, parents=False, exist_ok=False)
    count = 0
    for row in rows:
        filename = hashlib.sha256(row['record_id'].strip().encode('utf-8')).hexdigest() + '.json'
        write_new_json(output / filename, row)
        count += 1
    return count

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['check', 'split'])
    parser.add_argument('--schema', required=True)
    parser.add_argument('--input', required=True)
    parser.add_argument('--report', help='Fresh JSON report path; never overwrites')
    parser.add_argument('--output-dir', help='Fresh one-row JSON directory for split')
    parser.add_argument('--apply', action='store_true', help='Opt in to local file creation for split only')
    args = parser.parse_args()
    try:
        if args.command == 'check' and (args.apply or args.output_dir):
            raise ValueError('check_does_not_accept_split_options')
        if args.command == 'split' and not args.output_dir:
            raise ValueError('split_requires_output_dir')
        if args.command == 'split' and args.report:
            raise ValueError('split_reports_to_stdout_only')
        fields = parse_schema(read_file(args.schema))
        rows, result = inspect_records(read_file(args.input), fields)
        if args.command == 'split':
            if result['issue_count']:
                result['action'] = 'not_split'
            elif not args.apply:
                result['action'] = 'dry_run_no_files_created'
                result['planned_json_files'] = len(rows)
            else:
                result['action'] = 'local_json_created_no_messages_sent'
                result['created_json_files'] = split_rows(rows, args.output_dir)
        if args.report:
            write_new_json(Path(args.report), result)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if result['issue_count'] else 0
    except (OSError, ValueError, UnicodeError, csv.Error) as error:
        # Do not echo filenames, cell content or arbitrary parser error strings.
        safe_codes = {'input_must_be_regular_non_symlink_file', 'input_too_large', 'invalid_schema_fields',
                      'schema_requires_record_id_and_source_ref', 'null_byte_in_csv', 'missing_or_duplicate_header',
                      'columns_or_order_do_not_match_schema', 'row_limit_exceeded', 'check_does_not_accept_split_options',
                      'split_requires_output_dir', 'split_reports_to_stdout_only'}
        code = str(error) if str(error) in safe_codes else type(error).__name__
        print(json.dumps({'status': 'error', 'code': code, 'note': 'Source untouched. If output creation failed midway, review the new output directory; no automatic cleanup or retry.'}), file=sys.stderr)
        return 2

if __name__ == '__main__':
    sys.exit(main())
