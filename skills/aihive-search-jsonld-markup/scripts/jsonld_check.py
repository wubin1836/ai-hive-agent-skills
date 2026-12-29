#!/usr/bin/env python3
"""Build limited JSON-LD or inspect saved HTML/JSON without network access."""
import argparse
import json
import math
import re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = {
    "Organization": {"name","description","url","logo"},
    "Product": {"name","description","url","sku"},
    "WebPage": {"name","description","url"},
    "Article": {"headline","description","url","datePublished","dateModified"},
}
URL_FIELDS = {"url","logo"}

def strict_json(source):
    if len(source.encode("utf-8")) > 5 * 1024 * 1024:
        raise ValueError("JSON超过5MiB")
    def reject_constant(value):
        raise ValueError("JSON不允许NaN/Infinity")
    try:
        value = json.loads(source, parse_constant=reject_constant)
    except (ValueError, RecursionError) as exc:
        raise ValueError("JSON格式非法、含非有限值或嵌套过深") from exc
    stack = [(value, 0)]
    while stack:
        node, depth = stack.pop()
        if depth > 128:
            raise ValueError("JSON嵌套超过128层")
        if isinstance(node, dict):
            stack.extend((v, depth + 1) for v in node.values())
        elif isinstance(node, list):
            stack.extend((v, depth + 1) for v in node)
        elif isinstance(node, float) and not math.isfinite(node):
            raise ValueError("JSON数值超出有限范围")
    return value

def safe_url(value):
    if not isinstance(value, str) or any(ord(c) <= 32 for c in value):
        return False
    try:
        parts = urlsplit(value)
        return parts.scheme in {"http","https"} and bool(parts.hostname) and parts.username is None and parts.password is None and (parts.port is None or 1 <= parts.port <= 65535)
    except ValueError:
        return False

def build(doc):
    if not isinstance(doc, dict) or doc.get("type") not in FIELDS:
        raise ValueError("type仅支持Organization、Product、WebPage、Article")
    kind, facts = doc["type"], doc.get("facts")
    if not isinstance(facts, dict) or set(facts) - FIELDS[kind]:
        raise ValueError("facts含未知字段或不是对象")
    required = "headline" if kind == "Article" else "name"
    if required not in facts:
        raise ValueError("缺少主名称字段")
    for field, value in facts.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError("事实字段必须是非空字符串：" + field)
        if field in URL_FIELDS and not safe_url(value):
            raise ValueError("需要无凭据的HTTP(S) URL：" + field)
        if field in {"datePublished","dateModified"}:
            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                    raise ValueError("日期形状非法")
                date.fromisoformat(value)
            except ValueError as exc:
                raise ValueError("日期只支持YYYY-MM-DD：" + field) from exc
    return {"@context":"https://schema.org", "@type":kind, **facts}

class Scripts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.blocks, self.current, self.line = [], None, 1
    def handle_starttag(self, tag, attrs):
        if tag == "script" and (dict(attrs).get("type") or "").split(";")[0].strip().lower() == "application/ld+json":
            self.current, self.line = [], self.getpos()[0]
    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)
    def handle_endtag(self, tag):
        if tag == "script" and self.current is not None:
            self.blocks.append((self.line, "".join(self.current)))
            self.current = None

def inspect(values, page_text=None):
    issues, facts, definitions, references = [], [], {}, []
    def issue(code, path, message, severity="review"):
        issues.append({"code":code,"path":path,"severity":severity,"message":message})
    def walk(value, path):
        if isinstance(value, list):
            for i, item in enumerate(value):
                walk(item, f"{path}/{i}")
            return
        if not isinstance(value, dict):
            issue("node-shape", path, "此位置不是JSON-LD节点对象；需人工确认。")
            return
        typ = value.get("@type")
        if typ is not None and not (isinstance(typ, str) and typ.strip() or isinstance(typ, list) and typ and all(isinstance(t,str) and t.strip() for t in typ)):
            issue("type-shape", path+"/@type", "@type需要非空字符串或字符串数组。", "error")
        identity = value.get("@id")
        if identity is not None and not isinstance(identity, str):
            issue("id-shape", path+"/@id", "@id不是字符串。", "error")
        if isinstance(identity, str):
            if set(value) == {"@id"}:
                references.append((identity, path))
            elif identity in definitions:
                issue("repeated-id", path, "同一@id出现多次；JSON-LD可合并节点，请检查属性是否冲突。")
            else:
                definitions[identity] = path
        for key, val in value.items():
            if key in {"@context","@id","@type"}:
                continue
            if key in URL_FIELDS and isinstance(val, str) and not safe_url(val):
                issue("url-format", path+"/"+key, "该字段不是有效无凭据HTTP(S) URL。", "error")
            if key in {"name","headline","description","sku"} and isinstance(val, str):
                status = "not_checked" if page_text is None else ("literal_match" if " ".join(val.split()) in " ".join(page_text.split()) else "not_found")
                facts.append({"path":path+"/"+key,"evidence":status})
                if status == "not_found":
                    issue("visible-evidence", path+"/"+key, "给定可见文本中未找到字面值；不能据此直接判定虚假，应人工复核。")
            if isinstance(val, dict):
                walk(val, path+"/"+key)
            elif isinstance(val, list):
                for index, child in enumerate(val):
                    if isinstance(child, (dict, list)):
                        walk(child, path+"/"+key+"/"+str(index))
    for index, value in enumerate(values):
        if not isinstance(value, (dict,list)):
            issue("root-shape", f"/blocks/{index}", "根节点需要对象或数组。", "error")
            continue
        walk(value, f"/blocks/{index}")
    for identity, path in references:
        if identity not in definitions:
            issue("unresolved-id", path, "本输入中未找到@id定义，可能是合法外部引用；离线未核验。")
    return {"issues":issues, "evidence_checks":facts, "scope":"offline-jsonld-structure-and-literal-evidence", "not_checked":["完整JSON-LD展开/推理及远程context", "Schema.org全部字段和类型约束", "搜索引擎富媒体资格与收录", "页面真实在线可见性和事实真实性"]}

def process(mode, source, page_text=None):
    if len(source.encode("utf-8")) > 5 * 1024 * 1024:
        raise ValueError("输入超过5MiB")
    parse_issues = []
    if mode == "build":
        generated = build(strict_json(source))
        report = inspect([generated], page_text)
        return report, generated
    if mode == "html":
        parser = Scripts()
        parser.feed(source)
        parser.close()
        values = []
        for line, block in parser.blocks:
            try:
                values.append(strict_json(block))
            except ValueError:
                parse_issues.append({"code":"invalid-json","line":line,"severity":"error","message":"此JSON-LD块不能解析；未回显原文。"})
        if parser.current is not None:
            parse_issues.append({"code":"unclosed-script","line":parser.line,"severity":"error","message":"JSON-LD script未闭合。"})
        if not parser.blocks and parser.current is None:
            parse_issues.append({"code":"no-jsonld","severity":"review","message":"未发现JSON-LD块；这不代表页面必须添加标记。"})
    else:
        values = [strict_json(source)]
    report = inspect(values, page_text)
    report["issues"] = parse_issues + report["issues"]
    return report, None

def write_artifacts(mode, source, output, page_text=None):
    report, generated = process(mode, source, page_text)
    dest = Path(output)
    dest.mkdir(parents=True, exist_ok=False)
    (dest/"report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    lines = ["# JSON-LD离线检查", "", "只验证有限结构与给定页面文本的字面对应，不代表富媒体资格、真实性或收录通过。", ""]
    lines += [f"- {i['code']}：{i['message']}" for i in report["issues"]]
    if not report["issues"]:
        lines.append("有限规则未发现问题；仍须复核未检查项。")
    lines += ["", "## 未检查", ""] + ["- "+s for s in report["not_checked"]]
    (dest/"report.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    if generated is not None:
        raw = json.dumps(generated, ensure_ascii=False, indent=2)
        (dest/"markup.json").write_text(raw+"\n",encoding="utf-8")
        safe = raw.replace("&",r"\u0026").replace("<",r"\u003c").replace(">",r"\u003e")
        (dest/"snippet.html").write_text('<script type="application/ld+json">\n'+safe+"\n</script>\n",encoding="utf-8")
    return report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["build","html","json"])
    p.add_argument("--input",required=True)
    p.add_argument("--page-text",help="可选：用户保存的可见页面纯文本，不是原始HTML")
    p.add_argument("--output",required=True)
    a=p.parse_args()
    try:
        for filename in [a.input, a.page_text]:
            if filename and Path(filename).stat().st_size > 5 * 1024 * 1024:
                raise ValueError("输入文件超过5MiB")
        page = Path(a.page_text).read_text(encoding="utf-8-sig") if a.page_text else None
        report = write_artifacts(a.mode,Path(a.input).read_text(encoding="utf-8-sig"),a.output,page)
    except (ValueError,OSError,TypeError) as exc:
        p.exit(2,f"失败：{exc}\n")
    print(f"已写离线报告，{len(report['issues'])}项待处理/复核：{Path(a.output).resolve()}")

if __name__=="__main__":
    main()
