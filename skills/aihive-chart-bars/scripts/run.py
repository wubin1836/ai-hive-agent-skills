"""AI-HIVE local helper. Standard library only. Input stays on this machine."""
import sys, json
from pathlib import Path

def arr(x):
    if not isinstance(x, list) or not x: raise ValueError
    return x
def label(x):
    if not isinstance(x,str) or not x or x.strip()!=x or not x.isprintable(): raise ValueError
    return x
def integer(x):
    if type(x) is not int or not 0<=x<=10**12: raise ValueError
    return x

try:
    if len(sys.argv)!=2:raise ValueError
    raw=Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    d=json.loads(raw)
    from html import escape
    rows=arr(d["rows"])
    unit=label(d["unit"])
    if len(rows)>80 or len(unit)>12:raise ValueError
    vmax=max(1,max(integer(r[k]) for r in rows for k in ("prev","now")))
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{len(rows)*80+64}"><rect width="100%" height="100%" fill="white"/><text x="16" y="32">上行：上期　下行：本期　单位：{escape(unit)}</text>']
    for i,r in enumerate(rows):
        name=label(r["label"])
        if len(name)>10:raise ValueError
        y=58+80*i
        svg.append(f'<text x="16" y="{y+28}">{escape(name)}</text>')
        for j,k in enumerate(["prev","now"]):
            n=r[k];w=480*n/vmax;t=y+j*24;c=["#acc0c9","#166958"][j]
            svg.append(f'<rect x="200" y="{t}" width="{w:.3f}" height="18" fill="{c}"/><text x="{206+w:.3f}" y="{t+15}">{n}</text>')
    out="".join(svg)+"</svg>"
    print(out)
except (ValueError,TypeError,KeyError,IndexError,StopIteration,ArithmeticError,OSError):
    sys.exit("输入文件或数据不符合本技能约定，请按附带样本核对；未上传任何内容。")
