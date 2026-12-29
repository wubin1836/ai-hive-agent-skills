import json, sys
from pathlib import Path
from decimal import Decimal as D
def run(data):

    def scan(root):
        out={}
        def visit(v,path):
            tag={dict:"object",list:"array",str:"string",int:"number",D:"number",bool:"boolean",type(None):"null"}[type(v)]
            out.setdefault(path,set()).add(tag)
            if tag=="object":
                for k,x in v.items():visit(x,path+"["+json.dumps(k,ensure_ascii=False)+"]")
            if tag=="array":
                for x in v:visit(x,path+"[]")
        visit(root,"$")
        return out
    a,b=scan(data["before"]),scan(data["after"])
    return {k:[sorted(a.get(k,{"未观察到"})),sorted(b.get(k,{"未观察到"}))] for k in sorted(a.keys()|b.keys()) if a.get(k)!=b.get(k)}

if __name__=="__main__":
    try:
        if len(sys.argv)!=2: raise ValueError()
        data=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"),parse_float=D,
                        parse_constant=lambda x: (_ for _ in ()).throw(ValueError()))
        print(json.dumps(run(data),ensure_ascii=False,indent=2,default=str))
    except (OSError,ValueError,TypeError,IndexError,KeyError,ArithmeticError,AttributeError):
        sys.exit("输入不符合要求，请核对 assets/demo.json。")
