# McEnerney Preprint Refinement

**Public Edition 1.0.0** · [Install](#installation) · [Examples](#examples) · [Rule coverage](docs/rule-coverage.md) · [Validation report](docs/validation-report.md)

An AI editing skill for English research papers and preprints, inspired by Larry McEnerney’s teaching. It refines prose while preserving scientific claims, technical notation, and the author’s voice. Supports full drafts, selected passages, and read-only review.

## What changes?

Consider one sentence in a manuscript.

> The upper bound in Eq. (1) hold for every arrival sequence.

A useful edit changes **hold** to **holds**. Now suppose the next sentence says that only periodic arrivals were tested. Moving that restriction into the first sentence would narrow the theorem to the experiment. The skill checks for changes like this even when they would make the paragraph sound smoother.

Use it with a complete draft or a passage from one. The author supplies the argument, results and reasons for the research. The skill can flag an unresolved inference, leave a deliberate repetition intact or return an entire paragraph unchanged. Literature searches, contribution assessment, translation and drafting from notes are outside its scope.

## Installation

The invocation name is `mcenerney-preprint-refinement`. The repository is `McEnerney-preprint-refinement-Skill`.

1. For a client that imports skill archives, choose **`mcenerney-preprint-refinement-public-v1.0.0.zip`** from a release or use the locally built ZIP. Select the installable archive instead of the repository's source download.
2. For a client that discovers skill folders, copy the entire folder containing [the skill entry](skills/mcenerney-preprint-refinement/SKILL.md) under the client's skills directory. Keep the entry, interface, references and scripts together.
3. Check that the entry identifies the **Public Edition** before editing a paper. If the same skill name is already in use, choose a separate profile, environment or project where only one edition is active. Do not overwrite an existing installation.

A typical project-local layout in clients supporting `.agents/skills` is `.agents/skills/mcenerney-preprint-refinement/SKILL.md`. The prose instructions work without an external service or a local copy of the lecture. The two file tools use the Python standard library. The tools and repository tests were exercised on Python 3.12 and 3.13.

### Build the installable ZIP

From the repository root, run the following commands with Python available as `python`.

```sh
python -m unittest discover -s tests -v
python tools/build_skill.py
```

The public release asset is a renamed copy of the build output. The builder verifies a 22-file manifest, creates `dist/mcenerney-preprint-refinement.zip`, checks each archived file against the source and prints the SHA-256 digest. It rejects extra files in the skill directory. A new build replaces the generated ZIP in `dist/`. The [workflow](.github/workflows/validate.yml) runs the tests and build without publishing anything.

## Examples

| Request | Example | Output |
| --- | --- | --- |
| Polish a complete paper | [R1 · Full manuscript](examples/full-manuscript/README.md) | A complete, clean manuscript and a short account of consequential edits |
| Revise one passage | [R2 · Targeted refinement](examples/targeted-refinement/README.md) | Only the authorized text changes. Other sections supply evidence. |
| Identify reading problems | [R3 · Diagnostic review](examples/diagnostic-review/README.md) | Located findings and author questions. The source stays untouched. |

Copy a request like this into a client that supports named skills.

```text
Use $mcenerney-preprint-refinement to polish only the Results section.
Read Methods for context. Keep the scope of every claim, preserve LaTeX,
and tell me where you need an author decision.
```

Use **Clean** for the revised text alone, **Standard** for selected reasons or **Annotated** for detailed comparisons. Read-only review remains read-only at every presentation level. Standard Review is the default. Ask for Independent Verification when an isolated second reading is available.

## How it works

The editor locates a reader difficulty before choosing a guide. The eight guides cover attribution, comparison, contrast, intellectual consequences, scope, reference, progression, and economy and voice. All edits are subject to five safeguards. The [design notes](docs/design-philosophy.md) explain how competing edits are resolved.

The package includes 40 fictional examples. The [source map](docs/sources.md) connects their editorial questions to the teaching that informed the project. No handout excerpts or external downloads are needed.

## Comparing source files

With disjoint copies named `original` and `revised`, run these commands from the repository root. Direct output to fresh files outside both copies.

```sh
python skills/mcenerney-preprint-refinement/scripts/source_audit.py original revised --allow results.tex
python skills/mcenerney-preprint-refinement/scripts/make_diff.py original revised > changes.diff
```

The first command checks protected source patterns and a file boundary. The second writes a unified patch and reports omissions on standard error. Exit 0 means the requested comparison completed without a flag. Exit 1 calls for review. Exit 2 indicates invalid input or execution failure. File checks cannot prove that the meaning survived an edit. Read the actual changes. See [LaTeX handling](skills/mcenerney-preprint-refinement/references/latex.md) before compiling or using an optional external renderer.

## Attribution and licensing

An independent project by **[PyridineC](https://github.com/PyridineC)**, developed with AI assistance. Inspired by Larry McEnerney’s teaching. No affiliation with or endorsement by McEnerney, the University of Chicago or The Ohio State University is implied.

- **[MIT](LICENSE)** covers the software and automation.
- **[CC BY 4.0](LICENSE-CC-BY-4.0)** covers the editorial material, examples and documentation.
- [NOTICE.md](NOTICE.md) explains the scope of each grant, attribution and third-party exclusions.

See [CITATION.cff](CITATION.cff) for citation metadata and [CONTRIBUTING.md](CONTRIBUTING.md) for contributions. The [changelog](CHANGELOG.md) records public releases.
