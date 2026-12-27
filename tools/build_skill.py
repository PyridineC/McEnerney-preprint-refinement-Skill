#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build only the 22 explicitly listed skill files, in a stable order."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "mcenerney-preprint-refinement"
SOURCE = ROOT / "skills" / NAME
GUIDES = (
    "workflow", "output", "verification", "editorial-safeguards", "latex",
    "e1-attribution", "e2-comparison", "e3-contrast", "e4-consequences",
    "e5-scope", "e6-reference", "e7-progression", "e8-economy-and-voice",
    "cases-fnv", "cases-openings", "cases-readers", "cases-trouillot", "cases-technical",
)
MANIFEST = tuple(sorted([
    "SKILL.md", "agents/openai.yaml", "scripts/source_audit.py", "scripts/make_diff.py",
    *("references/" + name + ".md" for name in GUIDES),
]))


def collect(source):
    """Reject missing files, hidden extras and symlinks before creating output."""
    if source.is_symlink() or not source.is_dir() or source.parent.is_symlink():
        raise ValueError("Expected a real skill directory")
    invalid = []
    found = {}
    for path in source.rglob("*"):
        rel = path.relative_to(source).as_posix()
        if path.is_symlink():
            invalid.append(rel)
        elif path.is_dir():
            if rel not in {"scripts", "references", "agents"}:
                invalid.append(rel)
        elif path.is_file() and rel in MANIFEST:
            found[rel] = path.read_bytes()
        else:
            invalid.append(rel)
    missing = sorted(set(MANIFEST) - set(found))
    if missing or invalid:
        raise ValueError(f"Unexpected entries {invalid}. Missing files {missing}.")
    return found


def build(target):
    payload = collect(SOURCE)
    target.mkdir(parents=True, exist_ok=True)
    if target.is_symlink():
        raise ValueError("Output directory cannot be a symlink")
    output = target / (NAME + ".zip")
    if output.is_symlink():
        raise ValueError("Refusing a linked output path")
    with TemporaryDirectory(dir=target) as folder:
        temp = Path(folder) / output.name
        with ZipFile(temp, "x") as archive:
            for path in MANIFEST:
                item = ZipInfo(NAME + "/" + path, date_time=(2026, 12, 26, 0, 0, 0))
                item.create_system = 3
                item.external_attr = (0o100755 if path.endswith(".py") else 0o100644) << 16
                archive.writestr(item, payload[path], ZIP_DEFLATED, compresslevel=9)
        with ZipFile(temp) as archive:
            if archive.testzip() or archive.namelist() != [f"{NAME}/{p}" for p in MANIFEST]:
                raise ValueError("Archive inventory or CRC mismatch")
            if any(archive.read(f"{NAME}/{p}") != payload[p] for p in MANIFEST):
                raise ValueError("Archive payload mismatch")
        temp.replace(output)
    return output


if __name__ == "__main__":
    result = build(ROOT / "dist")
    print(hashlib.sha256(result.read_bytes()).hexdigest(), result.name)
