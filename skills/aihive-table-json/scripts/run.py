"""AI-HIVE local helper. Standard library only. Input stays on this machine."""
import sys, json
from pathlib import Path


try:
    if len(sys.argv)!=2:raise ValueError
    raw=Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    import csv,io
    f=csv.reader(io.StringIO(raw,newline=""),strict=True)
    names=next(f)
    if not names or any(not k.strip() for k in names) or len({k.strip() for k in names})!=len(names): raise ValueError
    out=[]
    for row in f:
        if len(row)!=len(names): raise ValueError
        out.append(dict(zip(names,row)))
    if not out: raise ValueError
    print(json.dumps(out,ensure_ascii=False,indent=2))
except (ValueError,TypeError,KeyError,IndexError,StopIteration,ArithmeticError,OSError,csv.Error):
    sys.exit("输入文件或数据不符合本技能约定，请按附带样本核对；未上传任何内容。")
