# Invocation and delivery

## O1 · Choose scope from the request

- **R1 Full Manuscript Refinement**. “Polish this complete preprint.” Read all supplied parts. Return the whole revised manuscript or project, including effective text left unchanged. Identify affected regions in a separate review. Never substitute a few demonstration edits.
- **R2 Targeted Refinement**. “Edit the comparison in Section 3 only.” Read the available context. Edit only the intersection of authorized spans and requested issues. Return the complete selected text in chat or the revised file with surrounding material intact. Mention an out-of-scope dependency only if it affects interpretation. No implicit cleanup of neighboring material.
- **R3 Diagnostic Review**. “Check the English without changing anything.” Preserve the entire input. Return findings only, even for files. A request to review an edited version is still read-only unless editing is authorized.

Scope, focus, explanation depth, verification depth, and file format are separate choices. “Tighten this paragraph, clean copy only” means R2 with an economy focus and Clean output. “Explain every edit to the full paper” selects R1 and Annotated. Editing permissions apply independently of delivery.

## O2 · Resolve intent

Follow explicit restrictions first. Infer the mode from ordinary language, the input and named targets. Use R3 for an ambiguous inspection request. When the scope or input version is unclear, identify the ambiguity, proceed with separable work, and ask only for the missing decision. If only a fragment is supplied for an intended full review, label the actual coverage. Do not manufacture unseen text. Never require a command syntax or expose internal routing as a questionnaire.

## O3 · Select presentation

| Level | R1 and R2 | R3 |
| --- | --- | --- |
| Clean | Revised text or clean files only. No unsolicited rationale, annotations or companion reports. Preserve unresolved wording. | Concise findings and locations only. |
| Standard, default | Clean text plus selected consequential changes, reasons, unresolved issues and relevant verification limits. Group mechanical fixes. | Prioritized, located findings and directions. |
| Annotated | Clean version plus separately located edits, reasons, evidence and important preservation decisions. Supply individual comparisons for each edit when requested. | Detailed reading risks, evidence, competing readings and decisions needed. |

An explicit request for a diff, answer to a question, or verification record can accompany Clean. Keep these separate. Always disclose missing work, a failed requested check or fallback that materially limits the result, even when presentation is minimal. Never put disclosures inside a manuscript.

## O4 · Explain a decision

Anchor a significant change by section and a short unique original phrase, or file and original lines. Give enough original and revised wording to show the difference. Explain what a reader might otherwise infer and what now prevents it. Cite the original condition or definition for a consequential choice. Avoid empty judgments such as “better flow.” Avoid operation codes unless requested. No process transcript, scores, exhaustive lists of unchanged sentences, or manufactured quotas.

Example, constructed. In Results, “It is our suspicion that rounding accounts for the difference” became “We suspect that rounding accounts for the difference.” The revision brings the authors and their assessment together while keeping the cause tentative.

## O5 · Report diagnostic findings

Order by likely impact, then reading order. Use **P0** for a material risk of recovering the wrong claim, scope, attribution or technical referent, **P1** for a genuine obstruction to comprehension, and **P2** for a specific local language defect with little risk to meaning. Exclude taste alone. In Standard and Annotated give location, shortest useful excerpt, reading risk, supporting context, direction, and whether author judgment is required. State what information would distinguish live readings. Do not output an edited manuscript or write a patch.

Only provide alternative wording in R3 on explicit request. Give each alternative its own condition. If the author must select the intended meaning, leave that choice visibly open. A missing inference can be identified but never supplied.

## O6 · Return files safely

Work on a copy for supplied uploads. Preserve the original format, names, assets and relative paths where possible. Edit local files in place only when requested or inherent in the authorized workspace task. Capture the actual starting state, including user edits. Write no review files into a project unless authorized. For a long paper use files to avoid truncation. In chat keep revised English separate from explanation.

For an uploaded multi-file project, a combined delivery archive can contain the following two siblings. If a directly compilable clean archive is requested, put its original root at the archive root and give review materials separately.

- `manuscript/` holds the complete revised source tree, without review material or new build products.
- `review/revision-report.md` holds selected decisions and author queries, `review/changes.diff` holds an exact text diff, and `review/verification-summary.md` records actual coverage, checks, limitations and unresolved concerns.

For one file or a short selection, combine the review in the reply or one sidecar unless otherwise requested. R3 requires a diagnostic report only. Respect Clean. Do not repeat a whole paper in chat if a file is delivered.

## O7 · Respect format

For Markdown preserve links, citations, heading anchors, math, code, fences, tables, embedded markup and line endings. For Word preserve styles, runs, field codes, footnotes, comments, citations, equations and existing tracked changes. Use tracked changes only when requested and supported. Verify the rendered result where feasible. Do not claim a simulated comparison is native change tracking. For PDF-only input or limited tooling provide anchored replacement passages or diagnostics and identify the delivery limitation. Never overwrite rich source with a lossy conversion.

## O8 · TeX sources

Read `latex.md` first. Apply prose-only edits. Identify master, selected files, protected constructs, source comparisons, and compilation status where reporting is requested. A PDF alone is insufficient when revised sources were requested. Do not claim compilation from an audit.

## O9 · Diffs

Compare the exact original against the delivered revision. For UTF-8 text use `scripts/make_diff.py` from the skill directory, with the output outside both trees. Reconcile all omissions and warnings before describing coverage. A review diff is optional for short inline work. Never replace a clean manuscript with a diff. Keep marked TeX secondary. For binary formats use format-aware comparisons. Do not display binary noise or imply coverage of omitted assets.

## O10 · No change needed

Leave effective passages byte-identical when possible. In Standard state that the selected text was reviewed and needs no change. Mention one consequential preservation decision only if helpful. In Clean return the unchanged selection or file. For an unchanged local project, avoid rewriting files and identify it as unchanged. For R3 with no findings simply say so within the evaluated scope. No empty patch or dummy change is required. Quote counts only when checked and meaningful.

## O11 · Language and closeout

Keep manuscript prose in English and preserve its dialect and register. Use the user's language for explanations unless another language is requested. Keep original phrases in English. Report actual scope, significant open readings, and any unverified parts proportionately. Before delivery compare the artifact itself with the approved candidate and inspect archive contents. Preserve all unresolved wording rather than hiding choices in clean copy.
