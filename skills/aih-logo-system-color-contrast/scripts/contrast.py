"""sRGB relative luminance contrast ratio; opaque hex colors only."""
import json
import re
import sys

def luminance(color):
    if not isinstance(color,str) or not re.fullmatch(r'#[0-9a-fA-F]{6}',color):
        raise ValueError('opaque #RRGGBB required, composite alpha first')
    channels=[int(color[i:i+2],16)/255 for i in (1,3,5)]
    linear=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in channels]
    return sum(w*x for w,x in zip((0.2126,0.7152,0.0722),linear))

def analyze(data):
    a,b=luminance(data['foreground']),luminance(data['background'])
    ratio=(max(a,b)+0.05)/(min(a,b)+0.05)
    return {'ratio':round(ratio,5),'foreground':data['foreground'],'background':data['background'],
            'limits':'Opaque sRGB color ratio only; not a complete accessibility conformance audit.'}

if __name__ == '__main__':
    try:print(json.dumps(analyze(json.load(sys.stdin)),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'error':str(exc)}));sys.exit(2)
