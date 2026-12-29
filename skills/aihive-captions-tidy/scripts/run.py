"""AI-HIVE local helper. Standard library only. Input stays on this machine."""
import sys, json
from pathlib import Path


try:
    if len(sys.argv)!=4:raise ValueError
    raw=Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    import re
    def ms(t):
        h,m,s,z=map(int,re.split('[:,]',t))
        if m>=60 or s>=60: raise ValueError
        return ((h*60+m)*60+s)*1000+z
    duration,limit=map(int,sys.argv[2:])
    if min(duration,limit)<=0:raise ValueError
    last_end=0
    ids=set()
    out=[]
    for block in re.split(r'\n[ \t]*\n',raw.strip()):
        no,t,*lines=block.splitlines()
        if not no.isdecimal() or int(no) in ids or not lines or not re.fullmatch(r'\d{2,}:\d\d:\d\d,\d{3} --> \d{2,}:\d\d:\d\d,\d{3}',t):raise ValueError
        ids.add(int(no))
        a,b=map(ms,t.split(" --> "))
        issues=[]
        if a>=b:issues.append("invalid_range")
        if a<last_end: issues.append("overlap_or_order")
        if b>duration: issues.append("outside")
        chars=len(''.join(''.join(lines).split()))
        if b>a and chars*1000>limit*(b-a):issues.append("fast")
        if b>a:last_end=max(last_end,b)
        if issues:out.append({"id":int(no),"issues":issues})
    print(json.dumps(out,ensure_ascii=False,indent=2))
except (ValueError,TypeError,KeyError,IndexError,StopIteration,ArithmeticError,OSError):
    sys.exit("输入文件或数据不符合本技能约定，请按附带样本核对；未上传任何内容。")
