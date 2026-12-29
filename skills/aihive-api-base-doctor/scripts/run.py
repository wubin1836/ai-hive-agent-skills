"""Local planning helper. No network requests or configuration writes."""
import json, sys
def sample():
    if len(sys.argv)!=2: raise ValueError
    with open(sys.argv[1],encoding="utf-8-sig") as f:
        return json.load(f)

def label(x):
    if not isinstance(x,str) or not x.strip() or x.strip()!=x: raise ValueError
    return x

try:
    from urllib.parse import urlsplit
    mode,base=sys.argv[1:]
    expected={"openai":"native/v1","responses":"native/v1","anthropic":"native","hive":"v1"}[mode]
    root="https://ai-hive.cn/api/openapi/"
    dest=root+expected
    u=urlsplit(base)
    if u.netloc!="ai-hive.cn" or u.scheme!="https" or u.query or u.fragment or any(c.isspace() for c in base):
        raise ValueError
    cause="match" if base in (dest,dest+"/") else "double-version" if "/v1/v1" in u.path or (mode=="anthropic" and u.path.rstrip("/").endswith("/native/v1")) else "operation-in-base" if u.path.rstrip("/").endswith(("/messages","/responses","/chat/completions","/models")) else "prefix-mismatch"
    result={"status":cause,"expected":dest}
    print(json.dumps(result,ensure_ascii=False,indent=2))
except (ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError, OSError):
    sys.exit("输入不符合约定，请对照本技能示例检查参数；未执行网络操作。")
