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
def count(x):
    if type(x) is not int or not 0<=x<=10**12: raise ValueError
    return x

try:
    result=[]
    seen=set()
    for c in array(sample()["cohorts"]):
        name=label(c["source"])
        if name in seen or c.get("mature") is not True: raise ValueError
        seen.add(name)
        v,r,a,p=[count(c[k]) for k in ("visitors","registered","activated","paid")]
        if not v>=r>=a>=p: raise ValueError
        def rate(n,d,m=1000):
            return round(n*m/d,3) if d else None
        result.append({"source":name,"visitors":v,"paid":p,"activated_per_1k":rate(a,v),
            "paid_per_1k":rate(p,v),"reg_to_use_pct":rate(a,r,100),"use_to_pay_pct":rate(p,a,100)})
    print(json.dumps(result,ensure_ascii=False,indent=2))
except (ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError, OSError):
    sys.exit("输入不符合约定，请对照本技能示例检查参数；未执行网络操作。")
