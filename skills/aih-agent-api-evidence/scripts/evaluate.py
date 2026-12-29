#!/usr/bin/env python3
"""Offline evidence contract checker. Does not call or authenticate any provider."""
import argparse
import json
from pathlib import Path

CAPABILITIES = ("models", "inference", "stream", "tools")

def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result

def load_json(path):
    data = Path(path).read_bytes()
    if len(data) > 2_000_000:
        raise ValueError("input too large")
    return json.loads(data, object_pairs_hook=no_duplicates)

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def evaluate(data):
    if not isinstance(data, dict) or set(data) != {"capabilities"}:
        raise ValueError("expected capabilities object")
    caps = data["capabilities"]
    if not isinstance(caps, dict) or set(caps) - set(CAPABILITIES):
        raise ValueError("unknown capability")
    states = {}
    for name in CAPABILITIES:
        item = caps.get(name)
        if item is None:
            states[name] = {"state": "unknown", "reason": "not provided"}
            continue
        if not isinstance(item, dict):
            raise ValueError("record must be an object")
        observed = item.get("observed", False)
        if type(observed) is not bool:
            raise ValueError("observed must be boolean")
        result = item.get("result", "unknown")
        if result not in ("pass", "fail", "unknown"):
            raise ValueError("invalid result")
        status = item.get("http_status")
        if status is not None and (type(status) is not int or not 100 <= status <= 599):
            raise ValueError("invalid http_status")
        detail = item.get("details", {})
        if not isinstance(detail, dict):
            raise ValueError("details must be an object")
        reason = "not independently observed"
        state = "unknown"
        if observed and nonempty(item.get("evidence_ref")):
            if status == 429:
                state, reason = "wait", "rate limited; follow recorded Retry-After"
            elif status in (401, 403):
                state, reason = "fail", "authentication or authorization blocked"
            elif result == "fail" or (status is not None and status >= 400):
                state, reason = "fail", "observed failure"
            elif result == "pass" and status is not None and 200 <= status <= 299:
                checks = {
                    "models": detail.get("parsed_models") is True,
                    "inference": detail.get("nonempty_output") is True,
                    "stream": type(detail.get("delta_events")) is int and detail["delta_events"] > 0 and detail.get("terminal_event") is True,
                    "tools": nonempty(detail.get("tool_call_id")) and detail.get("tool_call_id") == detail.get("tool_result_call_id") and detail.get("final_answer") is True,
                }
                if checks[name]:
                    state, reason = "pass", "evidence fields complete; provenance not authenticated"
                else:
                    reason = "capability-specific evidence incomplete"
            else:
                reason = "missing successful response evidence"
        states[name] = {"state": state, "reason": reason}
    kinds = [v["state"] for v in states.values()]
    overall = "blocked" if "fail" in kinds else ("evidence_complete" if all(v == "pass" for v in kinds) else "incomplete")
    return {"overall": overall, "capabilities": states, "network_requests": 0,
            "limitation": "Checks supplied fields only; not live compatibility or evidence authenticity."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        report = evaluate(load_json(args.input))
    except (ValueError, OSError, TypeError) as exc:
        print(json.dumps({"error": type(exc).__name__, "status": "invalid_input"}))
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["overall"] == "evidence_complete" else 1

if __name__ == "__main__":
    raise SystemExit(main())
