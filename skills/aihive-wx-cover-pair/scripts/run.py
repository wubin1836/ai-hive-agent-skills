"""AI-HIVE local helper. Standard library only. Input stays on this machine."""
import sys, json
from pathlib import Path

def integer(x):
    if type(x) is not int or not 0<=x<=10**12: raise ValueError
    return x

try:
    if len(sys.argv)!=2:raise ValueError
    raw=Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    d=json.loads(raw)
    w,h,aw,ah,m=[integer(d[k]) for k in ("width","height","target_w","target_h","margin")]
    if min(w,h,aw,ah)<1: raise ValueError
    cw,ch=min(w,h*aw//ah),min(h,w*ah//aw)
    if min(cw,ch)<=2*m: raise ValueError
    x,y=(w-cw)//2,(h-ch)//2
    out={"crop":[x,y,x+cw,y+ch],"safe":[x+m,y+m,x+cw-m,y+ch-m],"safe_size":[cw-2*m,ch-2*m]}
    print(json.dumps(out,ensure_ascii=False,indent=2))
except (ValueError,TypeError,KeyError,IndexError,StopIteration,ArithmeticError,OSError):
    sys.exit("输入文件或数据不符合本技能约定，请按附带样本核对；未上传任何内容。")
