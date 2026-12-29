#!/usr/bin/env python3
"""Compile a small explicit design-token schema. Python standard library only."""
import argparse
import csv
import html
import json
import math
import re
from pathlib import Path

ID = re.compile(r"[a-z][a-z0-9]*(?:[.-][a-z0-9]+)*\Z")
REF = re.compile(r"\{([^{}]+)\}\Z")
TYPES = {"color", "dimension", "fontFamily", "fontWeight", "number"}

def compile_tokens(doc):
    if not isinstance(doc, dict) or not isinstance(doc.get("tokens"), dict) or not doc["tokens"]:
        raise ValueError("tokens必须是非空对象")
    specs, resolved, active, css_names = doc["tokens"], {}, set(), {}
    if len(specs) > 10000:
        raise ValueError("变量超过10000个；请分组导出")
    for key, spec in specs.items():
        if not ID.fullmatch(key) or len(key) > 64:
            raise ValueError("非法变量ID：" + key)
        css_name = "--aihive-" + key.replace(".", "-")
        if css_name in css_names:
            raise ValueError("CSS变量名碰撞：" + key)
        css_names[css_name] = key
        if not isinstance(spec, dict) or spec.get("type") not in TYPES or "value" not in spec:
            raise ValueError("变量缺少支持的type/value：" + key)
    def resolve(key):
        if key in resolved:
            return resolved[key]
        if key in active:
            raise ValueError("别名循环：" + key)
        if key not in specs:
            raise ValueError("缺失别名：" + key)
        if len(active) >= 128:
            raise ValueError("别名链超过128层")
        active.add(key)
        spec, value = specs[key], specs[key]["value"]
        match = REF.fullmatch(value) if isinstance(value, str) else None
        if match:
            target = match.group(1)
            value = resolve(target)
            if specs[target]["type"] != spec["type"]:
                raise ValueError("别名类型不一致：" + key)
        kind = spec["type"]
        valid = False
        if kind == "color":
            valid = isinstance(value, str) and (bool(re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", value)) or value in {"transparent", "currentColor"})
        elif kind == "dimension":
            valid = isinstance(value, str) and bool(re.fullmatch(r"-?(?:\d+(?:\.\d+)?|\.\d+)(?:px|rem|em|%|vh|vw|ch)", value))
        elif kind == "fontFamily":
            valid = isinstance(value, str) and bool(re.fullmatch(r"""[A-Za-z0-9\u3400-\u9fff ,'"_-]+""", value)) and bool(value.strip())
            if valid:
                for part in value.split(","):
                    part = part.strip()
                    if not part:
                        valid = False
                    elif part[0] in "\"'":
                        valid = valid and len(part) > 2 and part[-1] == part[0] and part.count(part[0]) == 2
                    elif "'" in part or '"' in part:
                        valid = False
        elif kind == "fontWeight":
            valid = value in ("normal", "bold") or (type(value) is int and 1 <= value <= 1000)
        elif kind == "number":
            valid = type(value) in (int, float) and math.isfinite(value)
        if not valid:
            raise ValueError("变量值不符合有限安全语法：" + key)
        active.remove(key)
        resolved[key] = value
        return value
    for key in specs:
        resolve(key)
    migrations = doc.get("migrations", {})
    if not isinstance(migrations, dict):
        raise ValueError("migrations必须是对象")
    for old, target in migrations.items():
        if not isinstance(old, str) or not re.fullmatch(r"--[A-Za-z_][A-Za-z0-9_-]*", old) or not isinstance(target, str) or target not in specs:
            raise ValueError("非法迁移映射")
    return {"tokens": {k: {"type": specs[k]["type"], "value": resolved[k], "css_variable": "--aihive-" + k.replace(".", "-")} for k in sorted(specs)}, "migrations": migrations}

def write_artifacts(doc, output):
    result = compile_tokens(doc)
    dest = Path(output)
    dest.mkdir(parents=True, exist_ok=False)
    token_map = result["tokens"]
    css = ":root {\n" + "".join(f"  {v['css_variable']}: {v['value']};\n" for v in token_map.values()) + "}\n"
    (dest / "tokens.css").write_text(css, encoding="utf-8")
    (dest / "tokens.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    rows = []
    for key, val in token_map.items():
        swatch = f'<span class="swatch" style="background:var({val["css_variable"]})"></span>' if val["type"] == "color" else ""
        rows.append(f"<tr><th>{html.escape(key)}</th><td>{html.escape(val['type'])}</td><td>{swatch}{html.escape(str(val['value']))}</td><td><code>{val['css_variable']}</code></td></tr>")
    preview = '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>设计变量规范</title><link rel="stylesheet" href="tokens.css"><style>body{font:16px system-ui;margin:2rem;color:#222}table{border-collapse:collapse}td,th{padding:.6rem;text-align:left;border-bottom:1px solid #ddd}.swatch{display:inline-block;width:2rem;height:1rem;border:1px solid #777;margin-right:.5rem}button{margin:.5rem;padding:.5rem}</style><main><h1>设计变量规范</h1><p>值来自用户确认的变量，不代表已验证所有浏览器视觉效果。</p><table><tr><th>变量</th><th>类型</th><th>值</th><th>CSS引用</th></tr>' + "".join(rows) + '</table><h2>原生控件状态对照</h2><p>以下只示范原生状态；组件皮肤和状态映射需按项目单独定义。</p><button>默认</button><button disabled>禁用</button><label>输入 <input placeholder="聚焦查看原生焦点"></label></main></html>'
    (dest / "preview.html").write_text(preview, encoding="utf-8")
    with (dest / "migration.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["old_variable", "token_id", "new_variable"])
        for old, key in result["migrations"].items():
            writer.writerow([old, key, token_map[key]["css_variable"]])
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="变量JSON")
    parser.add_argument("--output", required=True, help="必须不存在的新输出目录")
    args = parser.parse_args()
    try:
        if Path(args.input).stat().st_size > 5 * 1024 * 1024:
            raise ValueError("输入JSON超过5MiB")
        result = write_artifacts(json.loads(Path(args.input).read_text(encoding="utf-8-sig")), args.output)
    except (ValueError, OSError, TypeError, RecursionError) as exc:
        parser.exit(2, f"失败：{exc}\n")
    print(f"已导出{len(result['tokens'])}个变量：{Path(args.output).resolve()}")

if __name__ == "__main__":
    main()
