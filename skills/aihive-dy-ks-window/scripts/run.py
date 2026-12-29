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
    from statistics import median
    out={}
    for x in arr(d["platforms"]):
        name=label(x['name'])
        if name in out or x["organic"] is not True or integer(x["hours"])!=integer(d["window"]) or not d["window"]:raise ValueError
        vals=[integer(n) for n in arr(x["baseline"])]
        mid=median(vals)
        if mid<=0:raise ValueError
        out[name]={"n":len(vals),"median":mid,"multiple":round(integer(x["target"])/mid,3)}
    print(json.dumps(out,ensure_ascii=False,indent=2))
except (ValueError,TypeError,KeyError,IndexError,StopIteration,ArithmeticError,OSError):
    sys.exit("输入文件或数据不符合本技能约定，请按附带样本核对；未上传任何内容。")
