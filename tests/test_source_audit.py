# SPDX-License-Identifier: MIT
"""CLI regression tests. Only temporary copies of manuscripts are writable."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "skills/mcenerney-preprint-refinement/scripts/source_audit.py"


def audit(*args):
    r = subprocess.run([sys.executable, str(TOOL), *args], capture_output=True)
    return r.returncode, json.loads(r.stdout)


def reasons(report):
    return {r for finding in report["findings"] for r in finding["reasons"]}


class SourceAudit(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        self.a = self.root / "old"
        self.b = self.root / "new"
        self.a.mkdir()
        self.b.mkdir()

    def pair(self, x, y, name="sample.tex"):
        for directory, value in ((self.a, x), (self.b, y)):
            (directory / name).write_bytes(value if isinstance(value, bytes) else value.encode())
        return audit(self.a, self.b)

    def test_identical(self):
        status, data = self.pair("A", "A")
        self.assertEqual((status, data["changed"]), (0, []))

    def test_agreement(self):
        status, data = self.pair(r"For $n>0$, \cite{a} apply.", r"For $n>0$, \cite{a} applies.")
        self.assertEqual((status, data["findings"]), (0, []))

    def test_known_limit(self):
        status, data = self.pair("It may improve.", "It improves.")
        self.assertEqual(status, 0)
        self.assertEqual(data["changed"], ["sample.tex"])

    def test_math_and_code(self):
        for template in (r"$X$", r"$$X$$", r"\[X\]", r"\(X\)",
                         r"\begin{align*}x&=X\end{align*}", r"\begin{verbatim}X\end{verbatim}"):
            with self.subTest(template=template):
                status, data = self.pair(template, template.replace("X", "Y"))
                self.assertEqual(status, 1)
                self.assertIn("math_or_verbatim", reasons(data))

    def test_keys(self):
        for cmd in (r"\cref", r"\label", r"\citep[see][p. 8]", r"\eqref", r"\input"):
            with self.subTest(cmd=cmd):
                status, data = self.pair(cmd + "{a}", cmd + "{b}")
                self.assertEqual(status, 1)
                self.assertIn("keys_or_arguments", reasons(data))

    def test_source_patterns(self):
        for old, new, reason in (
            ("40 ms", "40 ns", "numbers_or_units"), ("0.50", "0.5", "numbers_or_units"),
            (r"\newcommand{\x}{atom}", r"\newcommand{\x}{ion}", "definitions_or_control"),
            ("% one", "% two", "comments"), (r"\emph{text}", r"\emph{text", "delimiters"),
            ("“A”", "“B”", "quotations"), ("x\n", "x", "final_newline"),
            ("x\r\n", "x\n", "line_endings"), ("a b", "a  b", "whitespace_only"),
            (b"\xff", b"\xfe", "binary_or_non_utf8"), ("abc", "", "emptied_or_filled"),
            (r"\emph{word}", r"\textit{word}", "commands")
        ):
            with self.subTest(reason=reason):
                status, data = self.pair(old, new)
                self.assertEqual(status, 1)
                self.assertIn(reason, reasons(data))

    def test_other_formats(self):
        for old, new, file, flag in (
            ("A", "B", "paper.bib", "non_prose_file"),
            ("[a](x)", "[a](y)", "paper.md", "markup"),
            ("`token`", "`other`", "paper.md", "markup"),
        ):
            with self.subTest(old=old):
                self.assertIn(flag, reasons(self.pair(old, new, file)[1]))

    def test_scope(self):
        self.pair("A", "B", "one.tex")
        self.pair("C", "D", "two.tex")
        status, r = audit(self.a, self.b, "--allow", "one.tex")
        self.assertEqual(status, 1)
        self.assertIn("outside_scope", reasons(r))
        self.assertEqual(audit(self.a, self.b, "--allow", "one.tex", "--allow", "two.tex")[0], 0)
        self.assertEqual(audit(self.a, self.b, "--allow", "typo.tex")[0], 2)

    def test_inventory(self):
        (self.a / "one.txt").write_bytes(b"old")
        (self.b / "two.txt").write_bytes(b"new")
        self.assertTrue({"added", "removed"} <= reasons(audit(self.a, self.b)[1]))

    def test_bad_inputs(self):
        self.pair("A", "B")
        for pair in ((self.root, self.a), (self.a, self.root / "missing"),
                     (self.a, self.b / "sample.tex")):
            self.assertEqual(audit(*pair)[0], 2)

    def test_symlinks(self):
        try:
            (self.a / "link").symlink_to(self.b, target_is_directory=True)
        except OSError:
            self.skipTest("This environment cannot create symlinks")
        self.assertIn("symlink_or_special_file", reasons(audit(self.a, self.b)[1]))
        self.assertEqual(audit(self.a / "link", self.b)[0], 2)

    def test_paper(self):
        for p in (ROOT / "examples/full-manuscript").glob("*.tex"):
            for d in (self.a, self.b):
                (d / p.name).write_bytes(p.read_bytes())
        (self.b / "results.tex").write_bytes((ROOT / "tests/fixtures/results-revised.tex").read_bytes())
        status, data = audit(self.a, self.b, "--allow", "results.tex")
        self.assertEqual(status, 0)
        self.assertEqual(data["changed"], ["results.tex"])


if __name__ == "__main__":
    unittest.main()
