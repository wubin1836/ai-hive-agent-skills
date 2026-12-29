"""Compare two explicitly selected local skill folders, without executing code."""
from pathlib import Path
from hashlib import sha256
from stat import S_ISREG,S_ISDIR
import argparse
import json
def inspect(d):
    path=Path(d)
    entry=path/'SKILL.md'
    if path.is_symlink() or not path.is_dir() or entry.is_symlink() or not entry.is_file():
        raise ValueError('请选择真实技能目录，根层需含常规 SKILL.md')
    digest={}
    pending=[path]
    n=total=0
    while pending:
        folder=pending.pop()
        for f in sorted(folder.iterdir()):
            n+=1
            st=f.lstat()
            if n>1500:raise ValueError('条目超过本地小包限制')
            if f.name.startswith('.') or f.is_symlink():
                raise ValueError('包含隐藏项或链接，停止比对；请使用干净副本')
            if S_ISDIR(st.st_mode):
                pending.append(f)
            elif S_ISREG(st.st_mode):
                total+=st.st_size
                if total>32*1024*1024: raise ValueError('只比较 32 MiB 以内的包')
                digest[f.relative_to(path).as_posix()]=sha256(f.read_bytes()).hexdigest()
            else:
                raise ValueError('含特殊文件，停止比对')
    return digest

def compare(a,b):
    a,b=inspect(a),inspect(b)
    return {'仅左侧':sorted(a.keys()-b.keys()),'仅右侧':sorted(b.keys()-a.keys()),
        '内容不同':sorted(k for k in a.keys()&b.keys() if a[k]!=b[k])}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('left')
    p.add_argument('right')
    args=p.parse_args()
    try:print(json.dumps(compare(args.left,args.right),ensure_ascii=False))
    except (OSError,ValueError) as e:p.error(str(e))
