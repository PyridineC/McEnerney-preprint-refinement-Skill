# Contributing

Start with a specific reader difficulty. A useful change identifies two plausible readings or one verifiable defect and gives a small example of the expected behavior. Keep examples fictional, written in English and free of private research details. Link to background sources and indicate pages. Do not submit lecture excerpts, unpublished papers or screenshots from other publications.

1. For editorial changes, include a case that should change and one that should stay intact. Identify the rule, the authority needed and what a reader would otherwise misunderstand.
2. Update the guide, case links and [coverage matrix](docs/rule-coverage.md) together. Preserve established identifiers and document any intentional compatibility change.
3. For code changes, include an automated regression test. Keep the skill helpers usable with the Python standard library. Never write through the input paths.
4. Run `python -m unittest discover -s tests -v` and `python tools/build_skill.py` from the repository root. State the runtime and any skipped checks in the pull request.
5. Keep generated archives, local configuration, manuscripts, credentials and build products out of commits. For changes to behavior, describe what was actually tested.

By submitting a contribution, confirm that you have authority to share it under the applicable terms in [NOTICE.md](NOTICE.md). Identify any material generated with assistance where relevant to provenance. Do not claim endorsements.
