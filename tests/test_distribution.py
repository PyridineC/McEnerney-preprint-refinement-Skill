# SPDX-License-Identifier: MIT
"""Public package integrity and documentation checks."""
from collections import Counter
from pathlib import Path
import re
import shutil
import tempfile
import unittest
from zipfile import ZipFile

from tools.build_skill import ROOT, NAME, MANIFEST, SOURCE, build, collect

REF = SOURCE / "references"
ENTRY = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
GUIDES = "\n".join(p.read_text(encoding="utf-8") for p in REF.glob("*.md"))
MATRIX = (ROOT / "docs/rule-coverage.md").read_text(encoding="utf-8")
CASE = r"(?:FNV|OPN|RDR|TRO|TEC)-\d{2}"


class Distribution(unittest.TestCase):
    def test_manifest(self):
        self.assertEqual(len(collect(SOURCE)), 22)
        self.assertEqual(SOURCE.name, NAME)

    def test_metadata(self):
        self.assertTrue(ENTRY.startswith(f"---\nname: {NAME}\n"))
        self.assertIn("description:", ENTRY.split("---", 2)[1])
        self.assertIn("edition: public", ENTRY.split("---", 2)[1])
        self.assertIn("$" + NAME, (SOURCE / "agents/openai.yaml").read_text(encoding="utf-8"))

    def test_links_from_entry(self):
        local = re.findall(r"\]\(((?:scripts|references)/[^)]+)\)", ENTRY)
        self.assertEqual(sorted(local), sorted(set(MANIFEST) - {"agents/openai.yaml", "SKILL.md"}))

    def test_document_links(self):
        folders = [ROOT / "docs", ROOT / "examples", SOURCE]
        docs = list(ROOT.glob("*.md")) + [p for d in folders for p in d.rglob("*.md")]
        for path in docs:
            for link in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith(("https://", "#")):
                    continue
                target = (path.parent / link.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), (path, link))

    def test_cases(self):
        expected = {f"{prefix}-{n:02}" for prefix, count in
                    [("FNV", 1), ("OPN", 7), ("RDR", 10), ("TRO", 8), ("TEC", 14)]
                    for n in range(1, count + 1)}
        keys = re.findall(r"^#{1,2} (" + CASE + r") ", GUIDES, re.M)
        self.assertCountEqual(keys, expected)
        self.assertEqual(set(re.findall(CASE, GUIDES + ENTRY + MATRIX)), expected)
        self.assertFalse(re.search(r"^>\s", GUIDES, re.M))

    def test_candidates(self):
        rows = re.findall(r"^\| (\d\d) \| [^|]+\| [^|]+\| (\S+) \| ([LTD]) \|", MATRIX, re.M)
        self.assertEqual([int(r[0]) for r in rows], list(range(1, 41)))
        self.assertEqual(Counter(r[2] for r in rows), {"L": 13, "T": 19, "D": 8})
        for number, owner, permission in rows:
            body = GUIDES.split("## " + owner + " ", 1)[1].split("\n## ", 1)[0]
            if owner.startswith("G"):
                self.assertEqual(permission, "D")
                self.assertIn("**" + number + " ·", body)
            elif owner == "E4.2":
                self.assertIn(f"**{number} · {permission}.", body)
            else:
                self.assertIn(number, body.splitlines()[0])
                self.assertTrue(body.splitlines()[0].endswith(" · " + permission))

    def test_decision_count(self):
        self.assertEqual(len(set(re.findall(r"^## (E\d\.\d) ", GUIDES, re.M))), 30)
        self.assertEqual(len(set(re.findall(r"^## (G\d) ", GUIDES, re.M))), 5)
        self.assertEqual(len(set(re.findall(r"^\| (S\d\.\d) ", MATRIX, re.M))), 46)

    def test_notices(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8").strip()
        for script in (SOURCE / "scripts").glob("*.py"):
            text = script.read_text(encoding="utf-8")
            self.assertIn(license_text, re.sub(r"^# ?", "", text, flags=re.M))
        self.assertIn("https://creativecommons.org/licenses/by/4.0/", ENTRY)
        self.assertIn("PyridineC", ENTRY)

    def test_unknown_or_missing_files(self):
        with tempfile.TemporaryDirectory() as d:
            copy = Path(d) / NAME
            shutil.copytree(SOURCE, copy)
            extra = copy / ".unexpected"
            extra.write_bytes(b"unexpected")
            with self.assertRaises(ValueError):
                collect(copy)
            extra.unlink()
            (copy / "SKILL.md").unlink()
            with self.assertRaises(ValueError):
                collect(copy)

    def test_rebuild(self):
        with tempfile.TemporaryDirectory() as d:
            path = build(Path(d))
            self.assertEqual(path.read_bytes(), build(Path(d)).read_bytes())
            with ZipFile(path) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(archive.namelist(), [NAME + "/" + p for p in MANIFEST])
                for rel, data in collect(SOURCE).items():
                    self.assertEqual(archive.read(NAME + "/" + rel), data)


if __name__ == "__main__":
    unittest.main()
