"""Descriptive paired scores only; no causal or significance claim."""
import math
from statistics import mean

def number(value, label, maximum=None):
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise ValueError(label+" must be finite nonnegative number")
    if maximum is not None and value > maximum:
        raise ValueError(label+" out of range")
    return value

def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("pairs"), list):
        raise ValueError("pairs must be a list")
    seen=set(); included=[]; excluded=[]; score=[]; seconds=[]
    for p in data["pairs"]:
        if not isinstance(p, dict): raise ValueError("each pair must be object")
        pid=p.get("id")
        if not isinstance(pid,str) or not pid.strip() or pid in seen:
            raise ValueError("pair id missing or duplicated")
        seen.add(pid)
        vals={}
        for arm in ("a","b"):
            r=p.get(arm)
            if r is None:
                vals[arm]=None
                continue
            if not isinstance(r,dict): raise ValueError("arm must be object or null")
            vals[arm]=(number(r.get("score"),"score",100),number(r.get("seconds"),"seconds"))
        if vals["a"] is None or vals["b"] is None:
            excluded.append({"id":pid,"reason":"missing_arm"}); continue
        included.append(pid)
        score.append(vals["b"][0]-vals["a"][0])
        seconds.append(vals["a"][1]-vals["b"][1])
    return {"valid":True,"included":included,"excluded":excluded,
            "n":len(included),"mean_score_delta_B_minus_A":mean(score) if score else None,
            "mean_time_saved_seconds_A_minus_B":mean(seconds) if seconds else None,
            "wins":sum(x>0 for x in score),"ties":sum(x==0 for x in score),
            "losses":sum(x<0 for x in score),
            "warnings":["descriptive_only","no_causal_or_significance_claim","missingness_can_bias_comparison"],
            "blindness_verified":False}

import json
import sys

def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: check.py INPUT.json")
        with open(sys.argv[1], encoding="utf-8") as f:
            data = json.load(f)
        result = check(data)
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
