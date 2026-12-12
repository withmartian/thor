# Study: <name> (thor-study-<name>.md)

Read role and rules: [Study Notes](thor-document-rules.md#study-notes).

Status: pre-launch · last changed `<YYYY-MM-DD>`

Tier: gated · review policy: [Experiment Tiers](thor-agent.md#experiment-tiers)

## Executive summary

*Required once results exist, including an incomplete run or short-form study.
Before results, omit it or say `Awaiting results`. Follow the shared
[opening-page rules and reader check](thor-document-rules.md#executive-summary).
Keep the review state in the status line.*

*Before handback, perform the shared author pass: try deleting every sentence or
clause and retain only what explains the goal, result or consequence. A scientific
review pass alone does not make the summary ready.*

`<In a short paragraph: what we tried to achieve; what happened, including whether
we achieved it; and what that means. Explain the task and essential terms for a
researcher new to this study. Include only a limitation that changes that reading.
Replace authorization/history, internal codes and implied disclaimers with useful
context; do not increase the existing summary's length.>`

`<optional: one plot carrying the main result, with a caption that states the
takeaway rather than the axes. Omit when no single plot honestly conveys the finding>`

## Pre-run (write before the experiment)

- **Question**: `<the specific empirical question, without commissioning or plan history>`
- **Motivation**: `<why answering it matters and the end goal it advances>`
- **Hypothesis / competing reads**: `<the live beliefs this result can distinguish, phrased neutrally>`
- **Design**: `<data, intervention, controls, metrics, sample sizes, scope.
  State the minimal effect of interest and whether the sample sizes can detect
  it; if they cannot, say so before the run>`
- **Positive control**: `<name the known-positive manipulation, pass criterion
  and check/output that will establish whether the metric can move. A flat
  result with a failed control is invalid/underpowered, never negative>`
- **Success condition**: `<result that counts as positive — defined now>`
- **Failure condition**: `<result that counts as negative — defined now.
  A negative verdict requires a passing positive control and detectable-effect
  sample sizes>`
- **Ambiguous / invalid condition**: `<what would make the run inconclusive or void>`
- **Cost estimate**: `<estimated total cost to complete the study, or unknown; for a budget
  request, show base + contingency = requested ceiling>` — follow
  [Budgets And Cost Reporting](thor-document-rules.md#budgets-and-cost-reporting).
- **Probability of success**: `<estimated chance of a positive or negative finding that guides
  the next steps, or unknown>`
- **Skeptic review (pre-launch)**: `<reviewer/context, reviewed source references,
  findings and resolution before launch; link the actual review. Keep pending
  until reviewed, or state not required with the policy reference>`
- **Decision impact**: `<what each outcome would change in the docs>`
- **Risks / confounds**: `<likely failure modes, missing controls>`
- **Expected artifacts**: `<files, plots, logs, and where they will land>`

## Post-run (fill in after the experiment)

- **Executive summary**: `<written at the top of this note, not here — see the
  section above. Refresh it after required post-result review>`
- **Run record**: `<command, environment, dates, artifact paths, source revision/hash;
  actual total cost, or labelled estimate/unknown;
  account for completed, failed, incomplete and missing runs>`
- **Results**: `<key quantitative and qualitative results, including observed
  control outcomes and links to the outputs supporting the verdict>`
- **Interpretation**: `<read against the pre-stated success/failure/ambiguous
  conditions — do NOT move the goalposts; add an explicit amendment if criteria
  must change>`
- **Prediction scoring**: `<score each standing conjecture-file prediction this
  result bears on: confirmed / refuted / untouched. Say so explicitly if none
  apply. This records evidence; it does not update conjectures by itself>`
- **Skeptic review (post-result)**: `<summary-only reader check before reading the body;
  reviewer/context, reviewed source references,
  findings and resolution for interpretation, verdict and prediction scoring;
  link the actual review. State not required only with the policy reference>`
- **Limitations**: `<what this does not show>`
- **Doc updates**: `<after the applicable review, trace changed result/review state
  through dependent router docs, boards and inventories, including files outside
  the initial diff; state contradictions repaired and unresolved owner decisions;
  human-owned conjecture revisions remain proposals>` — follow the
  [cross-document audit](thor-document-rules.md#post-update-cross-document-audit).
- **Next read**: `<frozen / reopen / replicate / different assay?>`

## Template setup — remove when copying

Use this full form for gated studies, or a shorter record where the active contract
defines one. Every completed study note follows the opening-page rules. Choose the
form before results; complete pre-run sections before implementation or launch and
resolve required pre-launch review before execution. State competing reads neutrally.

Copy to the study path in the active contract and name it `<topic>-study-<name>.md`.
For `docs/study-<topic>/`, change shared links to `../thor-document-rules.md` and the
review-policy link to `../<topic>-agent.md#experiment-tiers` (or its canonical
project-wide location). Adjust again for deeper folders. Remove instructional
placeholders from the completed note.

On completion: `Status: complete · <outcome> (unreviewed) · ~$<total cost, 0dp> · last changed <YYYY-MM-DD>`.
Remove `(unreviewed)` after required post-result review passes. A review exemption
is `not required` with its policy reference.
