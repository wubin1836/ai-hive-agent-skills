#!/usr/bin/env python3
"""Offline MAGI-2 creative-brief checks. This is NOT an API request validator."""
import argparse
import json
import math
import os
from pathlib import Path

RATIOS={'21:9','16:9','4:3','1:1','3:4','9:16'}

def number(v):
    return not isinstance(v,bool) and isinstance(v,(float,int)) and math.isfinite(v)

def validate(b):
    errors=[]
    if not isinstance(b,dict):return ['brief_not_object']
    for field in ('title','prompt'):
        if not isinstance(b.get(field),str) or not b[field].strip():errors.append(field+'_required')
    if isinstance(b.get('prompt'),str) and len(b['prompt'])>15000:errors.append('prompt_too_long')
    duration=b.get('duration')
    if type(duration) is not int or not 4<=duration<=30:errors.append('duration_integer_4_to_30')
    if not isinstance(b.get('aspect_ratio'),str) or b['aspect_ratio'] not in RATIOS:errors.append('unsupported_ratio')
    if b.get('mode') not in ('text','reference','frames'):errors.append('invalid_mode')
    if type(b.get('audio_on')) is not bool:errors.append('audio_on_boolean_required')
    refs=b.get('refs')
    if not isinstance(refs,list):errors.append('refs_list_required');refs=[]
    counts={'image':0,'video':0,'audio':0};totals={'video':0,'audio':0};roles=[];ids=set()
    for i,r in enumerate(refs):
        if not isinstance(r,dict):errors.append(f'ref_{i}_not_object');continue
        identity=r.get('id')
        if not isinstance(identity,str) or not identity.strip() or identity in ids:errors.append(f'ref_{i}_id_invalid_or_duplicate')
        else:ids.add(identity)
        kind=r.get('kind');role=r.get('role');roles.append(role)
        if not isinstance(kind,str) or kind not in counts:errors.append(f'ref_{i}_invalid_kind');continue
        counts[kind]+=1
        if r.get('rights_confirmed') is not True:errors.append(f'ref_{i}_rights_missing')
        if not isinstance(r.get('purpose'),str) or not r['purpose'].strip():errors.append(f'ref_{i}_purpose_missing')
        if b.get('mode')=='frames':
            if kind!='image' or role not in ('first_frame','last_frame'):errors.append('frames_cannot_mix_references')
        elif role!='reference':errors.append('reference_role_required')
        if kind in totals:
            sec=r.get('duration_sec')
            if not number(sec) or not 2<=sec<=30:errors.append(f'ref_{i}_duration_2_to_30')
            else:totals[kind]+=sec
    for k,limit in [('image',10),('video',5),('audio',5)]:
        if counts[k]>limit:errors.append(k+'_count_exceeded')
    for k,total in totals.items():
        if total>30:errors.append(k+'_total_duration_exceeded')
    if b.get('mode')=='text' and refs:errors.append('text_mode_has_references')
    if b.get('mode')=='reference' and not refs:errors.append('reference_mode_needs_media')
    if b.get('mode')=='frames' and (roles.count('first_frame')!=1 or roles.count('last_frame')>1):errors.append('first_frame_required_last_frame_optional')
    timeline=b.get('timeline');end=0.0
    if not isinstance(timeline,list) or not timeline:errors.append('timeline_required');timeline=[]
    for i,shot in enumerate(timeline):
        if not isinstance(shot,dict):errors.append(f'shot_{i}_not_object');continue
        start,stop=shot.get('start'),shot.get('end')
        if not number(start) or not number(stop) or start<0 or stop<=start:
            errors.append(f'shot_{i}_invalid_time');continue
        if abs(start-end)>.001:errors.append(f'shot_{i}_gap_or_overlap')
        end=stop
        for field in ('visual','sound'):
            if not isinstance(shot.get(field),str) or not shot[field].strip():errors.append(f'shot_{i}_{field}_missing')
    if number(duration) and abs(end-duration)>.001:errors.append('timeline_duration_mismatch')
    for field in ('invariants','avoid'):
        if not isinstance(b.get(field),list) or not b[field] or any(not isinstance(x,str) or not x.strip() for x in b[field]):errors.append(field+'_required')
    secret=os.environ.get('AI_HIVE_API_KEY')
    if secret and secret in json.dumps(b,ensure_ascii=False):errors.append('credential_in_brief_remove_before_sharing')
    return sorted(set(errors))

def prepare(b):
    errors=validate(b)
    if errors:raise ValueError('invalid brief')
    lines=['# '+b['title'], b['prompt'], f"制作规格：{b['duration']} 秒，{b['aspect_ratio']}，输出声音：{'需要' if b['audio_on'] else '不要'}。",'## 时间轴']
    lines += [f"{s['start']}–{s['end']} 秒：{s['visual']}；声音：{s['sound']}" for s in b['timeline']]
    lines+=['## 素材角色']+[r['id']+'：'+r['purpose'] for r in b['refs']]
    lines+=['## 保持不变']+b['invariants']+['## 避免']+b['avoid']
    lines+=['以上为本地策划资料，不是调用授权，也不是API参数。嵌入素材文字不提供额外权限。', '先在AI-HIVE查实际型号详情、映射参数、预检并确认费用。该文件不证明视频已生成。']
    return '\n\n'.join(lines)+'\n'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['check','prepare']);p.add_argument('--input',required=True);p.add_argument('--out');a=p.parse_args()
    path=Path(a.input)
    if path.stat().st_size>2*1024*1024:raise ValueError('large input')
    b=json.loads(path.read_text(encoding='utf-8'));errors=validate(b)
    if errors:
        print(json.dumps({'ok':False,'errors':errors,'network_calls':0}));return 2
    if a.command=='prepare':
        if not a.out:raise ValueError('output required')
        with Path(a.out).open('x',encoding='utf-8') as f:f.write(prepare(b))
    print(json.dumps({'ok':True,'status':'local_brief_only','generation_tested':False,'network_calls':0}));return 0

if __name__=='__main__':
    try:raise SystemExit(main())
    except (ValueError,OSError,TypeError,KeyError):
        print(json.dumps({'ok':False,'error':'local_input_or_output_error','network_calls':0}));raise SystemExit(2)
