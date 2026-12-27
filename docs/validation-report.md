# Public Edition verification · 1.0.0

**Review date** · December 26, 2026  
**Maintainer** · PyridineC  
**Scope** · Portable release, repository examples and local automation. The test set covers representative editing decisions and observable file behavior.

## Summary

| Check | Result |
| --- | --- |
| Package layout | One skill directory, 22 files, 20 local resources linked from the entry |
| Editorial trace | 40 candidate IDs, 30 suboperations, 5 safeguards and 46 acceptance criteria |
| Teaching examples | 40 constructed cases across 5 guides |
| Automated suite | 33 tests passed under each of Python 3.12.16 and 3.13.5 on Linux |
| Editorial samples | Three independent tasks covering R1, R2 and R3 |
| TeX integration | The original and revised projects each built twice. The final logs had no warnings. |
| Metadata | The skill entry passed the format validator. Citation metadata passed the CFF 1.2.0 JSON schema. |
| Archive checks | The manifest, names, CRC and byte comparisons passed. Rebuilding with the same environment produced identical bytes. |

The installable archive built for this release has SHA-256 digest `76f09dc1b3e6b1eee2fdf727ec11f09c545e00e05203555093094b39dfcfd2ec`. The 33 tests comprise 12 source-audit tests, 11 patch tests and 10 distribution tests. Parameterized cases inside a test do not increase the count. The semantic limitation below is an explicit negative control. A passing test for that limitation means the test reproduced the known behavior.

## Three independent editing samples

Each sample started in a separate context with the public entry and the material to review. The reference answers were withheld. These are individual observations, not estimates of accuracy.

### R1 · A complete TeX paper

The editor received the [three source files](../examples/full-manuscript/README.md). Only two verbs in `results.tex` changed. The count of occupied slots remained bounded for every arrival sequence, and the numerical check remained limited to periodic arrivals. The editor retained the repeated counter name and the open question in Discussion.

A separate comparison verified the same three source paths before and after, a clean audit with `--allow results.tex` and one patch containing two added and two deleted lines. Applying the patch to an untouched copy reproduced the revised files byte for byte. The result matched the [fixture](../tests/fixtures/results-revised.tex).

The original and revised copies were compiled separately using pdfLaTeX, shell escape disabled, with the same temporary TeX format and fonts. Both final logs were free of undefined references, warnings and box messages. Normalized PDF text differed only at the two verbs. This does not establish visual equivalence for arbitrary layouts.

### R2 · A single sentence

Given a threshold and a loose connector as competing explanations, the reviewer used the explicit intervention in Methods to identify the threshold as the tested hypothesis. The returned sentence preserved the open question. The more recent mention of a connector did not control the edit. See the [targeted example](../examples/targeted-refinement/README.md).

### R3 · No writeback

The reviewer identified two possible clocks, the missing link between three traces and one interval, and the singular noun following a plural count. The output assigned P0, P1 and P2 respectively and contained no replacement passage. The [diagnostic example](../examples/diagnostic-review/README.md) incorporates the additional ambiguity about the interval.

## Provenance and package checks

The case files contain original scenarios. They were checked for residual quotation blocks and compared with the text of the source handout using normalized word sequences. All matches of six consecutive normalized words were institutional or bibliographic wording. This threshold was a screening choice and has no legal significance. The check is a screen for accidental copying. It cannot certify legal clearance. No handout, lecture transcript, personal file path or manuscript from a user is included.

The [coverage matrix](rule-coverage.md) maps 13 local, 19 text-grounded and 8 diagnostic candidates to their primary guide. The checks verify identifiers, permissions and links. They do not prove that a future model will choose every operation correctly.

## Reproduction

From a clean checkout, run the following commands.

```sh
python -m unittest discover -s tests -v
python tools/build_skill.py
```

The automated suite needs only Python's standard library. Patch replay also uses the `patch` executable and skips that test when it is unavailable. Symlink tests can be skipped by a host without link support. Local release testing included these checks. The PDF compilation, CFF schema check, comparison with the external handout and editorial samples were additional release checks. They are outside the ordinary automation.

## Limits

- The audit lists the file change from “It may improve.” to “It improves.” but raises no protected-pattern warning. Editors must separately check evidential strength, citation ownership, quantities and scope.
- TeX scanning uses patterns and cannot evaluate every macro. A file allow list cannot enforce sentence boundaries. The diff tool reports unsupported inputs and may omit them from its patch.
- The optional external `latexdiff` renderer was unavailable. Its missing-tool fallback and overwrite protection were tested. Successful marked output was not tested.
- Native Word change tracking, independent verification of an entire paper, automatic skill discovery and hosted workflow execution were not tested. Only the local commands and workflow configuration were checked. No publication or installation into another account was performed.
