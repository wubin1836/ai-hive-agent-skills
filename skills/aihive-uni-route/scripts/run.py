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
    pages={label(k) for k in arr(d["pages"])}
    if not isinstance(d["tabs"],list): raise ValueError
    tabs={label(k) for k in d["tabs"]}
    if not tabs<=pages:raise ValueError
    out=[]
    for r in arr(d["calls"]):
        m,p=label(r["method"]),label(r["url"])
        reason=""
        path=p.split("?")[0].lstrip("/")
        if not p.startswith("/") or any(c in path for c in ['{','}', '$',':','+']):reason="review_dynamic"
        elif path not in pages:reason="missing"
        elif m=="switchTab" and path not in tabs:reason="not_tab"
        elif path in tabs and m in ("navigateTo","redirectTo"):reason="tab_requires_switch"
        elif m=="switchTab" and "?" in p:reason="tab_query"
        elif m not in ("navigateTo","redirectTo","switchTab","reLaunch"):reason="review_method"
        if reason: out.append({"line":integer(r["line"]),"reason":reason})
    print(json.dumps(out,ensure_ascii=False,indent=2))
except (ValueError,TypeError,KeyError,IndexError,StopIteration,ArithmeticError,OSError):
    sys.exit("输入文件或数据不符合本技能约定，请按附带样本核对；未上传任何内容。")
