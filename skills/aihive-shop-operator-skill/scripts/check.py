import json, sys
from pathlib import Path
from decimal import Decimal as D
def run(data):

    def values(key):
        if not isinstance(data[key],list):raise ValueError()
        a,b,c=map(D,map(str,data[key]))
        if not all(v.is_finite() for v in [a,b,c]) or min(a,b,c)<0 or b>1 or a!=int(a):raise ValueError()
        return a,b,c
    a,b,c=values("before")
    x,y,z=values("after")
    return {"之前":a*b*c,"之后":x*y*z,"流量":(x-a)*b*c,"转化":x*(y-b)*c,"买家支付额":x*y*(z-c)}

if __name__=="__main__":
    try:
        if len(sys.argv)!=2: raise ValueError()
        data=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"),parse_float=D,
                        parse_constant=lambda x: (_ for _ in ()).throw(ValueError()))
        print(json.dumps(run(data),ensure_ascii=False,indent=2,default=str))
    except (OSError,ValueError,TypeError,IndexError,KeyError,ArithmeticError,AttributeError):
        sys.exit("输入不符合要求，请核对 assets/demo.json。")
