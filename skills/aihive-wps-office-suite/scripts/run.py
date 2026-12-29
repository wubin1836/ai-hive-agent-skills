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
    orders={}
    seen=set()
    for x in arr(d["orders"]):
        k=label(x["order"])
        if k in orders: raise ValueError
        orders[k]={"gross":integer(x["cents"]),"refund":0}
    if not isinstance(d["refunds"],list): raise ValueError
    for x in d["refunds"]:
        k,r=label(x["order"]),label(x["refund"])
        if k not in orders or r in seen: raise ValueError
        seen.add(r)
        orders[k]["refund"]+=integer(x["cents"])
    for row in orders.values():
        row["net"]=row["gross"]-row["refund"]
        if row["net"]<0: raise ValueError
    out=orders
    print(json.dumps(out,ensure_ascii=False,indent=2))
except (ValueError,TypeError,KeyError,IndexError,StopIteration,ArithmeticError,OSError):
    sys.exit("输入文件或数据不符合本技能约定，请按附带样本核对；未上传任何内容。")
