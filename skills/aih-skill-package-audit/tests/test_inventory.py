import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("helper", ROOT / "scripts/inventory.py")
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)

import hashlib
import os

class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "skill"
        self.root.mkdir()
        (self.root / "SKILL.md").write_text("synthetic skill")
    def tearDown(self):
        self.temp.cleanup()
    def test_hash_exact(self):
        result = helper.inventory(self.root)
        self.assertEqual(result["file_count"], 1)
        self.assertEqual(result["files"][0]["sha256"], hashlib.sha256(b"synthetic skill").hexdigest())
    def test_nested_and_unicode(self):
        (self.root / "references").mkdir()
        (self.root / "references" / "中文.md").write_text("样例")
        result = helper.inventory(self.root)
        self.assertEqual(result["file_count"], 2)
        self.assertIn("references/中文.md", [r["path"] for r in result["files"]])
    def test_changed_bytes_change_hash(self):
        before = helper.inventory(self.root)["files"][0]["sha256"]
        (self.root / "SKILL.md").write_text("changed synthetic skill")
        self.assertNotEqual(before, helper.inventory(self.root)["files"][0]["sha256"])
    def test_file_symlink(self):
        external = Path(self.temp.name) / "external.txt"
        external.write_text("should not be read")
        (self.root / "link").symlink_to(external)
        with self.assertRaises(ValueError):
            helper.inventory(self.root)
    def test_directory_symlink(self):
        (self.root / "link").symlink_to(Path(self.temp.name), target_is_directory=True)
        with self.assertRaises(ValueError):
            helper.inventory(self.root)
    def test_root_symlink(self):
        link = Path(self.temp.name) / "root-link"
        link.symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(ValueError):
            helper.inventory(link)
    def test_hard_link(self):
        os.link(self.root / "SKILL.md", self.root / "duplicate.md")
        with self.assertRaises(ValueError):
            helper.inventory(self.root)
    def test_fifo(self):
        os.mkfifo(self.root / "pipe")
        with self.assertRaises(ValueError):
            helper.inventory(self.root)
    def test_file_limit(self):
        with self.assertRaises(ValueError):
            helper.inventory(self.root, max_file=2)
    def test_total_limit(self):
        with self.assertRaises(ValueError):
            helper.inventory(self.root, max_total=2)
    def test_count_limit(self):
        with self.assertRaises(ValueError):
            helper.inventory(self.root, max_files=0)
    def test_missing_entrypoint(self):
        empty = Path(self.temp.name) / "empty"
        empty.mkdir()
        with self.assertRaises(OSError):
            helper.inventory(empty)
    def test_no_modification(self):
        before = (self.root / "SKILL.md").stat().st_mtime_ns
        helper.inventory(self.root)
        self.assertEqual(before, (self.root / "SKILL.md").stat().st_mtime_ns)
    def test_stable_order(self):
        (self.root / "z.txt").write_text("z")
        (self.root / "a.txt").write_text("a")
        first = helper.inventory(self.root)
        self.assertEqual(first, helper.inventory(self.root))
        self.assertEqual([r["path"] for r in first["files"]], sorted(r["path"] for r in first["files"]))

if __name__ == "__main__":
    unittest.main()
