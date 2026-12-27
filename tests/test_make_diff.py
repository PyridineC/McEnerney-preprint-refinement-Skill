# SPDX-License-Identifier: MIT
"""Check plain patches, omitted inputs and the optional marked-file path."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "skills/mcenerney-preprint-refinement/scripts/make_diff.py"


def diff(*args, env=None):
    r = subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, env=env)
    return r.returncode, r.stdout, json.loads(r.stderr)


class Patches(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.a, self.b = self.root / "original", self.root / "revision"
        self.a.mkdir()
        self.b.mkdir()
        self.x, self.y = self.a / "a case.tex", self.b / "a case.tex"
        self.x.write_bytes("naïve".encode())
        self.y.write_bytes("café".encode())

    def test_same(self):
        self.assertEqual(diff(self.a, self.a)[:2], (0, b""))

    def test_utf8(self):
        code, patch, log = diff(self.a, self.b)
        self.assertEqual((code, log["patch_files"]), (0, 1))
        self.assertEqual(patch.count(b"No newline at end of file"), 2)
        self.assertIn("+café", patch.decode())

    @unittest.skipUnless(shutil.which("patch"), "GNU patch required for replay")
    def test_replay(self):
        (self.a / "removed.txt").write_bytes(b"Deleted\n")
        (self.b / "added.txt").write_bytes(b"Added\n")
        code, patch, log = diff(self.a, self.b)
        self.assertEqual((code, log["insertions"], log["deletions"]), (0, 2, 2))
        subprocess.run(["patch", "--batch", "-p1", "-d", self.a], input=patch, check=True, capture_output=True)
        self.assertEqual({p.name: p.read_bytes() for p in self.a.iterdir()},
                         {p.name: p.read_bytes() for p in self.b.iterdir()})

    def test_crlf(self):
        self.x.write_bytes(b"A\r\n")
        self.y.write_bytes(b"B\r\n")
        self.assertIn(b"-A\r\n+B\r\n", diff(self.x, self.y)[1])

    def test_unsupported_bytes(self):
        for data in (b"x\x00b", b"\xff", b"A\rB"):
            self.y.write_bytes(data)
            self.assertEqual(diff(self.x, self.y)[:2], (1, b""))

    def test_empty_addition(self):
        (self.b / "empty").touch()
        code, _, log = diff(self.a, self.b)
        self.assertEqual((code, log["warnings"][0][0]), (1, "empty"))

    def test_preserve_existing_file(self):
        before = self.y.read_bytes()
        code, patch, log = diff(self.x, self.y, "--latexdiff", self.y)
        self.assertEqual(code, 1)
        self.assertTrue(patch and log["warnings"])
        self.assertEqual(self.y.read_bytes(), before)

    def test_missing_renderer(self):
        dest = self.root / "marked.tex"
        code, patch, log = diff(self.x, self.y, "--latexdiff", dest, env=dict(os.environ, PATH=""))
        self.assertEqual((code, patch), (1, diff(self.x, self.y)[1]))
        self.assertIn("unavailable", log["warnings"][0][1])
        self.assertFalse(dest.exists())

    def test_directory_cannot_be_marked(self):
        self.assertEqual(diff(self.a, self.b, "--latexdiff", self.root / "dest.tex")[0], 1)

    def test_invalid_inputs(self):
        for args in ((self.a, self.y), (self.b, self.root), (self.x, self.root / "missing")):
            self.assertEqual(diff(*args)[0], 2)

    def test_symlink(self):
        before = diff(self.a, self.b)[1]
        try:
            (self.a / "link").symlink_to(self.y)
        except OSError:
            self.skipTest("This environment cannot create symlinks")
        self.assertEqual(diff(self.a, self.b)[:2], (1, before))
        self.assertEqual(diff(self.a / "link", self.y)[0], 2)


if __name__ == "__main__":
    unittest.main()
