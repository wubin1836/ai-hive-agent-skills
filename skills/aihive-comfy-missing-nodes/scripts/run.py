"""Local planning helper. No network requests or configuration writes."""
import json, sys
def sample():
    if len(sys.argv)!=2: raise ValueError
    with open(sys.argv[1],encoding="utf-8-sig") as f:
        return json.load(f)

def label(x):
    if not isinstance(x,str) or not x.strip() or x.strip()!=x: raise ValueError
    return x
def array(x):
    if not isinstance(x,list) or not x: raise ValueError
    return x

try:
    d=sample()
    known={label(t) for t in array(d["registered"])}
    g=d["graph"]
    nodes=g["nodes"] if isinstance(g.get("nodes"),list) else None
    pairs=[(n["id"],n["type"]) for n in nodes] if nodes is not None else [(k,v["class_type"]) for k,v in g.items()]
    if not pairs or len(set(str(i) for i,_ in pairs))!=len(pairs): raise ValueError
    result={}
    for i,t in pairs:
        if type(i) not in (str,int): raise ValueError
        if label(t) not in known: result.setdefault(t,[]).append(i)
    print(json.dumps(result,ensure_ascii=False,indent=2))
except (ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError, OSError):
    sys.exit("输入不符合约定，请对照本技能示例检查参数；未执行网络操作。")
