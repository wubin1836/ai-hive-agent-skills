#!/usr/bin/env python3
"""Offline rubric aggregation; cannot establish evidence authenticity."""
import argparse
import json
import math
from pathlib import Path

def number(value, low=None, high=None):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("finite numeric value required")
    if low is not None and value < low or high is not None and value > high:
        raise ValueError("value outside range")
    return value

def score(data):
    if not isinstance(data, dict):
        raise ValueError("object required")
    threshold = number(data.get("threshold", 0.8), 0, 1)
    items = data.get("criteria")
    if not isinstance(items, list) or not items:
        raise ValueError("nonempty criteria required")
    ids, unknown, failures = set(), [], []
    total = weighted = 0.0
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("criterion must be an object")
        ident = item.get("id")
        if not isinstance(ident, str) or not ident.strip() or ident in ids:
            raise ValueError("unique nonempty criterion id required")
        ids.add(ident)
        critical = item.get("critical")
        observed = item.get("observed")
        if type(critical) is not bool or type(observed) is not bool:
            raise ValueError("critical and observed must be boolean")
        weight = number(item.get("weight"))
        if weight <= 0:
            raise ValueError("positive weight required")
        value = item.get("score")
        if value is not None:
            number(value, 0, 1)
        evidence = item.get("evidence_ref")
        total += weight
        if not observed or value is None or not isinstance(evidence, str) or not evidence.strip():
            unknown.append(ident)
            continue
        weighted += weight * value
        if critical and value < 1:
            failures.append(ident)
    if not math.isfinite(total) or not math.isfinite(weighted):
        raise ValueError("numeric overflow")
    average = None if unknown else weighted / total
    decision = "blocked" if failures else ("incomplete" if unknown else ("pass" if average >= threshold else "fail"))
    return {"decision": decision, "weighted_score": average, "threshold": threshold,
            "critical_failures": failures, "not_tested": unknown,
            "limitation": "User-supplied evidence and scores; no live execution or authenticity check."}

def unique_object(pairs):
    data = {}
    for k, v in pairs:
        if k in data:
            raise ValueError("duplicate JSON key")
        data[k] = v
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        raw = args.input.read_bytes()
        if len(raw) > 2_000_000:
            raise ValueError("input too large")
        report = score(json.loads(raw, object_pairs_hook=unique_object))
    except (ValueError, OSError, TypeError) as exc:
        print(json.dumps({"error": type(exc).__name__, "status": "invalid_input"}))
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["decision"] == "pass" else 1

if __name__ == "__main__":
    raise SystemExit(main())
