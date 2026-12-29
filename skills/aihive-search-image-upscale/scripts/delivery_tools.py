#!/usr/bin/env python3
"""Inspect explicit output files, make a private delivery manifest, or compile prompts. No network."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET


def save_new(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.delivery-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write('\n'); stream.flush(); os.fsync(stream.fileno())
        os.link(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def explicit_file(value):
    path = Path(value)
    if path.is_symlink() or not path.is_file():
        raise ValueError('requires an explicitly selected regular file, not a symbolic link')
    return path


def inspect(value):
    path = explicit_file(value)
    hasher = hashlib.sha256()
    with path.open('rb') as stream:
        head = stream.read(32); hasher.update(head)
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            hasher.update(block)
    result = {'file': path.name, 'bytes': path.stat().st_size, 'sha256': hasher.hexdigest(),
              'checks': [], 'not_checked': ['visual_quality', 'factual_accuracy', 'rights', 'application_rendering']}
    suffix = path.suffix.lower()
    if head.startswith(b'\x89PNG\r\n\x1a\n') and len(head) >= 24:
        result.update(format='PNG', width=struct.unpack('>I', head[16:20])[0], height=struct.unpack('>I', head[20:24])[0])
        result['checks'].append('signature_and_dimensions_only')
    elif head.startswith((b'GIF87a', b'GIF89a')) and len(head) >= 10:
        result.update(format='GIF', width=struct.unpack('<H', head[6:8])[0], height=struct.unpack('<H', head[8:10])[0])
        result['checks'].append('signature_and_dimensions_only')
    elif head.startswith(b'%PDF-'):
        result.update(format='PDF')
        result['checks'].append('signature_only_not_page_or_redaction_validation')
    elif suffix in {'.docx', '.pptx', '.xlsx'}:
        required = {'.docx': 'word/document.xml', '.pptx': 'ppt/presentation.xml', '.xlsx': 'xl/workbook.xml'}[suffix]
        with zipfile.ZipFile(path) as archive:
            entries = archive.infolist()
            if len(entries) > 20000 or sum(e.file_size for e in entries) > 512 * 1024 * 1024:
                raise ValueError('Office archive exceeds inspection limits')
            names = {e.filename for e in entries}
            if '[Content_Types].xml' not in names or required not in names:
                raise ValueError('missing required Office package parts')
            for member in ('[Content_Types].xml', required):
                if archive.getinfo(member).file_size > 8 * 1024 * 1024:
                    raise ValueError('Office XML part exceeds inspection limit')
                raw = archive.read(member)
                if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():
                    raise ValueError('external entities are not inspected')
                ET.fromstring(raw)
            result.update(format=suffix[1:].upper(), package_parts=len(entries))
            result['checks'].append('required_parts_and_main_xml_parse_only')
    elif suffix in {'.mp4', '.mov', '.mkv', '.webm', '.wav', '.mp3', '.m4a'}:
        binary = shutil.which('ffprobe')
        if not binary:
            result['checks'].append('hash_only_ffprobe_unavailable')
        else:
            completed = subprocess.run([binary, '-v', 'error', '-show_entries',
                'format=duration,format_name:stream=codec_type,codec_name,width,height,sample_rate',
                '-of', 'json', '-i', str(path.resolve())], capture_output=True, text=True, timeout=45)
            if completed.returncode:
                raise ValueError('ffprobe could not inspect this selected media file')
            result['media'] = json.loads(completed.stdout)
            result['checks'].append('ffprobe_metadata_not_full_decode')
    else:
        result['checks'].append('file_exists_and_hash_only')
    return result


def compile_prompts(template, rows):
    fields = set(re.findall(r'\{\{([A-Za-z][A-Za-z0-9_]*)\}\}', template))
    if not fields or not isinstance(rows, list) or not 1 <= len(rows) <= 10000:
        raise ValueError('requires a template with {{fields}} and 1..10000 input objects')
    compiled = []
    identities = set()
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict) or any(k not in row or not isinstance(row[k], (str, int, float)) or isinstance(row[k], bool) for k in fields):
            raise ValueError('missing or non-scalar template field')
        identity = str(row.get('id', index))
        if not identity or identity in identities:
            raise ValueError('duplicate or empty row ID')
        identities.add(identity)
        text = re.sub(r'\{\{([A-Za-z][A-Za-z0-9_]*)\}\}', lambda m: str(row[m.group(1)]), template)
        compiled.append({'id': identity, 'prompt': text, 'status': 'not_submitted'})
    json.dumps(rows, allow_nan=False)
    return {'tasks': compiled, 'remote_calls': 0, 'note': 'Compiled prompt text, not model API parameters or generated media.'}


def read_bounded(path, limit=8 * 1024 * 1024):
    path = explicit_file(path)
    if path.stat().st_size > limit:
        raise ValueError('input exceeds 8 MiB limit')
    return path.read_text(encoding='utf-8-sig')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('inspect', 'manifest'):
        item = sub.add_parser(name); item.add_argument('files', nargs='+')
        item.add_argument('--output', required=name == 'manifest')
    item = sub.add_parser('compile-prompts')
    item.add_argument('--template', required=True); item.add_argument('--rows', required=True); item.add_argument('--output', required=True)
    args = parser.parse_args()
    if args.command == 'compile-prompts':
        result = compile_prompts(read_bounded(args.template), json.loads(read_bounded(args.rows)))
    else:
        result = {'files': [inspect(value) for value in args.files], 'remote_calls': 0}
    if args.output:
        save_new(args.output, result)
        print(json.dumps({'output_created': True, 'remote_calls': 0}))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, ET.ParseError, subprocess.SubprocessError):
        raise SystemExit('Stopped: verify explicit inputs, installed tools and unused output path; no network operation was performed.')
