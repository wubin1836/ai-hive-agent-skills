"""Offline X post ledger filter; does not fetch, score popularity or verify people."""
from datetime import datetime
from urllib.parse import urlsplit
import re

def stamp(value):
    if not isinstance(value,str): raise ValueError("timestamp must be ISO text")
    dt=datetime.fromisoformat(value.replace("Z","+00:00"))
    if dt.tzinfo is None or dt.utcoffset() is None: raise ValueError("timezone required")
    return dt

def check(data):
    if not isinstance(data,dict): raise ValueError("object required")
    start=stamp(data.get("window_start")); end=stamp(data.get("window_end"))
    if start>=end: raise ValueError("window_start must precede window_end")
    handles=data.get("verified_handles")
    posts=data.get("posts")
    if not isinstance(handles,list) or not all(isinstance(h,str) and re.fullmatch(r"[A-Za-z0-9_]{1,15}",h) for h in handles):
        raise ValueError("invalid handles")
    if not isinstance(posts,list): raise ValueError("posts must be a list")
    allowed={h.lower() for h in handles}; index={}
    for p in posts:
        if not isinstance(p,dict): raise ValueError("post must be object")
        pid=p.get("id"); origin=p.get("origin_id")
        if not isinstance(pid,str) or not pid.isascii() or not pid.isdigit() or pid in index:
            raise ValueError("invalid or duplicate post id")
        if not isinstance(origin,str) or not origin.isascii() or not origin.isdigit():
            raise ValueError("invalid origin id")
        if not isinstance(p.get("author"),str): raise ValueError("author must be text")
        index[pid]=p
    def issue(p):
        if p["author"].lower() not in allowed: return "unverified_author"
        url=p.get("url")
        if not isinstance(url,str): return "invalid_url"
        u=urlsplit(url)
        if u.scheme!="https" or u.hostname not in ("x.com","twitter.com","www.x.com","www.twitter.com") or u.username or u.password or u.port:
            return "invalid_url"
        if u.path.rstrip("/").lower() != ("/"+p["author"]+"/status/"+p["id"]).lower():
            return "url_identity_mismatch"
        if p.get("published_at") is None: return "unknown_publish_time"
        try: dt=stamp(p["published_at"])
        except (ValueError,TypeError): return "invalid_publish_time"
        if not start<=dt<end: return "outside_window"
        return None
    included=[]; duplicates=[]; held=[]
    for pid,p in sorted(index.items(),key=lambda kv:int(kv[0])):
        reason=issue(p)
        if reason: held.append({"id":pid,"reason":reason}); continue
        if p["origin_id"]==pid:
            included.append(pid); continue
        origin=index.get(p["origin_id"])
        if origin is None or origin["origin_id"]!=origin["id"]:
            held.append({"id":pid,"reason":"missing_canonical_origin"}); continue
        reason=issue(origin)
        if reason:
            held.append({"id":pid,"reason":"origin_"+reason}); continue
        duplicates.append({"id":pid,"origin_id":origin["id"]})
    return {"valid":True,"included":included,"duplicates":duplicates,"held":held,
            "fetched":False,"identities_live_verified":False,"popularity_ranked":False}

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
