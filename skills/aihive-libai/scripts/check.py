"""Offline editorial hints. No network, no model, no authorship inference."""
from collections import Counter
import json, re, sys
from pathlib import Path

def diagnose(t):
    hints=[]
    for i,para in enumerate(t.splitlines(),1):
        for s in re.findall(r'[^。！？!?]+[。！？!?]?',para):
            for label,rule in [
                ("可删的引子",r"值得一提的是|众所周知|不难发现|毋庸置疑|综上所述"),
                ("动作不明",r"赋能|形成闭环|深度融合|全方位|多维度|实现了?对|进行.{0,6}的?优化"),
                ("套式转折",r"不仅.{1,45}更是|在.{1,35}的背景下|既是.{1,35}也是"),
                ("需要证据",r"全面领先|无一例外|绝对可靠|史无前例|一致好评|彻底解决")]:
                m=re.search(rule,s)
                if m:hints.append([i,label,m.group()])
            if len(s.strip())>=55:hints.append([i,"考虑拆句",s.strip()[:22]])
    return hints

patterns={
    "数值与单位":r"(?<!\d)[+-]?\d+(?:,\d{3})*(?:\.\d+)?(?:\s*(?:个百分点|小时|分钟|万元|亿元|公斤|个月|家|万|亿|元|天|日|年|月|人|次|件|台|秒|倍|%|％|kg|km|mm|ml|GB))?",
    "直接引语":r'“[^”]*”|「[^」]*」|"[^"\n]*"',
    "限定与立场":r'并非|尚未|不能|不得|不会|不是|预计|有望|可能|或许|仅限|暂时|最高|最低|至少|至多|最多|不超过|超过|不足|约|仅|未|不|无|已经|一律|全部|必然|一定',
    "型号候选":r'[a-zA-Z][a-zA-Z0-9._-]*\d[a-zA-Z0-9._-]*'
}
def audit(before,after=None):
    if any(not isinstance(t,str) or not t.strip() for t in ([before] if after is None else [before,after])):
        raise ValueError("empty input")
    out={"原稿提示":diagnose(before),"说明":"规则只提示复核，不能判断作者身份、语义一致性或改稿质量。逐句核对主体、条件和对应关系。"}
    if after is None:return out
    out["新稿提示"]=diagnose(after)
    out["请复核"]={}
    for k,pat in patterns.items():
        a,b=[re.findall(pat,t) for t in (before,after)]
        if a!=b:
            out["请复核"][k]={"减少":list((Counter(a)-Counter(b)).elements()),"增加":list((Counter(b)-Counter(a)).elements()),"仅次序不同":Counter(a)==Counter(b)}
    return out
if __name__=="__main__":
    try:
        if len(sys.argv) not in (2,3):raise ValueError()
        print(json.dumps(audit(*(Path(p).read_text(encoding="utf-8-sig") for p in sys.argv[1:])),ensure_ascii=False,indent=2))
    except (OSError,ValueError):
        sys.exit("需要一份原稿，或原稿和改稿两份非空 UTF-8 文本。用法：python3 scripts/check.py 原稿.txt [改稿.txt]")
