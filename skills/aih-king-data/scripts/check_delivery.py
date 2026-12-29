#!/usr/bin/env python3
"""只读核对交接记录/工件哈希，不执行命令、联网或判断授权真实性。"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath


class Invalid(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise Invalid(message)


def confined(root, name):
    require(isinstance(name, str) and name.strip(), '文件路径缺失')
    p = PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts and '\\' not in name,
            '只接受工件根目录内的相对路径')
    current = root
    for part in p.parts:
        current = current / part
        require(not current.is_symlink(), '不接受符号链接工件')
    try:
        current.resolve().relative_to(root.resolve())
    except ValueError:
        raise Invalid('工件路径越界')
    require(current.is_file(), '工件不存在或不是普通文件')
    require(current.stat().st_size > 0, '工件为空')
    return current


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def verify(record, contract, root):
    require(isinstance(record, dict), '记录必须为对象')
    require(record.get('skill') == contract['skill'], 'skill 不匹配')
    mode = record.get('mode')
    require(mode in contract['modes'], '未知模式')
    target = contract['modes'][mode]
    require(record.get('status') in ['draft', 'blocked', 'ready_for_review'], '非法交接状态')
    require(isinstance(record.get('task'), str) and record['task'].strip(), '任务描述缺失')
    require(isinstance(record.get('remaining'), list) and all(isinstance(x, str) and x.strip() for x in record['remaining']), 'remaining 必须为非空描述的列表')
    require(isinstance(record.get('artifacts'), list), 'artifacts 必须为列表')
    require(isinstance(record.get('checks'), list), 'checks 必须为列表')
    roles, paths, ids = set(), set(), set()
    for item in record['artifacts']:
        require(isinstance(item, dict), '非法工件对象')
        role = item.get('role')
        require(role in target['outputs'], '未知工件角色')
        require(role not in roles, '工件角色重复')
        path = confined(root, item.get('path'))
        require(str(path.resolve()) not in paths, '同一文件不能冒充多个工件')
        require(item.get('sha256') == sha(path), '工件哈希不匹配')
        roles.add(role); paths.add(str(path.resolve()))
    passed = set()
    for item in record['checks']:
        require(isinstance(item, dict), '非法检查对象')
        cid = item.get('id')
        require(cid in target['checks'], '未知检查ID')
        require(cid not in ids, '检查ID重复')
        ids.add(cid)
        require(item.get('result') in ['pass', 'fail', 'not_run'], '非法检查结果')
        if item['result'] != 'not_run':
            require(isinstance(item.get('observation'), str) and item['observation'].strip(), '已检查项需要实际观察')
            evidence = confined(root, item.get('evidence_path'))
            require(item.get('evidence_sha256') == sha(evidence), '证据哈希不匹配')
        if item['result'] == 'pass':
            passed.add(cid)
    missing = sorted(set(target['outputs']) - roles)
    pending = sorted(set(target['checks']) - passed)
    if record['status'] == 'ready_for_review':
        require(not missing and not pending and not record['remaining'], '仍有缺件、失败、未测或未完成项，不能标 ready_for_review')
    elif record['status'] == 'blocked':
        require(bool(record['remaining']), 'blocked 必须说明阻断原因')
    return dict(contract_consistent=True, status=record['status'], missing_outputs=missing,
                checks_not_passed=pending, evidence_authenticity='not_evaluated',
                task_quality='requires_human_or_host_review',
                authorization='not_granted_by_this_checker', external_actions_executed=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('record', type=Path)
    parser.add_argument('artifact_root', type=Path)
    parser.add_argument('--contract', type=Path, default=Path(__file__).resolve().parents[1] / 'assets/delivery-contract.json')
    args = parser.parse_args()
    try:
        # 根目录由调用者明确指定；不扫描其它目录、不读取环境变量。
        require(args.artifact_root.is_dir(), '工件根目录不存在')
        result = verify(json.loads(args.record.read_text(encoding='utf-8')),
                        json.loads(args.contract.read_text(encoding='utf-8')),
                        args.artifact_root.resolve())
    except (Invalid, OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps(dict(contract_consistent=False, error=str(exc)), ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
