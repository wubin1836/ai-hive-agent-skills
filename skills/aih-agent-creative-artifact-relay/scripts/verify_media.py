"""Hash and ffprobe only explicit local video assets. Never generate or import."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess

def safe_path(root, relative):
    if not isinstance(relative, str) or not relative: raise ValueError('path required')
    p = Path(relative)
    if p.is_absolute() or '..' in p.parts or not p.parts: raise ValueError('path outside root')
    current = root
    for part in p.parts:
        current = current / part
        if current.is_symlink(): raise ValueError('symlink not allowed')
    if not current.is_file(): raise ValueError('file missing')
    if current.suffix.lower() not in ('.mp4', '.mov', '.mkv', '.webm', '.avi'):
        raise ValueError('unsupported local video container')
    return current

def number(x):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0:
        raise ValueError('invalid media dimension/duration')
    return x

def verify(d, root):
    root = Path(root).resolve()
    if type(d.get('target_online')) is not bool: raise ValueError('explicit target_online required')
    if not isinstance(d.get('shots'), list) or not d['shots']: raise ValueError('shots required')
    result, seen = [], set()
    probe = shutil.which('ffprobe')
    for s in d['shots']:
        for k in ('shot_id', 'job_id', 'rights_ref'):
            if not isinstance(s.get(k), str) or not s[k].strip(): raise ValueError('missing ' + k)
        if s['shot_id'] in seen: raise ValueError('duplicate shot')
        seen.add(s['shot_id'])
        if not isinstance(s.get('sha256'), str) or not re.fullmatch('[a-f0-9]{64}', s['sha256']): raise ValueError('SHA256 required')
        if type(s.get('audio_required')) is not bool: raise ValueError('audio requirement must be explicit')
        for k in ('width', 'height'):
            if type(s[k]) is not int or s[k] <= 0: raise ValueError('positive integer dimensions required')
        low, high = number(s['duration_min']), number(s['duration_max'])
        if high < low: raise ValueError('duration range reversed')
        issues, observed = [], {}
        try:
            path = safe_path(root, s['path'])
            h = hashlib.sha256()
            with path.open('rb') as f:
                for block in iter(lambda: f.read(1024 * 1024), b''): h.update(block)
            observed['sha256'] = h.hexdigest()
            if observed['sha256'] != s['sha256']: issues.append('hash mismatch')
            if not probe:
                issues.append('ffprobe missing; metadata unverified')
            else:
                run = subprocess.run([probe, '-v', 'error', '-protocol_whitelist', 'file,pipe',
                    '-format_whitelist', 'mov,matroska,webm,avi', '-show_streams', '-show_format',
                    '-of', 'json', str(path)], capture_output=True, text=True, timeout=30)
                if run.returncode: raise ValueError('ffprobe could not parse allowed container')
                meta = json.loads(run.stdout); streams = meta.get('streams', [])
                videos = [x for x in streams if x.get('codec_type') == 'video']
                if len(videos) != 1: raise ValueError('exactly one video stream expected')
                video = videos[0]
                duration = float(meta.get('format', {}).get('duration', 'nan'))
                if not math.isfinite(duration): raise ValueError('duration unavailable')
                observed.update(width=video.get('width'), height=video.get('height'), duration=duration,
                                has_audio=any(x.get('codec_type') == 'audio' for x in streams))
                if observed['width'] != s['width'] or observed['height'] != s['height']: issues.append('dimensions mismatch')
                if not low <= duration <= high: issues.append('duration out of range')
                if s['audio_required'] and not observed['has_audio']: issues.append('required audio missing')
                rotation = video.get('tags', {}).get('rotate', '0')
                if str(rotation) not in ('0', '0.0') or any(x.get('rotation', 0) != 0 for x in video.get('side_data_list', [])):
                    issues.append('rotation metadata requires editor review')
        except (ValueError, OSError, subprocess.TimeoutExpired) as e:
            issues.append(str(e))
        result.append({'shot_id': s['shot_id'], 'observed': observed, 'issues': issues})
    state = 'needs_rework_or_verification' if any(r['issues'] for r in result) else 'ready_for_editor_review'
    if not d['target_online']: state = 'waiting_for_device'
    return {'delivery_state': state, 'shots': result, 'project_imported': False,
            'rights_authenticated': False, 'full_decode_or_visual_review_performed': False}

def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('manifest', type=Path)
    p.add_argument('--root', required=True, type=Path); a = p.parse_args()
    try: out = verify(json.loads(a.manifest.read_text()), a.root)
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as e:
        print(json.dumps({'valid': False, 'error': str(e)})); return 2
    print(json.dumps({'valid': True, **out}, ensure_ascii=False, indent=2)); return 0
if __name__ == '__main__': raise SystemExit(main())
