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
    import re
    if len(sys.argv)!=2 or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_./:-]{0,149}',sys.argv[1]):
        raise ValueError
    mid=sys.argv[1]
    if '..' in mid or mid.lower().startswith(('sk-','key-','ghp_')): raise ValueError
    result={"providers":{"aihive":{"name":"AI-HIVE","env":["AI_HIVE_API_KEY"],
        "package":"@opencode/ai/providers/openai-compatible",
        "settings":{"baseURL":"https://ai-hive.cn/api/openapi/native/v1"},
        "models":{mid:{"name":mid}}}}}
    print(json.dumps(result,ensure_ascii=False,indent=2))
except (ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError, OSError):
    sys.exit("输入不符合约定，请对照本技能示例检查参数；未执行网络操作。")
