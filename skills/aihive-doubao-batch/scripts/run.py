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
    from collections import Counter
    d=sample()
    ratios=[label(x) for x in array(d["ratios"])]
    if len(set(ratios))!=len(ratios): raise ValueError
    rows=array(d["rows"])
    keys=[(label(r["sku"]),label(r["color"])) for r in rows]
    counts=Counter(keys)
    result={"jobs":[],"hold":[]}
    for i,(key,r) in enumerate(zip(keys,rows),1):
        why=[]
        if counts[key]!=1: why.append("duplicate")
        if not isinstance(r.get("asset"),str) or not r["asset"].strip(): why.append("no_asset")
        if r.get("approved") is not True: why.append("no_consent")
        if why:
            result["hold"].append({"row":i,"reasons":why})
        else:
            for ratio in ratios:
                result["jobs"].append({"row":i,"key":[*key,ratio],"asset":r["asset"]})
    result["total"]=len(result["jobs"])
    print(json.dumps(result,ensure_ascii=False,indent=2))
except (ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError, OSError):
    sys.exit("输入不符合约定，请对照本技能示例检查参数；未执行网络操作。")
