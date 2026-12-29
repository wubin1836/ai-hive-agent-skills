"""Read-only audit for disjoint segments of one count-based rate. No plotting."""
import json
import sys
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path


def number(value, field):
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Decimal)):
        raise ValueError(field + ": expected a nonnegative integer count")
    try:
        n = Decimal(str(value))
    except InvalidOperation:
        raise ValueError(field + ": invalid number")
    if not n.is_finite() or n < 0 or n != n.to_integral_value() or n > 10**18:
        raise ValueError(field + ": expected integer count in [0, 10^18]")
    return n


def percent(n, d):
    if d == 0:
        return None
    with localcontext() as ctx:
        ctx.prec = 50
        return format((100 * n / d).quantize(Decimal("0.0001")), "f")


def audit(doc):
    if not isinstance(doc, dict):
        raise ValueError("root must be an object")
    if set(doc) - {"metric", "cohort", "unit", "period", "segments_disjoint", "rows"}:
        raise ValueError("unsupported root fields")
    scope = {}
    for field in ("metric", "cohort", "unit", "period"):
        v = doc.get(field)
        if not isinstance(v, str) or not v.strip():
            raise ValueError(field + ": required nonempty string")
        scope[field] = v
    if doc.get("segments_disjoint") is not True:
        raise ValueError("confirm disjoint segments before pooling")
    rows = doc.get("rows")
    if not isinstance(rows, list) or not rows or len(rows) > 10000:
        raise ValueError("rows must contain 1..10000 segments")
    seen, result = set(), []
    # Integers avoid context-dependent rounding while summing.
    total_n = total_d = 0
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("row must be an object")
        if set(row) - {"id", "numerator", "denominator", "metric", "cohort", "unit", "period"}:
            raise ValueError("unsupported row fields")
        rid = row.get("id")
        if not isinstance(rid, str) or not rid.strip() or rid in seen:
            raise ValueError("missing or duplicate row id")
        seen.add(rid)
        for field, value in scope.items():
            if field in row and row[field] != value:
                raise ValueError(rid + ": incompatible " + field)
        n = number(row.get("numerator"), rid + ".numerator")
        d = number(row.get("denominator"), rid + ".denominator")
        if n > d:
            raise ValueError(rid + ": successes cannot exceed opportunities")
        total_n += int(n)
        total_d += int(d)
        result.append({"id": rid, "numerator": str(int(n)), "denominator": str(int(d)),
                       "percent": percent(n, d), "status": "defined" if d else "undefined"})
    return {"status": "computed_under_declared_scope", "scope": scope, "rows": result,
            "aggregate": {"numerator": str(total_n), "denominator": str(total_d),
                          "percent": percent(Decimal(total_n), Decimal(total_d)),
                          "status": "defined" if total_d else "undefined"},
            "limits": "Does not verify source truth, disjointness, sample independence or causality."}


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: python3 -B rate_audit.py INPUT.json")
        doc = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"),
                         parse_float=Decimal, parse_constant=lambda s: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
        result = audit(doc)
        code = 0
    except (OSError, ValueError) as exc:
        result, code = {"status": "invalid", "error": str(exc)}, 2
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
