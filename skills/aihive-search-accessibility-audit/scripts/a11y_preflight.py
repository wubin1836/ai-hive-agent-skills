#!/usr/bin/env python3
"""Limited offline HTML accessibility preflight, not WCAG conformance testing."""
import argparse
import json
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path

VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}
IGNORE = {"script","style","template"}

class Node:
    def __init__(self, tag, attrs, line, parent=None):
        self.tag, self.attrs, self.line, self.parent = tag, dict(attrs), line, parent
        self.children, self.parts = [], []

class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("document", [], 1)
        self.stack, self.nodes = [self.root], []
    def handle_starttag(self, tag, attrs):
        if len(self.stack) >= 128 or len(self.nodes) >= 100000:
            raise ValueError("HTML嵌套超过127层或元素超过100000个；请缩小输入")
        n = Node(tag, attrs, self.getpos()[0], self.stack[-1])
        self.nodes.append(n)
        self.stack[-1].children.append(n)
        self.stack[-1].parts.append(n)
        if tag not in VOID:
            self.stack.append(n)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break
    def handle_data(self, data):
        self.stack[-1].parts.append(data)

def visible_text(node):
    if node.tag in IGNORE or "hidden" in node.attrs or (node.attrs.get("aria-hidden") or "").lower() == "true":
        return ""
    if node.tag == "img":
        return node.attrs.get("alt", "") or ""
    return " ".join(p if isinstance(p, str) else visible_text(p) for p in node.parts).strip()

def audit_html(text, source="input.html"):
    if len(text.encode("utf-8")) > 5 * 1024 * 1024:
        raise ValueError("HTML超过5MiB；请拆分后处理")
    doc = Document()
    doc.feed(text)
    doc.close()
    issues, ids = [], defaultdict(list)
    for n in doc.nodes:
        if n.attrs.get("id"):
            ids[n.attrs["id"]].append(n)
    def issue(code, n, message, severity="warning"):
        issues.append({"code":code, "source":source, "line":n.line if n else 1, "tag":n.tag if n else "document", "severity":severity, "message":message})
    htmls = [n for n in doc.nodes if n.tag == "html"]
    if not htmls or not (htmls[0].attrs.get("lang") or "").strip():
        issue("document-language", htmls[0] if htmls else None, "缺少非空html lang；实际语言仍需人工核对。")
    titles = [n for n in doc.nodes if n.tag == "title" and visible_text(n).strip()]
    if not titles:
        issue("document-title", None, "未发现非空title。")
    for nodes in ids.values():
        if len(nodes) > 1:
            for n in nodes:
                issue("duplicate-id", n, "ID重复；可能使标签或ARIA引用歧义。")
    labels = [n for n in doc.nodes if n.tag == "label"]
    for n in labels:
        target = n.attrs.get("for")
        if target is not None and (not target or target not in ids):
            issue("label-target", n, "label的for未对应任何元素。")
    def name(node):
        if (node.attrs.get("aria-label") or "").strip():
            return node.attrs["aria-label"].strip()
        refs = (node.attrs.get("aria-labelledby") or "").split()
        if refs:
            return " ".join(visible_text(ids[r][0]) for r in refs if r in ids)
        return visible_text(node)
    for n in doc.nodes:
        if n.tag in IGNORE:
            continue
        hidden = False
        parent = n
        while parent:
            if parent.tag in IGNORE or "hidden" in parent.attrs or (parent.attrs.get("aria-hidden") or "").lower() == "true":
                hidden = True
                break
            parent = parent.parent
        if hidden:
            continue
        for attr in ("aria-labelledby", "aria-describedby"):
            for ref in (n.attrs.get(attr) or "").split():
                if ref not in ids:
                    issue("aria-reference", n, attr + "引用不存在。")
        if n.tag == "img":
            if "alt" not in n.attrs:
                issue("image-alt-missing", n, "img缺少alt属性；需确认信息型/装饰型用途。")
            elif not (n.attrs.get("alt") or "").strip():
                issue("image-alt-empty-review", n, "空alt可能适合装饰图；请人工确认图片没有独立信息。", "review")
        if n.tag in {"input","select","textarea"} and (n.attrs.get("type") or "").lower() not in {"hidden","submit","reset","button","image"}:
            ref_labels = [l for l in labels if l.attrs.get("for") == n.attrs.get("id") and n.attrs.get("id")]
            parent = n.parent
            while parent and parent.tag != "label":
                parent = parent.parent
            has_label = any(visible_text(l).strip() for l in ref_labels) or (parent is not None and bool(visible_text(parent).strip()))
            has_aria = bool((n.attrs.get("aria-label") or "").strip()) or bool((n.attrs.get("aria-labelledby") or "").strip() and name(n))
            if not has_label and not has_aria:
                issue("form-label", n, "未发现可静态验证的label/ARIA名称；placeholder不等于标签。")
        if n.tag == "input" and (n.attrs.get("type") or "").lower() == "image" and not (n.attrs.get("alt") or "").strip():
            issue("image-button-name", n, "图像提交按钮缺少非空alt。")
        if n.tag in {"a","button"} and (n.tag != "a" or "href" in n.attrs) and not name(n):
            issue("interactive-name", n, "未发现可静态确定的交互名称；title、CSS图标等需人工复核。")
    not_checked = ["浏览器实际DOM与JavaScript状态", "CSS可见性与颜色对比度", "键盘路径、焦点顺序和焦点样式", "屏幕阅读器表现与完整ARIA计算", "WCAG完整符合性与法律认证"]
    return {"scope":"static-html-preflight", "source":source, "element_count":len(doc.nodes), "issues":issues, "not_checked":not_checked}

def write_report(text, source, output):
    report = audit_html(text, source)
    dest = Path(output)
    dest.mkdir(parents=True, exist_ok=False)
    (dest / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    lines = ["# 静态HTML无障碍预检", "", "这不是完整WCAG或浏览器实测报告。", ""]
    for i in report["issues"]:
        lines.append(f"- L{i['line']} {i['tag']} [{i['severity']}] {i['code']}：{i['message']}")
    if not report["issues"]:
        lines.append("本次有限规则未发现问题；不等于完整无障碍通过。")
    lines += ["", "## 未检查", ""] + ["- "+s for s in report["not_checked"]]
    (dest / "report.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    return report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True, help="必须不存在的新目录")
    a = p.parse_args()
    try:
        if Path(a.input).stat().st_size > 5 * 1024 * 1024:
            raise ValueError("HTML超过5MiB；请拆分后处理")
        result = write_report(Path(a.input).read_text(encoding="utf-8-sig"), Path(a.input).name, a.output)
    except (OSError, ValueError) as exc:
        p.exit(2, f"失败：{exc}\n")
    print(f"已完成有限静态检查：{result['element_count']}个元素，{len(result['issues'])}项待处理/复核；{Path(a.output).resolve()}")

if __name__ == "__main__":
    main()
