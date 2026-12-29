#!/usr/bin/env python3
"""Generate conflict-aware UTM URLs from a CSV, without fetching any URL."""
import argparse
import csv
import io
import json
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qsl,urlencode,urlsplit,urlunsplit

FIELDS=("utm_source","utm_medium","utm_campaign","utm_term","utm_content","utm_id")
REQUIRED=("url","utm_source","utm_medium","utm_campaign")

def safe_cell(value):
    value=str(value)
    stripped=value.lstrip()
    return "'"+value if stripped.startswith(("=","+","-","@")) or value.startswith(("\t","\r","\n")) else value

def generate(row,replace_existing=False):
    raw=(row.get("url") or "").strip()
    if any(ord(c)<=32 for c in raw):
        raise ValueError("URL含空白或控制字符")
    parts=urlsplit(raw)
    if parts.scheme not in {"http","https"} or not parts.hostname or parts.username is not None or parts.password is not None:
        raise ValueError("需要无用户名密码的HTTP(S)绝对URL")
    if parts.port is not None and not 1<=parts.port<=65535:
        raise ValueError("URL端口非法")
    values={k:(row.get(k) or "").strip() for k in FIELDS if (row.get(k) or "").strip()}
    if any(not values.get(k) for k in REQUIRED if k!="url"):
        raise ValueError("缺少非空utm_source、utm_medium或utm_campaign")
    pairs=parse_qsl(parts.query,keep_blank_values=True,strict_parsing=False)
    existing={}
    for k,v in pairs:
        if k.lower().startswith("utm_"):
            existing.setdefault(k.lower(),[]).append((k,v))
    conflicts=[]
    for k,entries in existing.items():
        if len(entries)>1:
            conflicts.append(k+":duplicate")
        if k in values and (len(entries)!=1 or entries[0][1]!=values[k] or entries[0][0]!=k):
            conflicts.append(k+":existing-value-or-case")
    if conflicts and not replace_existing:
        raise ValueError("现存UTM冲突："+", ".join(sorted(set(conflicts)))+"；需人工确认后使用--replace-existing")
    merged=[]
    for k,v in pairs:
        normalized=k.lower()
        if normalized in values:
            continue
        if replace_existing and normalized in existing and len(existing[normalized])>1:
            raise ValueError("未提供替换值的重复UTM参数："+normalized)
        merged.append((k,v))
    merged.extend(values.items())
    return urlunsplit((parts.scheme,parts.netloc,parts.path,urlencode(merged),parts.fragment)),conflicts

def process_csv(source,replace_existing=False):
    if len(source.encode("utf-8")) > 10*1024*1024:
        raise ValueError("CSV超过10MiB；请分批")
    reader=csv.DictReader(io.StringIO(source))
    headers=reader.fieldnames
    if not headers or len(headers)!=len(set(headers)) or not set(REQUIRED)<=set(headers):
        raise ValueError("CSV表头必须唯一，并含url、utm_source、utm_medium、utm_campaign")
    rows=list(reader)
    identities=[(r.get("id") or str(i)).strip() for i,r in enumerate(rows,2)]
    duplicates={k for k,n in Counter(identities).items() if n>1}
    results=[]
    for number,(row,identity) in enumerate(zip(rows,identities),2):
        item={"row":number,"id":identity,"url":"","status":"error","message":""}
        try:
            if None in row or any(v is None for v in row.values()):
                raise ValueError("列数与表头不一致")
            if not identity or identity in duplicates:
                raise ValueError("行ID为空或重复")
            url,conflicts=generate(row,replace_existing)
            item.update(url=url,status="ok",message="已按明确替换选项处理冲突" if conflicts else "")
        except (ValueError,TypeError) as exc:
            item["message"]=str(exc)
        results.append(item)
    return {"scope":"local-url-generation-no-network","total_rows":len(results),"ok_rows":sum(r["status"]=="ok" for r in results),"rows":results,"replace_existing":replace_existing,"not_performed":["URL可达性请求","短链创建","链接分发","分析平台取数或归因验证"]}

def write_artifacts(source,output,replace_existing=False):
    report=process_csv(source,replace_existing)
    dest=Path(output)
    dest.mkdir(parents=True,exist_ok=False)
    (dest/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (dest/"links.csv").open("w",encoding="utf-8",newline="") as stream:
        w=csv.writer(stream)
        w.writerow(["row","id","status","url","message"])
        for row in report["rows"]:
            w.writerow([safe_cell(row[k]) for k in ["row","id","status","url","message"]])
    text=["# UTM链接生成结果","",f"共 {report['total_rows']} 行；成功 {report['ok_rows']} 行。","失败行见links.csv；没有向任何URL发送请求。","", "CSV危险开头单元格加单引号防公式执行；原始ID保留于JSON。"]
    (dest/"report.md").write_text("\n".join(text)+"\n",encoding="utf-8")
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",required=True)
    p.add_argument("--output",required=True)
    p.add_argument("--replace-existing",action="store_true",help="仅在确认替换已有UTM参数后使用")
    a=p.parse_args()
    try:
        if Path(a.input).stat().st_size > 10*1024*1024:
            raise ValueError("CSV超过10MiB；请分批")
        report=write_artifacts(Path(a.input).read_text(encoding="utf-8-sig"),a.output,a.replace_existing)
    except (OSError,ValueError,csv.Error) as exc:
        p.exit(2,f"失败：{exc}\n")
    print(f"成功 {report['ok_rows']}/{report['total_rows']} 行；结果：{Path(a.output).resolve()}")

if __name__=="__main__":
    main()
