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
"""Read-only source comparison. Findings call for human review, never auto-repair."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys


def inventory(path):
    """Inventory ordinary files without following symlink entries."""
    if path.is_symlink():
        raise ValueError("A comparison root must not be a symlink")
    if path.is_file():
        return {path.name: path}
    if not path.is_dir():
        raise ValueError("Expected a file or directory: " + str(path))
    entries = {}
    pending = [path]
    while pending:
        for p in sorted(pending.pop().iterdir()):
            if p.name == ".git":
                continue
            if not p.is_symlink() and p.is_dir():
                pending.append(p)
            else:
                entries[p.relative_to(path).as_posix()] = p
    return entries


def pairs(left, right):
    a, b = inventory(left), inventory(right)
    if left.is_dir() != right.is_dir():
        raise ValueError("Compare two files or two directories")
    if left.is_file():
        return [(left.name, left, right)]
    x, y = left.resolve(), right.resolve()
    if x in y.parents or y in x.parents:
        raise ValueError("Comparison trees must not be nested")
    return [(k, a.get(k), b.get(k)) for k in sorted(set(a) | set(b))]


def kind(path):
    if path is None:
        return "absent"
    mode = path.lstat().st_mode
    if stat.S_ISLNK(mode):
        return "symlink"
    return "regular" if stat.S_ISREG(mode) else "special"


def read_pair(a, b):
    if any(kind(p) not in ("absent", "regular") for p in (a, b)):
        return None
    return tuple(b"" if p is None else p.read_bytes() for p in (a, b))


def as_text(blobs):
    if any(b"\x00" in s for s in blobs):
        return None
    try:
        return tuple(s.decode("utf-8") for s in blobs)
    except UnicodeDecodeError:
        return None


NUMBER = re.compile(r"(?<!\w)[+\-−±]?(?:\d+(?:[.,]\d+)*|\.\d+)(?:[eE][+\-]?\d+)?"
                    r"(?:[ \t\u00a0~]*(?:\\?%|°[CF]?|[fpnumkMGTµμ]?(?:Hz|s|m|g|B|W|V|Pa|J|K|bit|bps)\b))?")
MATH = re.compile(r"\\begin\{(equation\*?|align(?:at)?\*?|gather\*?|multline\*?|displaymath|math|"
                  r"flalign\*?|eqnarray\*?|verbatim\*?|lstlisting|minted|tikzpicture|split)\}"
                  r".*?\\end\{\1\}|\\\[.*?\\\]|\\\(.*?\\\)|"
                  r"(?<!\\)\$\$.*?(?<!\\)\$\$|(?<!\\)\$(?:\\.|[^$\\])*?\$", re.S)
COMMAND = re.compile(r"\\(?:[a-zA-Z@]+\*?|[^\r\n])")
KEY = re.compile(r"\\(?:[a-zA-Z]*cite[a-zA-Z]*|[a-zA-Z]*ref(?:range)?|label|tag|begin|end|"
                 r"input|include(?:only)?|bibliographystyle|bibliography|addbibresource|url|"
                 r"href|includegraphics|documentclass|usepackage|SI|qty|num|unit)\*?"
                 r"(?:\s*\[[^\]]*\])*\s*\{(?:[^{}]|\{[^{}]*\})*\}"
                 r"(?:\s*\{[^{}]*\})?", re.I)
FRAGILE = re.compile(r"\\(?:[a-zA-Z]*command|[a-zA-Z]*environment|def|gdef|xdef|edef|let|"
                     r"DeclareMathOperator|newtheorem|verb\*?|catcode|csname|write\d*|if\w*|"
                     r"else|fi|directlua|special|[a-zA-Z]*input)\b[^\r\n]*")
MD = re.compile(r"(?ms)^```.*?^```|^~~~.*?^~~~|`[^`\n]+`|\]\([^)\n]*\)|\[@[^\]\n]+\]")
COMMENT = re.compile(r"(?<!\\)%[^\r\n]*")
QUOTE = re.compile(r'“[^”]*”|"[^"\r\n]+"|``.*?\'\'', re.S)


def matches(pattern, s):
    return [m.group() for m in pattern.finditer(s)]


def protected(text, suffix):
    out = {"numbers_or_units": matches(NUMBER, text), "quotations": matches(QUOTE, text),
           "line_endings": sorted(set(re.findall(r"\r\n|\r|\n", text))),
           "final_newline": text.endswith(("\n", "\r")), "bom": text.startswith("\ufeff")}
    if suffix in (".tex", ".ltx", ".md", ".markdown"):
        out.update(math_or_verbatim=matches(MATH, text), commands=matches(COMMAND, text),
                   keys_or_arguments=matches(KEY, text), definitions_or_control=matches(FRAGILE, text),
                   delimiters=matches(re.compile(r"(?<!\\)[{}$~&^_]"), text))
    if suffix in (".tex", ".ltx"):
        out["comments"] = matches(COMMENT, text)
    if suffix in (".md", ".markdown"):
        out["markup"] = matches(MD, text)
    return out


def changes(original, revision, suffix):
    reasons = []
    if suffix not in (".tex", ".ltx", ".md", ".markdown", ".txt"):
        reasons.append("non_prose_file")
    decoded = as_text((original, revision))
    if decoded is None:
        return reasons + ["binary_or_non_utf8"]
    a, b = decoded
    if a.split() == b.split():
        reasons.append("whitespace_only")
    if abs(len(a.splitlines()) - len(b.splitlines())) > max(5, len(a.splitlines()) // 4):
        reasons.append("large_line_count_change")
    if bool(a.strip()) != bool(b.strip()):
        reasons.append("emptied_or_filled")
    left, right = protected(a, suffix), protected(b, suffix)
    reasons.extend(key for key in left if left[key] != right[key])
    return reasons


def audit(left, right, allow):
    items = pairs(left, right)
    if set(allow) - {row[0] for row in items}:
        raise ValueError("An allowed path is missing from both inputs")
    report = {"entries": len(items), "changed": [], "findings": [], "ignored": [".git"]}
    for name, a, b in items:
        data = read_pair(a, b)
        flags = []
        if a is None or b is None:
            flags.append("added" if a is None else "removed")
        if data is None:
            flags.append("symlink_or_special_file")
            changed = (kind(a) != kind(b) or
                       (kind(a) == "symlink" and os.readlink(a) != os.readlink(b)))
        else:
            changed = data[0] != data[1] or a is None or b is None
            if a and b and stat.S_IMODE(a.stat().st_mode) != stat.S_IMODE(b.stat().st_mode):
                flags.append("permissions")
                changed = True
            if changed:
                flags.extend(changes(*data, PurePosixPath(name).suffix.lower()))
                if left.is_file() and left.suffix.lower() != right.suffix.lower():
                    flags.append("file_type")
        if changed:
            report["changed"].append(name)
            if allow and name not in allow:
                flags.append("outside_scope")
        if flags:
            report["findings"].append({"path": name, "reasons": flags})
    report["status"] = "review" if report["findings"] else "no_flags"
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revised", type=Path)
    parser.add_argument("--allow", action="append", default=[], metavar="RELATIVE_PATH",
                        help="Exact relative path. Repeat for multiple authorized files.")
    args = parser.parse_args()
    try:
        report = audit(args.original, args.revised, args.allow)
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "error", "error": str(exc)}))
        return 2
    print(json.dumps(report, indent=2))
    return int(bool(report["findings"]))


if __name__ == "__main__":
    sys.exit(main())
