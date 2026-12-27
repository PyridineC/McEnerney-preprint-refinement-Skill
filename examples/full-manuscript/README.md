# R1 · Full manuscript

Use a copy of the three TeX files. They form a complete fictional article.

**Prompt**

> Use $mcenerney-preprint-refinement to polish this English paper in place, starting from main.tex. Return a brief summary in chat. Do not add files to the source folder.

**One acceptable outcome**

Only `results.tex` changes. “The upper bound … hold” becomes “The upper bound … holds.” “Each trial last 80 ms” becomes “Each trial lasted 80 ms.” The past tense follows “We tested.”

The universal mathematical result remains universal. Periodicity limits only the experiment. Retain the repeated “slot count” to distinguish two recorded quantities. The open question in Discussion stays open. No bibliography, label, macro, math, unit or comment needs editing.

The [expected Results file](../../tests/fixtures/results-revised.tex) is one valid comparison target. The [verification report](../../docs/validation-report.md) describes how the project was checked.
