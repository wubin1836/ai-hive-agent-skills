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
    events=array(sample()["events"])
    result=[]
    seen={}
    for index,e in enumerate(events,1):
        key=tuple(label(e[k]) for k in ["shop","order","action","revision"])
        payload=label(e["fingerprint"])
        if key in seen:
            first,original=seen[key]
            if original!=payload: result[first-1]["decision"]="hold"
            decision="hold" if result[first-1]["decision"]=="hold" else "duplicate"
        else:
            first=index
            seen[key]=(first,payload)
            decision="candidate"
        result.append({"row":index,"first":first,"decision":decision})
    for e in result:
        if result[e["first"]-1]["decision"]=="hold": e["decision"]="hold"
    print(json.dumps(result,ensure_ascii=False,indent=2))
except (ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError, OSError):
    sys.exit("输入不符合约定，请对照本技能示例检查参数；未执行网络操作。")
