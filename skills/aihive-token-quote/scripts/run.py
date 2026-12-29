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
from decimal import Decimal, getcontext, InvalidOperation
import re
getcontext().prec=80

def money(x):
    if not re.fullmatch(r"[0-9]{1,18}(?:\.[0-9]{1,14})?",str(x)): raise ValueError
    return Decimal(str(x))

try:
    d=sample()
    result=[]
    for r in array(d["quotes"]):
        n=count(r["requests"])
        if n==0: raise ValueError
        x=count(r["input"])*money(r["in_per_million"])*n/1000000
        y=count(r["output"])*money(r["out_per_million"])*n/1000000
        result.append(dict(name=label(r["name"]),unit=label(d["unit"]),input_cost=str(x),output_cost=str(y),total=str(x+y)))
    print(json.dumps(result,ensure_ascii=False,indent=2))
except (ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError, OSError):
    sys.exit("输入不符合约定，请对照本技能示例检查参数；未执行网络操作。")
