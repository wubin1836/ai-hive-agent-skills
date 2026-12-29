"""Offline planning validator. Its JSON schema is NOT a provider API request."""
import argparse
import json
import math
import os
import sys

MODES = {'text', 'first', 'last', 'frames', 'reference', 'edit', 'extend'}
def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)

def validate(b):
    errors = []
    if not isinstance(b, dict):
        return ['brief must be an object']
    for variable in ('AI_HIVE_API_KEY', 'AI_HIVE_MCP_KEY'):
        secret = os.environ.get(variable)
        if secret and secret in json.dumps(b, ensure_ascii=False):
            errors.append('credential detected in brief; remove before sharing')
    duration = b.get('duration_s')
    if not number(duration) or not 2 <= duration <= 45:
        errors.append('duration_s must be an explicit 2–45 second planning duration')
    mode = b.get('mode')
    if not isinstance(mode, str) or mode not in MODES:
        errors.append('unsupported planning mode')
    refs = b.get('refs', [])
    if not isinstance(refs, list):
        return errors + ['refs must be a list']
    counts = dict.fromkeys(['image', 'video', 'audio', 'first', 'last'], 0)
    totals = {'video': 0, 'audio': 0}
    ids = set()
    for r in refs:
        if not isinstance(r, dict):
            errors.append('reference must be an object'); continue
        kind, ident = r.get('type'), r.get('id')
        if not isinstance(kind, str) or kind not in counts:
            errors.append('unknown reference type'); continue
        counts[kind] += 1
        if not isinstance(ident, str) or not ident or ident in ids:
            errors.append('reference IDs must be nonempty and unique')
        else:
            ids.add(ident)
        if not r.get('role') or not r.get('preserve'):
            errors.append('each reference needs role and preserve fields')
        if r.get('rights_confirmed') is not True:
            errors.append('reference rights/permission must be confirmed before upload')
        if kind in totals:
            seconds = r.get('duration_s')
            if not number(seconds) or not 2 <= seconds <= 45:
                errors.append('each video/audio reference must declare 2–45 seconds')
            else:
                totals[kind] += seconds
    for kind, maximum in [('image', 50), ('video', 10), ('audio', 10), ('first', 1), ('last', 1)]:
        if counts[kind] > maximum:
            errors.append(kind + ' reference capacity exceeded')
    if any(v > 45 for v in totals.values()):
        errors.append('video/audio totals must each be at most 45 seconds')
    frame_count = counts['first'] + counts['last']
    generic_count = counts['image'] + counts['video'] + counts['audio']
    if frame_count and generic_count:
        errors.append('frame and generic reference inputs cannot be mixed')
    if mode == 'text' and refs:
        errors.append('text mode does not take reference inputs')
    if isinstance(mode, str) and mode in {'first', 'last', 'frames'}:
        needed = {'first': (1, 0), 'last': (0, 1), 'frames': (1, 1)}[mode]
        if (counts['first'], counts['last']) != needed or generic_count:
            errors.append('frame inputs do not match selected mode')
    if isinstance(mode, str) and mode in {'reference', 'edit', 'extend'} and (frame_count or not generic_count):
        errors.append('selected mode needs generic reference inputs, not frames')
    if isinstance(mode, str) and mode in {'edit', 'extend'} and not counts['video']:
        errors.append('edit/extend requires source video')
    if mode == 'extend' and (counts['image'] or counts['audio']):
        errors.append('extension uses video-only inputs in this conservative planning profile')
    shots = b.get('shots')
    if not isinstance(shots, list) or not shots:
        return errors + ['provide at least one timed shot']
    previous = 0
    for shot in shots:
        if not isinstance(shot, dict):
            errors.append('shot must be an object'); continue
        start, end = shot.get('start'), shot.get('end')
        if not number(start) or not number(end) or start < 0 or end <= start:
            errors.append('invalid shot interval'); continue
        if abs(start - previous) > 0.001:
            errors.append('timeline has an overlap or gap')
        previous = end
        if not shot.get('visual') or not shot.get('audio'):
            errors.append('each shot needs visible action and audio intent, including silence')
        uses = shot.get('refs', [])
        if not isinstance(uses, list) or any(not isinstance(x, str) or x not in ids for x in uses):
            errors.append('shot references an undeclared asset')
    if number(duration) and abs(previous - duration) > 0.001:
        errors.append('timeline must end at duration_s')
    return errors

def render(b):
    errors = validate(b)
    if errors:
        raise ValueError('; '.join(errors))
    parts = [str(b.get('goal', '')), '素材职责：']
    for r in b.get('refs', []):
        parts.append(f"{r['id']}: {r['role']}；保持 {r['preserve']}")
    parts.append('时间轴：')
    for s in b['shots']:
        parts.append(f"{s['start']:g}–{s['end']:g}s：{s['visual']}；声音：{s['audio']}")
    return '\n'.join(parts)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('brief')
    p.add_argument('--render', action='store_true')
    a = p.parse_args()
    try:
        with open(a.brief, encoding='utf-8') as f:
            b = json.load(f)
        issues = validate(b)
        if issues:
            print(json.dumps({'valid': False, 'errors': issues}, ensure_ascii=False)); return 2
        print(render(b) if a.render else json.dumps({'valid': True, 'network_called': False, 'generation_tested': False}))
        return 0
    except (OSError, ValueError, TypeError) as e:
        print(json.dumps({'valid': False, 'error_type': type(e).__name__})); return 2
if __name__ == '__main__':
    sys.exit(main())
