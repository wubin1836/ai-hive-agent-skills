"""AI-HIVE local helper. Standard library only. Input stays on this machine."""
import sys, json
from pathlib import Path


try:
    if len(sys.argv)!=2:raise ValueError
    raw=Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    d=json.loads(raw)
    import re
    from collections import Counter
    def items(v):
        if not isinstance(v,str) or not v.strip(): raise ValueError
        return Counter(re.findall(r"[-+]?\d+(?:,\d{3})*(?:\.\d+)?(?:%|％|元|亿|万|家|件|天|个|年|月|日|小时|秒|kg|ml|cm|克)?|“[^”\n]*”",v))
    x,y=[items(d[k]) for k in ("before","after")]
    out={"removed":list((x-y).elements()),"added":list((y-x).elements())}
    print(json.dumps(out,ensure_ascii=False,indent=2))
except (ValueError,TypeError,KeyError,IndexError,StopIteration,ArithmeticError,OSError):
    sys.exit("输入文件或数据不符合本技能约定，请按附带样本核对；未上传任何内容。")
