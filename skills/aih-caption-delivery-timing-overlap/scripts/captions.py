"""Validate SRT timing; suggest start changes only, without altering text/files."""
import json
import math
import re
import sys

STAMP=r'(\d{2,}):(\d{2}):(\d{2}),(\d{3})'
LINE=re.compile('^'+STAMP+r'\s+-->\s+'+STAMP+'$')
def milliseconds(parts):
    h,m,s,ms=map(int,parts)
    if m>=60 or s>=60:raise ValueError('invalid timestamp component')
    return ((h*60+m)*60+s)*1000+ms

def analyze(data):
    duration=float(data['duration_seconds'])
    if not math.isfinite(duration) or duration<0:raise ValueError('invalid duration')
    blocks=re.split(r'\n\s*\n',data['srt'].replace('\r\n','\n').lstrip('\ufeff').strip())
    result=[];previous_end=0;seen=set()
    for block in blocks:
        if not block:continue
        lines=block.splitlines()
        if len(lines)<3 or not lines[0].isdigit():raise ValueError('invalid SRT block')
        ident=int(lines[0])
        if ident in seen:raise ValueError('duplicate cue ID')
        seen.add(ident);match=LINE.fullmatch(lines[1])
        if not match:raise ValueError('invalid SRT timestamp line')
        start=milliseconds(match.groups()[:4]);end=milliseconds(match.groups()[4:])
        issues=[]
        if end<=start:issues.append('nonpositive_duration')
        if start<previous_end:issues.append('overlap_or_out_of_order')
        if end>duration*1000:issues.append('past_video_end')
        proposed=max(start,previous_end)
        can_suggest=end>proposed and end<=duration*1000
        result.append({'cue':ident,'start_ms':start,'end_ms':end,'issues':issues,
                       'suggested_start_ms':proposed if can_suggest and proposed!=start else None,
                       'requires_manual_review':bool(issues),'text':'\n'.join(lines[2:])})
        previous_end=max(previous_end,end)
    return {'cues':result,'valid':all(not c['issues'] for c in result),'files_modified':False,
            'limits':'Review reading speed, actual speech and screen layout before applying suggestions.'}

if __name__ == '__main__':
    try:print(json.dumps(analyze(json.load(sys.stdin)),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'error':str(exc)}));sys.exit(2)
