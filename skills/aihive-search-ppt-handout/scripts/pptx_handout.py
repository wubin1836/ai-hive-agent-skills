#!/usr/bin/env python3
"""Offline PPTX-to-text handouts. Standard library only; never executes macros/links."""
from __future__ import annotations
import argparse
import hashlib
import html
import json
from pathlib import Path, PurePosixPath
import posixpath
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = {'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
PKG = 'http://schemas.openxmlformats.org/package/2006/relationships'
MAX_PACKAGE = 128 * 1024 * 1024
MAX_PART = 16 * 1024 * 1024


class HandoutError(Exception):
    pass


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


class Package:
    def __init__(self, path):
        self.zip = zipfile.ZipFile(path)
        infos = self.zip.infolist()
        self.names = {item.filename for item in infos}
        if len(infos) > 5000 or len(self.names) != len(infos):
            self.zip.close()
            raise HandoutError('包条目过多或成员名称重复。')
        total = 0
        for info in infos:
            name = info.filename
            if (name.startswith('/') or '\\' in name or '\x00' in name
                    or '..' in PurePosixPath(name).parts or info.flag_bits & 1):
                self.zip.close()
                raise HandoutError('包包含越界、异常路径或加密成员。')
            total += info.file_size
            if info.file_size > MAX_PART or (info.file_size > 1024 * 1024 and
                    info.file_size > max(1, info.compress_size) * 500):
                self.zip.close()
                raise HandoutError('单个包成员过大或压缩比异常。')
        if total > MAX_PACKAGE:
            self.zip.close()
            raise HandoutError('包展开总量超过128 MiB。')
        if 'ppt/presentation.xml' not in self.names or '[Content_Types].xml' not in self.names:
            self.zip.close()
            raise HandoutError('不是受支持的PPTX包。')

    def close(self):
        self.zip.close()

    def xml(self, name):
        if name not in self.names:
            raise HandoutError('关系引用的包成员缺失：' + name)
        try:
            raw = self.zip.read(name).decode('utf-8-sig')
        except UnicodeDecodeError as exc:
            raise HandoutError('仅支持UTF-8编码的OOXML成员。') from exc
        if '<!DOCTYPE' in raw.upper() or '<!ENTITY' in raw.upper():
            raise HandoutError('不接受XML DTD或实体声明。')
        try:
            return ET.fromstring(raw)
        except ET.ParseError as exc:
            raise HandoutError('XML无法解析：' + name) from exc

    def relationships(self, part):
        relpart = posixpath.join(posixpath.dirname(part), '_rels', posixpath.basename(part) + '.rels')
        if relpart not in self.names:
            return {}
        result = {}
        for rel in self.xml(relpart).findall('{' + PKG + '}Relationship'):
            key = rel.get('Id')
            if not key or key in result:
                raise HandoutError('关系ID缺失或重复：' + relpart)
            target = rel.get('Target', '')
            external = rel.get('TargetMode', '').lower() == 'external'
            if external:
                result[key] = {'type': rel.get('Type', ''), 'target': None, 'external': True}
                continue
            if not target or '\\' in target or '\x00' in target or '://' in target:
                raise HandoutError('不支持的内部关系目标：' + relpart)
            resolved = posixpath.normpath(target.lstrip('/') if target.startswith('/') else
                                         posixpath.join(posixpath.dirname(part), target))
            if resolved in {'.', '..'} or resolved.startswith('../'):
                raise HandoutError('关系目标越出包根目录。')
            result[key] = {'type': rel.get('Type', ''), 'target': resolved, 'external': False}
        return result


def paragraph_text(node):
    result = []
    for part in node.iter():
        if part.tag == '{' + NS['a'] + '}t':
            result.append(part.text or '')
        elif part.tag == '{' + NS['a'] + '}br':
            result.append('\n')
        elif part.tag == '{' + NS['a'] + '}tab':
            result.append('\t')
    return ''.join(result)


def paragraphs(node):
    return [text for item in node.findall('.//a:p', NS) if (text := paragraph_text(item))]


def shape_items(tree):
    for item in tree:
        if item.tag == '{' + NS['p'] + '}grpSp':
            yield from shape_items(item)
        else:
            yield item


def content(root, notes=False):
    items, warnings = [], []
    tree = root.find('.//p:spTree', NS)
    if tree is None:
        return items, ['页面没有可读spTree。']
    for shape in shape_items(tree):
        local = shape.tag.rsplit('}', 1)[-1]
        props = shape.find('.//p:cNvPr', NS)
        ident = props.get('id') if props is not None else None
        ph = shape.find('.//p:ph', NS)
        kind = ph.get('type', '') if ph is not None else ''
        if kind in {'dt', 'ftr', 'hdr', 'sldNum', 'sldImg'}:
            continue
        if local == 'sp':
            text = paragraphs(shape)
            if text:
                items.append({'kind': 'text', 'object_id': ident, 'placeholder': kind,
                              'paragraphs': text})
        elif local == 'graphicFrame':
            table = shape.find('.//a:tbl', NS)
            if table is None:
                warnings.append('对象' + str(ident) + '为图表/SmartArt等非文本图形，未重建。')
                continue
            rows = [[ '\n'.join(paragraphs(cell)) for cell in row.findall('a:tc', NS)]
                    for row in table.findall('a:tr', NS)]
            items.append({'kind': 'table', 'object_id': ident, 'rows': rows})
            if any(any(k in cell.attrib for k in ('gridSpan', 'rowSpan', 'hMerge', 'vMerge'))
                   for cell in table.findall('.//a:tc', NS)):
                warnings.append('对象' + str(ident) + '含合并表格；按原单元格序列导出，未复刻合并外观。')
        elif local in {'pic', 'oleObj', 'contentPart'}:
            warnings.append('对象' + str(ident) + '为图片或嵌入对象，未包含在文本讲义。')
    return items, warnings


def extract(path, include_hidden=False, include_notes=True):
    source = Path(path)
    if source.is_symlink() or not source.is_file() or source.suffix.lower() != '.pptx':
        raise HandoutError('请输入普通PPTX文件；不接受符号链接、目录或其他格式。')
    if source.stat().st_size > MAX_PACKAGE:
        raise HandoutError('源文件超过128 MiB上限。')
    original_hash = digest(source)
    pkg = Package(source)
    try:
        pres = pkg.xml('ppt/presentation.xml')
        ids = pres.findall('p:sldIdLst/p:sldId', NS)
        if not ids:
            raise HandoutError('PPTX没有受支持的幻灯片列表。')
        rels = pkg.relationships('ppt/presentation.xml')
        slides, skipped = [], []
        for number, ident in enumerate(ids, 1):
            rel = rels.get(ident.get('{' + NS['r'] + '}id'))
            if not rel or rel['external'] or not rel['type'].endswith('/slide'):
                raise HandoutError('幻灯片关系缺失或不是内部slide关系。')
            part = rel['target']
            slide = pkg.xml(part)
            hidden = slide.get('show', '1').lower() in {'0', 'false', 'off'}
            if hidden and not include_hidden:
                skipped.append({'slide_number': number, 'part': part, 'reason': 'hidden'})
                continue
            body, warnings = content(slide)
            notes, notes_part = [], None
            slide_rels = pkg.relationships(part)
            if any(item['external'] for item in slide_rels.values()):
                warnings.append('页面含外部关系；未请求链接、下载资源或执行动作。')
            notes_rels = [item for item in slide_rels.values() if item['type'].endswith('/notesSlide')]
            if len(notes_rels) > 1:
                raise HandoutError('一页存在多个备注关系，无法确定备注。')
            if include_notes and notes_rels:
                if notes_rels[0]['external']:
                    warnings.append('备注关系为外部目标，未读取。')
                else:
                    notes_part = notes_rels[0]['target']
                    notes, note_warnings = content(pkg.xml(notes_part), notes=True)
                    warnings.extend('备注：' + value for value in note_warnings)
            titles = [item['paragraphs'][0] for item in body if item['kind'] == 'text'
                      and item['placeholder'] in {'title', 'ctrTitle'}]
            slides.append({'slide_number': number, 'slide_id': ident.get('id'), 'part': part,
                           'hidden': hidden, 'title': titles[0] if titles else '第' + str(number) + '页',
                           'body': body, 'notes_part': notes_part, 'notes': notes, 'warnings': warnings})
        if digest(source) != original_hash:
            raise HandoutError('读取期间源文件变化；请关闭编辑后重试，未生成讲义。')
        return {'schema': 'aihive-pptx-handout/v1', 'source': str(source.resolve()),
                'source_sha256': original_hash, 'source_slide_count': len(ids),
                'included_slide_count': len(slides), 'include_notes': include_notes,
                'include_hidden': include_hidden, 'skipped_slides': skipped, 'slides': slides,
                'limits': ['文本顺序为PPTX对象顺序，不推断视觉阅读顺序。',
                           '未导出图片、图表、公式图像、音视频、动画或版面缩略图。',
                           'Markdown/HTML为文本讲义，不是原生DOCX，也不代表完成PDF版面渲染。']}
    finally:
        pkg.close()


def md_escape(text):
    text = text.replace('\\', '\\\\').replace('<', '&lt;').replace('>', '&gt;')
    for character in '`*_{}[]()#+-.!|':
        text = text.replace(character, '\\' + character)
    return text


def render_items(items, web=False):
    result = []
    for item in items:
        if item['kind'] == 'text':
            for line in item['paragraphs']:
                result.append('<p>' + html.escape(line).replace('\n', '<br>') + '</p>' if web else md_escape(line) + '\n')
        else:
            rows = item['rows']
            if web:
                result.append('<table>' + ''.join('<tr>' + ''.join('<td>' + html.escape(cell).replace('\n', '<br>') + '</td>'
                              for cell in row) + '</tr>' for row in rows) + '</table>')
            else:
                width = max((len(row) for row in rows), default=0)
                if width:
                    result += ['| ' + ' | '.join('列' + str(i + 1) for i in range(width)) + ' |',
                               '| ' + ' | '.join('---' for _ in range(width)) + ' |']
                    result += ['| ' + ' | '.join(md_escape(cell).replace('\n', '<br>') for cell in
                              (row + [''] * (width - len(row)))) + ' |' for row in rows]
                    result.append('')
    return '\n'.join(result)


def write_handout(report, output):
    out = Path(output)
    if out.exists() or out.is_symlink():
        raise HandoutError('输出路径已存在；请选择新目录，不覆盖。')
    markdown = ['# PPT页面与备注讲义', '', '来源页号保留原幻灯片顺序；没有备注时不补写。', '']
    body = ['<h1>PPT页面与备注讲义</h1>']
    for slide in report['slides']:
        title = '第' + str(slide['slide_number']) + '页：' + slide['title']
        if slide['hidden']:
            title += '（隐藏页）'
        markdown += ['## ' + md_escape(title), '', render_items(slide['body'])]
        body += ['<section><h2>' + html.escape(title) + '</h2>', render_items(slide['body'], True)]
        if report['include_notes']:
            markdown += ['### 演讲者备注', '', render_items(slide['notes']) if slide['notes'] else '（源文件此页无可读备注）', '']
            body += ['<h3>演讲者备注</h3>', render_items(slide['notes'], True) if slide['notes'] else '<p>源文件此页无可读备注。</p>']
        for warning in slide['warnings']:
            markdown.append('> 未包含：' + md_escape(warning))
            body.append('<p class="warning">' + html.escape(warning) + '</p>')
        body.append('</section>')
    markdown += ['## 转换范围', '', *['- ' + line for line in report['limits']]]
    webpage = '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>PPT讲义</title><style>body{font-family:system-ui,sans-serif;max-width:900px;margin:40px auto;padding:0 24px;line-height:1.65}table{border-collapse:collapse;width:100%;margin:16px 0}td{border:1px solid #bbb;padding:8px;vertical-align:top;overflow-wrap:anywhere}section{border-top:1px solid #ddd;padding:16px 0}p{white-space:pre-wrap;overflow-wrap:anywhere}.warning{color:#765000}@media print{section{break-before:page}body{margin:0}}</style><body>' + '\n'.join(body) + '<h2>转换范围</h2><ul>' + ''.join('<li>' + html.escape(line) + '</li>' for line in report['limits']) + '</ul></body></html>'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.mkdir()
    outputs = {'handout.md': '\n'.join(markdown) + '\n', 'handout.html': webpage,
               'source-map.json': json.dumps(report, ensure_ascii=False, indent=2) + '\n',
               'warnings.json': json.dumps({'skipped_slides': report['skipped_slides'],
                   'warnings': [{'slide_number': item['slide_number'], 'items': item['warnings']}
                                for item in report['slides'] if item['warnings']], 'limits': report['limits']},
                   ensure_ascii=False, indent=2) + '\n'}
    for name, value in outputs.items():
        with (out / name).open('x', encoding='utf-8') as stream:
            stream.write(value)
    return out.resolve()


def main(argv=None):
    parser = argparse.ArgumentParser(description='离线PPTX页面/备注转Markdown与HTML讲义；不修改原件。')
    parser.add_argument('input')
    parser.add_argument('--output', required=True, help='必须是尚不存在的新输出目录')
    parser.add_argument('--include-hidden', action='store_true')
    parser.add_argument('--no-notes', action='store_true')
    args = parser.parse_args(argv)
    report = extract(args.input, args.include_hidden, not args.no_notes)
    output = write_handout(report, args.output)
    print(json.dumps({'output': str(output), 'source_slides': report['source_slide_count'],
                      'included_slides': report['included_slide_count'], 'source_changed': False,
                      'formats': ['Markdown', 'HTML', 'JSON'], 'rendering_verified': False}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (HandoutError, OSError, ValueError, zipfile.BadZipFile, RuntimeError) as exc:
        print('转换停止：' + str(exc), file=sys.stderr)
        raise SystemExit(2)
