#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# MIT License
#
# Copyright (c) 2026 PyridineC
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
"""Emit a unified UTF-8 patch on stdout and coverage notes on stderr."""
import argparse
import difflib
import json
from pathlib import Path
import shutil
import stat
import subprocess
import sys

sys.dont_write_bytecode = True
from source_audit import as_text, pairs, read_pair


def lines(text):
    # Avoid splitting on Unicode paragraph separators. Retain CRLF.
    parts = text.split("\n")
    return [line + "\n" for line in parts[:-1]] + ([parts[-1]] if parts[-1] else [])


def render_marked(a, b, destination):
    if a.suffix.lower() != ".tex" or b.suffix.lower() != ".tex" or not a.is_file() or not b.is_file():
        raise ValueError("Marked output requires two standalone .tex files")
    if destination.suffix.lower() != ".tex" or destination.exists() or destination.is_symlink():
        raise ValueError("Specify a fresh .tex destination")
    if as_text(read_pair(a, b)) is None:
        raise ValueError("Marked output requires UTF-8 text")
    tool = shutil.which("latexdiff")
    if not tool:
        raise ValueError("latexdiff is unavailable")
    result = subprocess.run([tool, str(a.resolve()), str(b.resolve())], capture_output=True,
                            timeout=90, stdin=subprocess.DEVNULL, check=False)
    if result.returncode or not result.stdout.strip():
        raise ValueError("latexdiff produced no usable output (exit %d)" % result.returncode)
    with destination.open("xb") as target:
        target.write(result.stdout)
    return result.stderr.decode("utf-8", "replace").strip()[:500]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revised", type=Path)
    parser.add_argument("--latexdiff", type=Path, metavar="NEW_TEX",
                        help="Also create a marked file for a trusted standalone pair")
    args = parser.parse_args()
    report = {"patch_files": 0, "insertions": 0, "deletions": 0, "warnings": []}
    warnings = report["warnings"]
    try:
        for name, a, b in pairs(args.original, args.revised):
            data = read_pair(a, b)
            if data is None:
                warnings.append([name, "symlink or special file omitted"])
                continue
            if a and b:
                if stat.S_IMODE(a.stat().st_mode) != stat.S_IMODE(b.stat().st_mode):
                    warnings.append([name, "permissions differ"])
                if data[0] == data[1]:
                    continue
            if any(ord(c) < 32 or c in '"\\' for c in name):
                warnings.append([name, "unsupported patch path"])
                continue
            text = as_text(data)
            if text is None or (not text[0] and not text[1]):
                warnings.append([name, "binary, non-UTF-8 or empty inventory change omitted"])
                continue
            if any("\r" in s.replace("\r\n", "") for s in text):
                warnings.append([name, "bare CR requires a format-aware comparison"])
                continue
            report["patch_files"] += 1
            old = "a/" + name + "\t" if a else "/dev/null"
            new = "b/" + name + "\t" if b else "/dev/null"
            diff = difflib.unified_diff(lines(text[0]), lines(text[1]), fromfile=old, tofile=new)
            for index, line in enumerate(diff):
                if index >= 2 and line[0] in "+-":
                    report["insertions" if line[0] == "+" else "deletions"] += 1
                if not line.endswith("\n"):
                    line += "\n\\ No newline at end of file\n"
                sys.stdout.buffer.write(line.encode("utf-8"))
        sys.stdout.buffer.flush()
    except (ValueError, OSError) as exc:
        report["error"] = str(exc)
        print(json.dumps(report), file=sys.stderr)
        return 2
    if args.latexdiff:
        try:
            message = render_marked(args.original, args.revised, args.latexdiff)
            report["marked"] = str(args.latexdiff)
            if message:
                warnings.append(["latexdiff", message])
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            warnings.append(["latexdiff", str(exc)])
    print(json.dumps(report), file=sys.stderr)
    return int(bool(warnings))


if __name__ == "__main__":
    sys.exit(main())
