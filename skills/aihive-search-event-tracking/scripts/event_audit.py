#!/usr/bin/env python3
"""Validate explicit event contracts and JSONL logs offline, without echoing values."""
import argparse
import json
import math
from collections import Counter
from datetime import datetime
from pathlib import Path

TYPES={"string","number","integer","boolean","object","array","null","datetime"}

def check_contract(doc):
    if not isinstance(doc,dict) or not isinstance(doc.get("events"),dict) or not doc["events"]:
        raise ValueError("events必须是非空对象")
    for name,spec in doc["events"].items():
        if not isinstance(name,str) or not name or not isinstance(spec,dict):
            raise ValueError("事件名称或定义非法")
        required,optional=spec.get("required",{}),spec.get("optional",{})
        if not isinstance(required,dict) or not isinstance(optional,dict) or set(required)&set(optional):
            raise ValueError("required/optional必须是无重叠对象")
        for field,kind in {**required,**optional}.items():
            if not isinstance(field,str) or not field or kind not in TYPES:
                raise ValueError("字段类型不支持")
        if "allow_extra" in spec and not isinstance(spec["allow_extra"],bool):
            raise ValueError("allow_extra必须为布尔值")
        enums=spec.get("enums",{})
        if not isinstance(enums,dict):
            raise ValueError("enums必须为对象")
        for field,values in enums.items():
            if field not in {**required,**optional} or not isinstance(values,list) or not values:
                raise ValueError("enum必须指向已定义字段并包含候选值")
    expectations=doc.get("expectations",[])
    if not isinstance(expectations,list):
        raise ValueError("expectations必须是数组")
    seen=set()
    for spec in expectations:
        if not isinstance(spec,dict) or not isinstance(spec.get("case_id"),str) or not spec["case_id"] or spec.get("event") not in doc["events"]:
            raise ValueError("期待事件必须有已定义event和非空case_id")
        minimum,maximum=spec.get("min",1),spec.get("max")
        if type(minimum) is not int or minimum<0 or (maximum is not None and (type(maximum) is not int or maximum<minimum)):
            raise ValueError("min/max需为合法非负整数")
        pair=(spec["case_id"],spec["event"])
        if pair in seen:
            raise ValueError("重复期待用例")
        seen.add(pair)
    identity=doc.get("identity_field","event_id")
    if not isinstance(identity,str) or not identity:
        raise ValueError("identity_field必须为字段名")
    return doc

def has_type(value,kind):
    if kind=="datetime":
        if not isinstance(value,str):
            return False
        try:
            parsed=datetime.fromisoformat(value.replace("Z","+00:00"))
            return parsed.tzinfo is not None and parsed.utcoffset() is not None
        except ValueError:
            return False
    if kind=="number":
        # Python integers are finite even when converting them to float would overflow.
        return type(value) is int or (type(value) is float and math.isfinite(value))
    return {"string":lambda: isinstance(value,str),"integer":lambda:type(value) is int,"boolean":lambda:type(value) is bool,"object":lambda:isinstance(value,dict),"array":lambda:isinstance(value,list),"null":lambda:value is None}[kind]()

def audit(doc,lines):
    check_contract(doc)
    issues,seen,counts,observed=[],{},Counter(),Counter()
    total,valid=0,0
    def issue(code,line,field=None,first_line=None):
        record={"code":code,"line":line,"message":"请对照事件契约检查该字段/记录；原始值未写入报告。"}
        if field is not None:
            record["field"]=field
        if first_line is not None:
            record["first_line"]=first_line
        issues.append(record)
    for number,text in enumerate(lines,1):
        if not text.strip():
            continue
        total+=1
        if len(text.encode("utf-8")) > 1024 * 1024:
            issue("row-too-large",number)
            continue
        try:
            row=json.loads(text,parse_constant=lambda x: (_ for _ in ()).throw(ValueError("nonfinite")))
            stack=[(row,0)]
            while stack:
                node,depth=stack.pop()
                if depth>128 or (isinstance(node,float) and not math.isfinite(node)):
                    raise ValueError("嵌套过深或非有限值")
                if isinstance(node,dict):
                    stack.extend((v,depth+1) for v in node.values())
                elif isinstance(node,list):
                    stack.extend((v,depth+1) for v in node)
        except (ValueError,RecursionError):
            issue("invalid-json",number)
            continue
        if not isinstance(row,dict):
            issue("row-not-object",number)
            continue
        event=row.get("event")
        if not isinstance(event,str) or event not in doc["events"]:
            issue("unknown-event",number,"event")
            continue
        spec=doc["events"][event]
        required,optional=spec.get("required",{}),spec.get("optional",{})
        fields={**required,**optional}
        start=len(issues)
        for field in required:
            if field not in row:
                issue("missing-field",number,field)
        for field,kind in fields.items():
            if field in row and not has_type(row[field],kind):
                issue("wrong-type",number,field)
        for field,values in spec.get("enums",{}).items():
            if field in row and not any(type(row[field]) is type(v) and row[field]==v for v in values):
                issue("enum-mismatch",number,field)
        if spec.get("allow_extra",False) is False:
            for field in set(row)-set(fields)-{"event","case_id"}:
                issue("unexpected-field",number,field)
        key=doc.get("identity_field","event_id")
        if key in row:
            value=row[key]
            if not isinstance(value,str) or not value.strip():
                issue("invalid-identity",number,key)
            elif value in seen:
                issue("duplicate-identity",number,key,seen[value])
            else:
                seen[value]=number
        case=row.get("case_id")
        if case is not None and not isinstance(case,str):
            issue("invalid-case-id",number,"case_id")
        if isinstance(case,str):
            observed[(case,event)]+=1
        if len(issues)==start:
            valid+=1
            if isinstance(case,str):
                counts[(case,event)]+=1
    coverage=[]
    for expected in doc.get("expectations",[]):
        key=(expected["case_id"],expected["event"])
        n=counts[key]
        maximum=expected.get("max")
        passed=n>=expected.get("min",1) and (maximum is None or n<=maximum)
        coverage.append({**expected,"valid_observed":n,"raw_observed":observed[key],"passed":passed})
    return {"scope":"provided-jsonl-only","total_rows":total,"valid_rows":valid,"invalid_rows":total-valid,"issues":issues,"expectation_results":coverage,"missing_event_inference":"仅按显式expectations判断；未提供时不推断漏报","raw_values_in_report":False}

def write_artifacts(doc,lines,output):
    report=audit(doc,lines)
    dest=Path(output)
    dest.mkdir(parents=True,exist_ok=False)
    (dest/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    text=["# 埋点契约与离线日志验收","",f"读取 {report['total_rows']} 行，合法 {report['valid_rows']} 行，异常 {report['invalid_rows']} 行。","",report["missing_event_inference"],""]
    text += [f"- L{i['line']} {i['code']}（字段名见JSON报告；不回显值）" for i in report["issues"]]
    text += ["",f"显式用例通过 {sum(e['passed'] for e in report['expectation_results'])}/{len(report['expectation_results'])}。","未访问网络、线上埋点或分析账号。"]
    (dest/"report.md").write_text("\n".join(text)+"\n",encoding="utf-8")
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--contract",required=True)
    p.add_argument("--events",required=True)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    try:
        if Path(a.contract).stat().st_size > 5*1024*1024 or Path(a.events).stat().st_size > 20*1024*1024:
            raise ValueError("契约上限5MiB，日志上限20MiB；请分批")
        doc=json.loads(Path(a.contract).read_text(encoding="utf-8-sig"))
        lines=Path(a.events).read_text(encoding="utf-8-sig").splitlines()
        report=write_artifacts(doc,lines,a.output)
    except (OSError,ValueError,TypeError,RecursionError) as exc:
        p.exit(2,f"失败：{exc}\n")
    print(f"已生成离线验收报告：{report['valid_rows']}/{report['total_rows']}行合法；{Path(a.output).resolve()}")

if __name__=="__main__":
    main()
