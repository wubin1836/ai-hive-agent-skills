import contextlib
import hashlib
import html
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

SPEC = importlib.util.spec_from_file_location('handout', Path(__file__).resolve().parents[1] / 'scripts' / 'pptx_handout.py')
handout = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(handout)
P = handout.NS['p']
A = handout.NS['a']
R = handout.NS['r']


def shape(value, ident='1', placeholder=None):
    ph = '<p:ph type="' + placeholder + '"/>' if placeholder else ''
    return '<p:sp><p:nvSpPr><p:cNvPr id="' + ident + '" name="text"/><p:cNvSpPr/><p:nvPr>' + ph + '</p:nvPr></p:nvSpPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:t>' + html.escape(value) + '</a:t></a:r></a:p></p:txBody></p:sp>'


def relationships(rows):
    return '<Relationships xmlns="' + handout.PKG + '">' + ''.join(
        '<Relationship Id="' + key + '" Type="' + R + '/' + kind + '" Target="' + target + '"'
        + (' TargetMode="External"' if external else '') + '/>'
        for key, kind, target, external in rows) + '</Relationships>'


def fixture(path, content='第一张正文', malicious=None):
    presentation = '<p:presentation xmlns:p="' + P + '" xmlns:r="' + R + '"><p:sldIdLst>'
    presentation += ''.join('<p:sldId id="' + str(256 + i) + '" r:id="r' + str(i) + '"/>' for i in (1, 2, 3))
    presentation += '</p:sldIdLst></p:presentation>'
    table = '<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="5" name="table"/></p:nvGraphicFramePr><a:graphic><a:graphicData><a:tbl>'
    table += ''.join('<a:tr>' + ''.join('<a:tc><a:txBody><a:p><a:r><a:t>' + item + '</a:t></a:r></a:p></a:txBody></a:tc>' for item in row) + '</a:tr>' for row in [('编号', '数量'), ('001', '20')])
    table += '</a:tbl></a:graphicData></a:graphic></p:graphicFrame>'
    data = {'[Content_Types].xml': '<Types/>', 'ppt/presentation.xml': presentation,
            'ppt/_rels/presentation.xml.rels': relationships([
                ('r1', 'slide', 'slides/slide2.xml', False), ('r2', 'slide', 'slides/slide1.xml', False),
                ('r3', 'slide', 'slides/slide3.xml', False)])}
    for index, contents in ((2, shape(content, placeholder='title') + shape('![远程图片](https://invalid.test/x)')), (1, table), (3, shape('隐藏材料'))):
        data['ppt/slides/slide' + str(index) + '.xml'] = '<p:sld xmlns:p="' + P + '" xmlns:a="' + A + '"' + (' show="0"' if index == 3 else '') + '><p:cSld><p:spTree>' + contents + '</p:spTree></p:cSld></p:sld>'
    data['ppt/slides/_rels/slide2.xml.rels'] = relationships([
        ('notes1', 'notesSlide', '../notesSlides/notesSlide2.xml', False),
        ('web1', 'hyperlink', 'https://invalid.test/private', True)])
    data['ppt/notesSlides/notesSlide2.xml'] = '<p:notes xmlns:p="' + P + '" xmlns:a="' + A + '"><p:cSld><p:spTree>' + shape('备注：数据来自原表', placeholder='body') + shape('999', '2', 'sldNum') + shape('2026-01-01', '3', 'dt') + '</p:spTree></p:cSld></p:notes>'
    if malicious:
        data.update(malicious)
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as package:
        for name, value in data.items():
            package.writestr(name, value)


class HandoutTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / 'deck.pptx'
        fixture(self.source)

    def tearDown(self):
        self.temp.cleanup()

    def test_relationship_order_hidden_notes_and_table(self):
        report = handout.extract(self.source)
        self.assertEqual(report['source_slide_count'], 3)
        self.assertEqual(report['included_slide_count'], 2)
        self.assertEqual(report['slides'][0]['part'], 'ppt/slides/slide2.xml')
        self.assertEqual(report['slides'][0]['notes'][0]['paragraphs'], ['备注：数据来自原表'])
        self.assertEqual(report['slides'][1]['body'][0]['rows'][1], ['001', '20'])
        self.assertEqual(report['skipped_slides'][0]['slide_number'], 3)
        self.assertTrue(any('外部' in value for value in report['slides'][0]['warnings']))

    def test_notes_off_and_hidden_in(self):
        report = handout.extract(self.source, include_hidden=True, include_notes=False)
        self.assertEqual(report['included_slide_count'], 3)
        self.assertEqual(report['slides'][0]['notes'], [])
        self.assertTrue(report['slides'][2]['hidden'])

    def test_cli_outputs_editable_text_and_preserves_input(self):
        before = handout.digest(self.source)
        output = self.root / 'result'
        with contextlib.redirect_stdout(io.StringIO()) as response:
            self.assertEqual(handout.main([str(self.source), '--output', str(output)]), 0)
        self.assertEqual(handout.digest(self.source), before)
        self.assertEqual(json.loads(response.getvalue())['formats'], ['Markdown', 'HTML', 'JSON'])
        self.assertEqual(set(item.name for item in output.iterdir()), {'handout.md', 'handout.html', 'source-map.json', 'warnings.json'})
        self.assertIn('备注：数据来自原表', (output / 'handout.md').read_text())
        self.assertNotIn('999', (output / 'handout.md').read_text())
        self.assertNotIn('![远程图片]', (output / 'handout.md').read_text())
        self.assertIn('<table>', (output / 'handout.html').read_text())

    def test_repeat_refuses_overwrite(self):
        report = handout.extract(self.source)
        output = handout.write_handout(report, self.root / 'result')
        before = (output / 'source-map.json').read_bytes()
        with self.assertRaises(handout.HandoutError):
            handout.write_handout(report, output)
        self.assertEqual((output / 'source-map.json').read_bytes(), before)

    def test_changed_source_has_new_hash_and_content(self):
        first = handout.extract(self.source)
        fixture(self.source, '第二版正文')
        second = handout.extract(self.source)
        self.assertNotEqual(first['source_sha256'], second['source_sha256'])
        self.assertEqual(second['slides'][0]['title'], '第二版正文')

    def test_html_text_is_escaped(self):
        fixture(self.source, '<script>alert(1)</script>')
        out = handout.write_handout(handout.extract(self.source), self.root / 'escaped')
        self.assertNotIn('<script>alert', (out / 'handout.html').read_text())
        self.assertIn('&lt;script&gt;', (out / 'handout.html').read_text())

    def test_bad_format_and_symlink_rejected(self):
        wrong = self.root / 'wrong.pptx'
        wrong.write_text('not a zip')
        with self.assertRaises(zipfile.BadZipFile):
            handout.extract(wrong)
        link = self.root / 'linked.pptx'
        link.symlink_to(self.source)
        with self.assertRaises(handout.HandoutError):
            handout.extract(link)

    def test_traversal_member_rejected(self):
        fixture(self.source, malicious={'../outside.xml': '<x/>'})
        with self.assertRaises(handout.HandoutError):
            handout.extract(self.source)

    def test_missing_relationship_and_dtd_rejected(self):
        fixture(self.source, malicious={'ppt/_rels/presentation.xml.rels': relationships([])})
        with self.assertRaises(handout.HandoutError):
            handout.extract(self.source)
        fixture(self.source, malicious={'ppt/notesSlides/notesSlide2.xml': '<!DOCTYPE x [<!ENTITY y "bad">]><x>&y;</x>'})
        with self.assertRaises(handout.HandoutError):
            handout.extract(self.source)


if __name__ == '__main__':
    unittest.main()
