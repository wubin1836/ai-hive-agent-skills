"""Local planning helper. No network requests or configuration writes."""
import json, sys
def sample():
    if len(sys.argv)!=2: raise ValueError
    with open(sys.argv[1],encoding="utf-8-sig") as f:
        return json.load(f)

def label(x):
    if not isinstance(x,str) or not x.strip() or x.strip()!=x: raise ValueError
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
    b=money(d["budget"])
    draft=money(d["draft_price"])*count(d["drafts"])
    p=money(d["final_price"])
    if p==0: raise ValueError
    finish=p*count(d["finals"])
    left=b-draft-finish-money(d["reserve"])
    result=dict(unit=label(d["unit"]),draft=str(draft),finish=str(finish),left=str(left),
        deficit=str(max(-left,0)),extra_finals=int(max(left,0)//p))
    print(json.dumps(result,ensure_ascii=False,indent=2))
except (ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError, OSError):
    sys.exit("输入不符合约定，请对照本技能示例检查参数；未执行网络操作。")
