"""Read-only, conservative gate for a proposed personal-context export."""
from datetime import date

def day(value):
    if not isinstance(value, str) or len(value) != 10:
        raise ValueError("date must use YYYY-MM-DD")
    return date.fromisoformat(value)

def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("records"), list):
        raise ValueError("records must be a list")
    as_of = day(data.get("as_of"))
    seen = set()
    rows = []
    for r in data["records"]:
        if not isinstance(r, dict):
            raise ValueError("each record must be an object")
        rid = r.get("id")
        if not isinstance(rid, str) or not rid.strip() or rid in seen:
            raise ValueError("record id missing or duplicated")
        seen.add(rid)
        if not isinstance(r.get("statement"), str) or not r["statement"].strip():
            raise ValueError("statement must be nonempty text")
        if r.get("kind") not in ("fact", "preference", "inference"):
            raise ValueError("invalid record kind")
        if r.get("sensitivity") not in ("ordinary", "private", "secret"):
            raise ValueError("invalid sensitivity")
        if r.get("consent") not in ("approved", "local_only", "public", "unknown"):
            raise ValueError("invalid consent")
        if type(r.get("revoked")) is not bool:
            raise ValueError("revoked must be boolean")
        source = r.get("source_id")
        if source is not None and not isinstance(source, str):
            raise ValueError("source_id must be text or null")
        expiry = None if r.get("expires_at") is None else day(r["expires_at"])
        reasons = []
        action = "include"
        if r["revoked"] or r["sensitivity"] == "secret" or (expiry is not None and expiry < as_of):
            action = "exclude"
            if r["revoked"]: reasons.append("revoked")
            if r["sensitivity"] == "secret": reasons.append("secret")
            if expiry is not None and expiry < as_of: reasons.append("expired")
        else:
            if not source or not source.strip(): reasons.append("missing_source")
            if r["kind"] == "inference": reasons.append("unconfirmed_inference")
            if r["sensitivity"] != "ordinary": reasons.append("private_manual_review")
            if r["consent"] != "approved": reasons.append("task_specific_consent_required")
            if expiry is None: reasons.append("missing_expiry")
            if reasons: action = "hold"
        rows.append({"id":rid, "action":action, "reasons":reasons})
    return {"valid":True, "as_of":as_of.isoformat(), "records":rows,
            "include":[r["id"] for r in rows if r["action"] == "include"],
            "hold":[r["id"] for r in rows if r["action"] == "hold"],
            "exclude":[r["id"] for r in rows if r["action"] == "exclude"],
            "upload_performed":False, "semantic_secret_scan":False}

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
