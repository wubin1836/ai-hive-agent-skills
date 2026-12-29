#!/usr/bin/env python3
"""Local incremental text index, standard library + SQLite FTS5 trigram only."""
from __future__ import annotations
import argparse
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile

SCHEMA = 'aihive-local-document-index/v1'
PARSER_VERSION = 'utf8-lines-html-blocks/v1'
SUPPORTED = {'.txt', '.md', '.markdown', '.html', '.htm'}
SKIP_DIRS = {'node_modules', '__pycache__', '.git', '.venv', 'venv'}


class IndexErrorSafe(Exception):
    pass


def authorized_root(value):
    raw = Path(value).absolute()
    if raw.is_symlink():
        raise IndexErrorSafe('根目录不能是符号链接。')
    root = raw.resolve(strict=True)
    if not root.is_dir() or root in {Path(root.anchor), Path.home().resolve()}:
        raise IndexErrorSafe('请选择明确的任务子目录，不能使用磁盘根目录或整个主目录。')
    return root


def db_path(value, root=None, must_exist=False):
    raw = Path(value).absolute()
    if raw.is_symlink():
        raise IndexErrorSafe('数据库不能是符号链接。')
    path = raw.resolve(strict=must_exist)
    if root is not None and path.is_relative_to(root):
        raise IndexErrorSafe('数据库必须放在资料目录之外，避免自收录与递归增长。')
    if must_exist and not path.is_file():
        raise IndexErrorSafe('索引数据库不存在或不是普通文件。')
    return path


class TextHTML(HTMLParser):
    BLOCKS = {'p', 'div', 'section', 'article', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
              'tr', 'blockquote', 'br', 'hr', 'pre', 'header', 'footer', 'main'}
    OMIT = {'script', 'style', 'template', 'noscript'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hidden = []
        self.parts, self.rows = [], []
        self.start_line = 1

    def flush(self):
        text = ' '.join(''.join(self.parts).split())
        if text:
            self.rows.append((self.start_line, text))
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in self.OMIT:
            self.hidden.append(tag)
        if self.hidden:
            return
        if tag in self.BLOCKS:
            self.flush()
        elif tag in {'td', 'th'}:
            self.parts.append(' | ')

    def handle_startendtag(self, tag, attrs):
        if tag in self.BLOCKS and not self.hidden:
            self.flush()

    def handle_endtag(self, tag):
        if self.hidden:
            if tag == self.hidden[-1]:
                self.hidden.pop()
            return
        if tag in self.BLOCKS:
            self.flush()

    def handle_data(self, data):
        if self.hidden:
            return
        if not self.parts:
            self.start_line = self.getpos()[0]
        self.parts.append(data)


def extract_units(raw, suffix):
    try:
        text = raw.decode('utf-8-sig')
    except UnicodeDecodeError as exc:
        raise IndexErrorSafe('非UTF-8文本；请明确转换编码后重新索引。') from exc
    if '\x00' in text:
        raise IndexErrorSafe('含NUL字节，不按普通文本解析。')
    if suffix in {'.html', '.htm'}:
        parser = TextHTML()
        parser.feed(text)
        parser.close()
        parser.flush()
        return [('html_source_line', line, value) for line, value in parser.rows]
    return [('line', line, value) for line, value in enumerate(text.splitlines(), 1) if value.strip()]


def scan(root, max_files):
    files, skipped = [], []

    def fail(error):
        raise IndexErrorSafe('目录无法完整读取；本次更新停止以免把未读取文件误判为删除：' + str(error))

    for folder, dirs, names in os.walk(root, followlinks=False, onerror=fail):
        keep = []
        for name in sorted(dirs):
            path = Path(folder) / name
            if name.startswith('.') or name in SKIP_DIRS or path.is_symlink():
                skipped.append({'path': str(path.relative_to(root)), 'reason': 'excluded_directory_or_symlink'})
            else:
                keep.append(name)
        dirs[:] = keep
        for name in sorted(names):
            path = Path(folder) / name
            if name.startswith('.') or path.is_symlink():
                skipped.append({'path': str(path.relative_to(root)), 'reason': 'hidden_or_symlink'})
                continue
            if len(files) >= max_files:
                raise IndexErrorSafe('文件数超过上限；缩小目录或显式提高上限，本次未更新数据库。')
            files.append(path)
    return files, skipped


def initialize(connection, root):
    connection.executescript('''
    CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);
    CREATE TABLE files(path TEXT PRIMARY KEY, sha256 TEXT, bytes INTEGER,
      mtime_ns INTEGER, status TEXT NOT NULL, error TEXT, parser_version TEXT NOT NULL);
    CREATE TABLE units(id INTEGER PRIMARY KEY, path TEXT NOT NULL REFERENCES files(path) ON DELETE CASCADE,
      ordinal INTEGER NOT NULL, locator_kind TEXT NOT NULL, locator INTEGER NOT NULL, body TEXT NOT NULL);
    CREATE INDEX units_path ON units(path);
    ''')
    try:
        connection.execute("CREATE VIRTUAL TABLE units_fts USING fts5(body, tokenize='trigram')")
    except sqlite3.OperationalError as exc:
        raise IndexErrorSafe('当前Python SQLite缺少FTS5 trigram；需要支持该扩展的Python/SQLite运行时，不会降级冒充已建索引。') from exc
    connection.executemany('INSERT INTO meta VALUES (?, ?)', [('schema', SCHEMA), ('root', str(root)),
                                                          ('parser_version', PARSER_VERSION)])
    connection.commit()


def verify(connection):
    connection.execute('PRAGMA foreign_keys=ON')
    meta = dict(connection.execute('SELECT key,value FROM meta'))
    if meta.get('schema') != SCHEMA or meta.get('parser_version') != PARSER_VERSION:
        raise IndexErrorSafe('不是本工具支持的索引或解析器版本；请另建新库，不覆盖旧库。')
    return meta


def open_existing(value, readonly=True):
    path = db_path(value, must_exist=True)
    connection = sqlite3.connect(path.as_uri() + ('?mode=ro' if readonly else '?mode=rw'), uri=True)
    try:
        verify(connection)
    except Exception:
        connection.close()
        raise
    return connection


def remove_units(connection, path):
    connection.execute('DELETE FROM units_fts WHERE rowid IN (SELECT id FROM units WHERE path=?)', (path,))
    connection.execute('DELETE FROM units WHERE path=?', (path,))


def refresh(connection, root, max_files=5000, max_bytes=5 * 1024 * 1024):
    meta = verify(connection)
    if meta['root'] != str(root):
        raise IndexErrorSafe('显式目录与索引保存的根目录不一致；需要新目录时另建数据库。')
    files, excluded = scan(root, max_files)
    try:
        total = sum(path.stat().st_size for path in files if path.suffix.lower() in SUPPORTED
                    and path.is_file() and not path.is_symlink() and path.stat().st_size <= max_bytes)
    except OSError as exc:
        raise IndexErrorSafe('盘点期间文件变化或不可读；本次更新未开始。') from exc
    if total > 128 * 1024 * 1024:
        raise IndexErrorSafe('支持文件的总字节数超过128 MiB；请按子目录建立多个索引。')
    seen = {str(path.relative_to(root)) for path in files}
    before = {row[0]: row[1:] for row in connection.execute('SELECT path,sha256,status,parser_version FROM files')}
    changed = unchanged = 0
    outcomes = []
    with connection:
        deleted = sorted(set(before) - seen)
        for relative in deleted:
            remove_units(connection, relative)
            connection.execute('DELETE FROM files WHERE path=?', (relative,))
        for path in files:
            relative = str(path.relative_to(root))
            suffix = path.suffix.lower()
            status, error, units, sha, size, mtime = 'indexed', None, [], None, None, None
            try:
                # Recheck after discovery; do not follow a swapped symlink.
                if path.is_symlink() or not path.resolve(strict=True).is_relative_to(root):
                    raise IndexErrorSafe('扫描后路径已变化或出现符号链接。')
                stat = path.stat()
                size, mtime = stat.st_size, stat.st_mtime_ns
                if not path.is_file():
                    status, error = 'skipped', 'not_regular_file'
                elif suffix not in SUPPORTED:
                    status, error = 'skipped', 'unsupported_format; no OCR or Office/PDF parser'
                elif size > max_bytes:
                    status, error = 'skipped', 'file_size_limit'
                else:
                    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0)
                    descriptor = os.open(path, flags)
                    with os.fdopen(descriptor, 'rb') as stream:
                        opened = os.fstat(stream.fileno())
                        raw = stream.read(max_bytes + 1)
                        after = os.fstat(stream.fileno())
                    if (len(raw) > max_bytes or opened.st_mtime_ns != after.st_mtime_ns
                            or opened.st_size != after.st_size or len(raw) != after.st_size):
                        raise IndexErrorSafe('读取期间文件变化或超过大小上限。')
                    sha = hashlib.sha256(raw).hexdigest()
                    if before.get(relative) == (sha, 'indexed', PARSER_VERSION):
                        unchanged += 1
                        connection.execute('UPDATE files SET bytes=?,mtime_ns=? WHERE path=?', (size, mtime, relative))
                        continue
                    units = extract_units(raw, suffix)
            except (OSError, ValueError, IndexErrorSafe) as exc:
                status, error = 'failed', str(exc)
            remove_units(connection, relative)
            connection.execute('INSERT INTO files VALUES (?,?,?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET '
                               'sha256=excluded.sha256,bytes=excluded.bytes,mtime_ns=excluded.mtime_ns,'
                               'status=excluded.status,error=excluded.error,parser_version=excluded.parser_version',
                               (relative, sha, size, mtime, status, error, PARSER_VERSION))
            for ordinal, (kind, locator, body) in enumerate(units, 1):
                cursor = connection.execute('INSERT INTO units(path,ordinal,locator_kind,locator,body) VALUES (?,?,?,?,?)',
                                            (relative, ordinal, kind, locator, body))
                connection.execute('INSERT INTO units_fts(rowid,body) VALUES (?,?)', (cursor.lastrowid, body))
            changed += 1
            outcomes.append({'path': relative, 'status': status, 'reason': error, 'units': len(units)})
    return {'changed_or_rechecked_files': changed, 'unchanged_parsed_files': unchanged,
            'deleted_from_index': deleted, 'outcomes': outcomes, 'excluded_entries': excluded,
            'source_files_changed': False, 'stats': statistics(connection),
            'note': '每次更新计算支持文件的字节哈希；只重新解析变化项。删除仅针对索引记录，不删除源文件。'}


def statistics(connection):
    return {'file_status_counts': dict(connection.execute('SELECT status,count(*) FROM files GROUP BY status')),
            'indexed_units': connection.execute('SELECT count(*) FROM units').fetchone()[0],
            'supported_suffixes': sorted(SUPPORTED), 'sqlite_version': sqlite3.sqlite_version,
            'parser_version': PARSER_VERSION}


def build(root_value, database, max_files=5000, max_bytes=5 * 1024 * 1024):
    root = authorized_root(root_value)
    target = db_path(database, root)
    if target.exists():
        raise IndexErrorSafe('数据库已存在；请使用update并再次显式指定目录，或选择新文件名。')
    target.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix='.index-build-', suffix='.sqlite', dir=target.parent)
    os.close(handle)
    connection = None
    try:
        connection = sqlite3.connect(temporary)
        connection.execute('PRAGMA foreign_keys=ON')
        initialize(connection, root)
        result = refresh(connection, root, max_files, max_bytes)
        connection.close()
        connection = None
        # Atomic no-overwrite promotion; temporary and final live on the same filesystem.
        os.link(temporary, target)
        return {'database': str(target), **result}
    finally:
        if connection:
            connection.close()
        Path(temporary).unlink(missing_ok=True)


def update(root_value, database, max_files=5000, max_bytes=5 * 1024 * 1024):
    root = authorized_root(root_value)
    target = db_path(database, root, must_exist=True)
    connection = open_existing(target, readonly=False)
    try:
        return {'database': str(target), **refresh(connection, root, max_files, max_bytes)}
    finally:
        connection.close()


def query(database, text, limit=20):
    if not text or not text.strip() or len(text) > 1000 or not 1 <= limit <= 100:
        raise IndexErrorSafe('查询须为1至1000字的非空文本，limit须为1至100。')
    connection = open_existing(database)
    try:
        meta = verify(connection)
        args = []
        sql = 'SELECT units.path,locator_kind,locator,units.body,files.sha256 FROM units JOIN files ON files.path=units.path '
        if len(text) >= 3:
            sql += 'JOIN units_fts ON units_fts.rowid=units.id WHERE units_fts MATCH ? AND '
            args.append('"' + text.replace('"', '""') + '"')
            method = 'FTS5 trigram candidates + exact substring verification'
        else:
            sql += 'WHERE '
            method = 'exact substring fallback for fewer than 3 characters'
        sql += 'instr(units.body,?) > 0 ORDER BY units.path,units.ordinal LIMIT ?'
        args += [text, limit]
        matches = []
        for path, kind, locator, body, sha in connection.execute(sql, args):
            offset = body.index(text)
            matches.append({'path': path, 'locator_kind': kind, 'locator': locator,
                            'text_offset': offset, 'snippet': body[max(0, offset - 70):offset + len(text) + 100],
                            'source_sha256_at_index': sha})
        return {'root': meta['root'], 'query': text, 'method': method, 'matches': matches, 'limit': limit,
                'case_sensitive': True, 'source_files_read': False,
                'note': '结果来自索引快照；源文件改动后应显式update。HTML位置是原文件行号，不是渲染页码；不是OCR或语义检索。'}
    finally:
        connection.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description='离线TXT/Markdown/HTML增量索引；SQLite FTS5；不扫描其他目录。')
    sub = parser.add_subparsers(dest='command', required=True)
    for command in ('build', 'update'):
        item = sub.add_parser(command)
        item.add_argument('--root', required=True)
        item.add_argument('--database', required=True)
        item.add_argument('--max-files', type=int, default=5000)
        item.add_argument('--max-bytes', type=int, default=5 * 1024 * 1024)
    item = sub.add_parser('query')
    item.add_argument('--database', required=True)
    item.add_argument('--text', required=True)
    item.add_argument('--limit', type=int, default=20)
    item = sub.add_parser('stats')
    item.add_argument('--database', required=True)
    args = parser.parse_args(argv)
    if args.command in {'build', 'update'}:
        if not 1 <= args.max_files <= 50000 or not 1 <= args.max_bytes <= 20 * 1024 * 1024:
            raise IndexErrorSafe('max-files范围1至50000，max-bytes范围1至20 MiB。')
        result = (build if args.command == 'build' else update)(args.root, args.database, args.max_files, args.max_bytes)
    elif args.command == 'query':
        result = query(args.database, args.text, args.limit)
    else:
        connection = open_existing(args.database)
        try:
            result = statistics(connection)
        finally:
            connection.close()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (IndexErrorSafe, OSError, ValueError, sqlite3.Error) as exc:
        print('索引操作停止：' + str(exc), file=sys.stderr)
        raise SystemExit(2)
