import json, sys
from pathlib import Path
from decimal import Decimal as D
def run(data):

    import unicodedata
    from collections import Counter
    def key(x):
        if not isinstance(x,str) or not x.strip() or x in (".","..") or "/" in x or chr(92) in x:raise ValueError()
        return unicodedata.normalize("NFC",x).casefold()
    ex,m=data["existing"],data["moves"]
    if not isinstance(ex,list) or not isinstance(m,list) or not all(isinstance(i,list) and len(i)==2 for i in m):raise ValueError()
    current=Counter(map(key,ex))
    src=Counter(key(a) for a,b in m)
    dest=Counter(key(b) for a,b in m)
    return [{"原":a,"拟":b,"暂停":[why for why,test in [
        ("源不确定",a not in ex or current[key(a)]!=1 or src[key(a)]!=1),
        ("目标已占用",key(b) in current),("目标重复",dest[key(b)]>1)] if test]} for a,b in m]

if __name__=="__main__":
    try:
        if len(sys.argv)!=2: raise ValueError()
        data=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"),parse_float=D,
                        parse_constant=lambda x: (_ for _ in ()).throw(ValueError()))
        print(json.dumps(run(data),ensure_ascii=False,indent=2,default=str))
    except (OSError,ValueError,TypeError,IndexError,KeyError,ArithmeticError,AttributeError):
        sys.exit("输入不符合要求，请核对 assets/demo.json。")
