#!/usr/bin/env python3
"""Read-only exact dimensional conversion. Never estimates from an image."""
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP, localcontext

FACTORS = {"mm": Decimal("1"), "cm": Decimal("10"), "m": Decimal("1000"), "in": Decimal("25.4")}

def convert(value, unit):
    if unit not in FACTORS:
        raise ValueError("unit must be mm, cm, m, or in")
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,6})?", value):
        raise ValueError("provide an unambiguous decimal with at most 6 decimal places")
    with localcontext() as ctx:
        ctx.prec = 40
        number = Decimal(value)
        if not Decimal(0) < number <= Decimal(1000000):
            raise ValueError("value must be greater than 0 and at most 1000000")
        mm = number * FACTORS[unit]
        result = {}
        for key, factor in FACTORS.items():
            exact = mm / factor
            rounded = exact.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
            # Do not silently turn a positive measurement into zero on a label.
            if rounded == 0 and exact > 0:
                result[key] = format(exact.quantize(Decimal("0.000000000001"), rounding=ROUND_HALF_UP), "f")
            else:
                result[key] = format(rounded, "f")
        return result

if __name__ == "__main__":
    try:
        if len(sys.argv) != 3:
            raise ValueError("usage: measurements.py VALUE UNIT")
        print(json.dumps({"input":sys.argv[1],"unit":sys.argv[2],"converted":convert(*sys.argv[1:]),"rounding":"Normally 6 decimal places, half-up. Very small results use 12 to avoid false zero; choose a smaller unit if the platform cannot display them. Input must be a real measurement."},ensure_ascii=False))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
