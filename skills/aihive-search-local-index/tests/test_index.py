import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('indexer', Path(__file__).resolve().parents[1] / 'scripts' / 'document_index.py')
indexer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(indexer)


class IndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.root = self.base / 'sources'
        self.root.mkdir()
        self.db = self.base / 'index.sqlite'
        (self.root / 'brief.md').write_text('# 合同\n交付周期六周，金额待确认。\n第二段ABC。', encoding='utf-8')
        (self.root / 'other.txt').write_text('交付周期六周，另一份资料。', encoding='utf-8')
        (self.root / 'page.html').write_text('<html><script>不可搜索密文</script><style>.x{color:red}</style><body>\n<p>网页说明：培训安排</p><p>金额 &amp; 单位</p></body></html>', encoding='utf-8')
        (self.root / 'scan.pdf').write_bytes(b'%PDF unsupported')

    def tearDown(self):
        self.temp.cleanup()

    def test_build_query_chinese_and_short_term(self):
        report = indexer.build(self.root, self.db)
        self.assertEqual(report['stats']['file_status_counts'], {'indexed': 3, 'skipped': 1})
        matches = indexer.query(self.db, '交付周期六周')['matches']
        self.assertEqual(len(matches), 2)
        self.assertEqual(matches[0]['locator'], 2)
        self.assertEqual(matches[0]['locator_kind'], 'line')
        self.assertTrue(indexer.query(self.db, '金额')['matches'])
        self.assertFalse(indexer.query(self.db, '不可搜索密文')['matches'])
        self.assertEqual(indexer.query(self.db, '培训安排')['matches'][0]['locator_kind'], 'html_source_line')

    def test_repeat_build_refused_and_update_stable(self):
        indexer.build(self.root, self.db)
        with self.assertRaises(indexer.IndexErrorSafe):
            indexer.build(self.root, self.db)
        report = indexer.update(self.root, self.db)
        self.assertEqual(report['unchanged_parsed_files'], 3)
        self.assertEqual(report['deleted_from_index'], [])
        self.assertEqual(len(indexer.query(self.db, '交付周期六周')['matches']), 2)

    def test_changed_deleted_and_added_files(self):
        indexer.build(self.root, self.db)
        (self.root / 'brief.md').write_text('新版交付周期八周', encoding='utf-8')
        (self.root / 'other.txt').unlink()
        (self.root / 'new.md').write_text('新增材料验收记录', encoding='utf-8')
        report = indexer.update(self.root, self.db)
        self.assertIn('other.txt', report['deleted_from_index'])
        self.assertFalse(indexer.query(self.db, '交付周期六周')['matches'])
        self.assertEqual(indexer.query(self.db, '周期八周')['matches'][0]['path'], 'brief.md')
        self.assertEqual(indexer.query(self.db, '验收记录')['matches'][0]['path'], 'new.md')

    def test_unsupported_invalid_utf8_and_binary_are_explicit(self):
        (self.root / 'broken.txt').write_bytes(b'\xff\xfe\xff')
        (self.root / 'binary.md').write_bytes(b'hello\x00binary')
        report = indexer.build(self.root, self.db)
        by_path = {row['path']: row for row in report['outcomes']}
        self.assertEqual(by_path['scan.pdf']['status'], 'skipped')
        self.assertIn('no OCR', by_path['scan.pdf']['reason'])
        self.assertEqual(by_path['broken.txt']['status'], 'failed')
        self.assertEqual(by_path['binary.md']['status'], 'failed')

    def test_symlink_and_hidden_not_followed(self):
        outside = self.base / 'outside.txt'
        outside.write_text('禁止越界检索词', encoding='utf-8')
        (self.root / 'linked.txt').symlink_to(outside)
        (self.root / '.secret.txt').write_text('禁止隐藏检索词', encoding='utf-8')
        report = indexer.build(self.root, self.db)
        self.assertEqual(len(report['excluded_entries']), 2)
        self.assertFalse(indexer.query(self.db, '禁止')['matches'])
        self.assertEqual(outside.read_text(), '禁止越界检索词')

    def test_output_inside_root_or_wrong_update_root_refused(self):
        with self.assertRaises(indexer.IndexErrorSafe):
            indexer.build(self.root, self.root / 'index.sqlite')
        indexer.build(self.root, self.db)
        other = self.base / 'other'
        other.mkdir()
        with self.assertRaises(indexer.IndexErrorSafe):
            indexer.update(other, self.db)

    def test_limits_rollback_and_original_files_unchanged(self):
        before = {path.name: path.read_bytes() for path in self.root.iterdir()}
        indexer.build(self.root, self.db)
        with self.assertRaises(indexer.IndexErrorSafe):
            indexer.update(self.root, self.db, max_files=1)
        self.assertEqual(len(indexer.query(self.db, '交付周期六周')['matches']), 2)
        self.assertEqual(before, {path.name: path.read_bytes() for path in self.root.iterdir()})

    def test_literal_queries_do_not_become_sql_or_fts_operators(self):
        indexer.build(self.root, self.db)
        self.assertFalse(indexer.query(self.db, '" OR body:*')['matches'])
        self.assertFalse(indexer.query(self.db, "'; DROP TABLE files; --")['matches'])
        self.assertEqual(len(indexer.query(self.db, '交付周期六周')['matches']), 2)
        self.assertFalse(indexer.query(self.db, 'abc')['matches'])
        self.assertTrue(indexer.query(self.db, 'ABC')['matches'])

    def test_invalid_database_and_empty_query(self):
        bad = self.base / 'bad.sqlite'
        bad.write_text('not a database')
        with self.assertRaises(sqlite3.DatabaseError):
            indexer.query(bad, '测试')
        indexer.build(self.root, self.db)
        with self.assertRaises(indexer.IndexErrorSafe):
            indexer.query(self.db, '')

    def test_cli_build_stats_query(self):
        with contextlib.redirect_stdout(io.StringIO()) as build_output:
            indexer.main(['build', '--root', str(self.root), '--database', str(self.db)])
        self.assertEqual(json.loads(build_output.getvalue())['stats']['file_status_counts']['indexed'], 3)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            indexer.main(['query', '--database', str(self.db), '--text', '培训安排'])
        self.assertEqual(json.loads(output.getvalue())['matches'][0]['path'], 'page.html')


if __name__ == '__main__':
    unittest.main()
