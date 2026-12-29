"""Decimal estimates for supplied rates; no current prices or provisioning."""
from decimal import Decimal, ROUND_CEILING, InvalidOperation
import json
import sys

def num(value):
    n=Decimal(str(value))
    if not n.is_finite() or n<0:raise ValueError('finite nonnegative value required')
    return n

def analyze(data):
    seconds=num(data['seconds']);quantum=num(data['billing_seconds'])
    if not quantum:raise ValueError('billing_seconds must be positive')
    hourly=num(data['hourly_rate']);fixed=num(data.get('fixed_fees',0))
    reserve=num(data.get('reserve_fraction',0));ceiling=num(data['budget'])
    billable=(seconds/quantum).to_integral_value(rounding=ROUND_CEILING)*quantum
    # Multiply before dividing to avoid a repeating fractional-hour intermediate.
    compute=(billable*hourly)/Decimal(3600)
    total=(compute+fixed)*(Decimal(1)+reserve)
    return {'currency':data['currency'],'billable_seconds':str(billable),'compute_cost':str(compute),
            'fixed_fees':str(fixed),'estimate_with_reserve':str(total),'within_budget':total<=ceiling,
            'price_source':data['price_source'],'provisioned':False,
            'limits':'Only supplied fees included; tax/storage/transfer must be included by caller where applicable.'}

if __name__ == '__main__':
    try:print(json.dumps(analyze(json.load(sys.stdin)),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError,InvalidOperation) as exc:
        print(json.dumps({'error':str(exc)}));sys.exit(2)
