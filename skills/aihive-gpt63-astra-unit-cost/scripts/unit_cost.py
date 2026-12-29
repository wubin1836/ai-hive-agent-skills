"""Compute a same-unit accepted-delivery cost, including failed attempts."""
from decimal import Decimal, localcontext, InvalidOperation, ROUND_HALF_UP
import argparse
import json

def evaluate(call, rework, accepted):
    a,b = [Decimal(str(x)) for x in [call,rework]]
    if not all(x.is_finite() and x>=0 and abs(x.as_tuple().exponent)<=12 and x<10**24 for x in [a,b]):
        raise ValueError("费用须为非负有限数，最多 12 位小数且小于 10^24")
    if type(accepted) is not int or accepted<0:
        raise ValueError("合格件数须为非负整数")
    with localcontext() as ctx:
        ctx.prec=50
        total=a+b
        per=(total/accepted).quantize(Decimal('0.0001'),rounding=ROUND_HALF_UP) if accepted else None
        return {'总成本':format(total,'f'),'合格数':accepted,'每件成本':None if per is None else format(per,'f')}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('call',help='已包含失败及重试的调用费用')
    p.add_argument('rework',help='额外返工成本，需与调用费同单位')
    p.add_argument('accepted',type=int,help='去重合格交付数')
    a=p.parse_args()
    try:
        print(json.dumps(evaluate(a.call,a.rework,a.accepted),ensure_ascii=False))
    except (ValueError,InvalidOperation) as e:
        p.error(str(e))
