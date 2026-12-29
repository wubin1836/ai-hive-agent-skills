"""Check integer-second shot boundaries. No network or media generation."""
import argparse
import json

def check(duration, intervals):
    if type(duration) is not int or not 3 <= duration <= 45:
        raise ValueError("总长应为 3 至 45 的整数秒；实际可用值另查所选线路。")
    if not intervals:
        raise ValueError("至少输入一个镜头")
    cursor = 0
    cuts = []
    for i, item in enumerate(intervals, 1):
        if len(item)!=2 or any(type(x) is not int for x in item):
            raise ValueError(f"第 {i} 镜必须是两个整数秒")
        a,b=item
        if a != cursor:
            problem = '重叠或逆序' if a < cursor else '空档'
            raise ValueError(f"第 {i} 镜起点有{problem}，应为 {cursor}，实际 {a}")
        if b<=a or b>duration:
            raise ValueError(f"第 {i} 镜时长非正或越过片尾")
        cuts.append(b-a)
        cursor=b
    if cursor!=duration:
        raise ValueError(f"片尾还差 {duration-cursor} 秒")
    return {'总长':duration,'各镜秒数':cuts,'仅检查时间轴':True}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('duration',type=int)
    p.add_argument('shots',nargs='+',help='左闭右开，如 0:6 6:18')
    a=p.parse_args()
    try:
        print(json.dumps(check(a.duration,[[int(v) for v in t.split(':')] for t in a.shots]),ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
