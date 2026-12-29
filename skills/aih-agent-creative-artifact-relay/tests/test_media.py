import copy
import hashlib
import importlib.util
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('media',ROOT/'scripts/verify_media.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'ffmpeg/ffprobe required for real fixture tests')
class MediaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(); cls.root=Path(cls.tmp.name)
        common=[shutil.which('ffmpeg'),'-nostdin','-v','error','-f','lavfi','-i','color=c=blue:s=320x240:r=25:d=1']
        subprocess.run(common+['-c:v','mpeg4','-q:v','5','-an',str(cls.root/'silent.mp4')],check=True,capture_output=True,timeout=30)
        subprocess.run(common+['-f','lavfi','-i','sine=frequency=440:duration=1','-c:v','mpeg4','-q:v','5','-c:a','aac','-shortest',str(cls.root/'audio.mp4')],check=True,capture_output=True,timeout=30)
    @classmethod
    def tearDownClass(cls): cls.tmp.cleanup()
    def setUp(self):
        self.d={'target_online':True,'shots':[{'shot_id':'s1','job_id':'synthetic-job','rights_ref':'synthetic-owned-pattern',
           'path':'audio.mp4','sha256':hashlib.sha256((self.root/'audio.mp4').read_bytes()).hexdigest(),
           'width':320,'height':240,'duration_min':0.9,'duration_max':1.2,'audio_required':True}]}
    def result(self): return m.verify(self.d,self.root)
    def test_real_audio_video_checked(self):
        r=self.result(); self.assertEqual(r['delivery_state'],'ready_for_editor_review'); self.assertFalse(r['project_imported'])
        self.assertTrue(r['shots'][0]['observed']['has_audio'])
    def test_missing_audio(self):
        s=self.d['shots'][0]; s.update(path='silent.mp4',sha256=hashlib.sha256((self.root/'silent.mp4').read_bytes()).hexdigest())
        self.assertIn('required audio missing',self.result()['shots'][0]['issues'])
    def test_explicit_silent_allowed(self):
        s=self.d['shots'][0]; s.update(path='silent.mp4',audio_required=False,sha256=hashlib.sha256((self.root/'silent.mp4').read_bytes()).hexdigest())
        self.assertEqual(self.result()['delivery_state'],'ready_for_editor_review')
    def test_hash_mismatch(self):
        self.d['shots'][0]['sha256']='0'*64
        self.assertIn('hash mismatch',self.result()['shots'][0]['issues'])
    def test_dimensions(self):
        self.d['shots'][0]['width']=720
        self.assertIn('dimensions mismatch',self.result()['shots'][0]['issues'])
    def test_duration(self):
        self.d['shots'][0].update(duration_min=2,duration_max=3)
        self.assertIn('duration out of range',self.result()['shots'][0]['issues'])
    def test_offline_never_imported(self):
        self.d['target_online']=False; r=self.result()
        self.assertEqual(r['delivery_state'],'waiting_for_device'); self.assertFalse(r['project_imported'])
    def test_traversal(self):
        self.d['shots'][0]['path']='../private.mp4'
        self.assertIn('path outside root',self.result()['shots'][0]['issues'])
    def test_missing_dependency(self):
        with patch.object(m.shutil,'which',return_value=None):
            self.assertIn('ffprobe missing; metadata unverified',self.result()['shots'][0]['issues'])
    def test_html_masquerading_as_video(self):
        (self.root/'error.mp4').write_text('<html>Error</html>')
        s=self.d['shots'][0]; s.update(path='error.mp4',sha256=hashlib.sha256((self.root/'error.mp4').read_bytes()).hexdigest())
        self.assertEqual(self.result()['delivery_state'],'needs_rework_or_verification')
