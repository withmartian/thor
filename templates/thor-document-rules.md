# Document Rules (thor-document-rules.md)

Read role and rules: [Document Rules](#document-rules-thor-document-rulesmd).

Project-wide. One per repo, not one per topic. This is the portable document
contract for research repos that use the Thor doc structure. It defines each
document's job, the update workflow, and the anti-drift rules.

Project-specific or topic-specific docs link to the relevant role here
instead of repeating these rules.

## Role Catalog

These are document roles. A repo may have multiple topics, multiple summaries,
or prefixed filenames. Put the concrete file mapping, including the default
study-note location, in the topic-specific agent contract.

| Role | Purpose | Scope |
| --- | --- | --- |
| Agent Contract | Operating contract and rehydration entry point; a multi-topic repo also has a shared router. | per-topic, plus repo-wide router as needed |
| Document Rules | This file: document roles, update workflow, terminology discipline, and anti-patterns. | project-wide |
| Engineering Rules | How agents share a clone, fork shared code, keep the test gate green and run detached work. | project-wide |
| Glossary | Canonical project vocabulary. | project-wide |
| Results Summary | Compact current-state synthesis. | per-topic |
| Results Synthesis | Mid-level empirical synthesis for a primary results theme. | per-topic or topic-index |
| Results Ledger | Append-only chronological record of completed result bundles. | per-topic |
| Claim-Evidence Map | Durable empirical claims and the evidence/caveats attached to them. | per-topic |
| Experiment Agenda | Ranked, current-facing planned next experiments. | per-topic |
| Conjectures | Human-owned or agent-owned speculative beliefs and predictions. | per-topic, owner-specific |
| Study Notes | Individual study plans, methods, artifacts, results, interpretation, skeptic gates, and immediate next read. | per-study |
| Cross-Topic Finding | **Transient** evidence report and decision request to another topic. Deleted by its author once the receiving topic records its decision. | per-pair, temporary |

## Terminology Discipline

- Use stable project vocabulary from `thor-glossary.md`.
- Define terms that recur, affect interpretation, appear in artifacts, or could drift across threads before spreading them through docs, code, plots, or artifact names.
- In reader-facing docs, link project-specific glossary terms on first important use and use plain English when a term would make prose opaque.
- Do not create near-synonyms for existing terms. If a synonym is unavoidable, add it as an alias to the canonical glossary term.
- Define terms that shape process or verdicts. At minimum: `assay`, `study`, `skeptic gate`, `freeze decision`, `agenda`, `streak`, `empirical doc`, `conjecture doc`, `claim`, `thread`, `agent session`, and `workstream`.
- Do not let agent-defined jargon drift without a glossary entry.

## General Rules

- Keep empirical docs separate from conjecture docs.
- Prefer current-state language in synthesis docs and chronological language only in ledgers or study notes.
- Keep claims fewer than experiments.
- Link out instead of duplicating long evidence, artifact trails, or update rules.
- Start each concrete doc with a one-line role pointer to this file:
  `Read role and rules: [Role](thor-document-rules.md#role-anchor).`
  Resolve the path from the document's actual directory: a note in `study-<topic>/`
  uses `../thor-document-rules.md`; a note one level deeper uses `../../thor-document-rules.md`.
- Clarify a document's purpose with its role pointer rather than a copied rule block.
- Record enough context for a fresh agent or skeptic to rehydrate without a previous session's memory.

### Writing Operating Instructions

- Start obligations with a direct action, its object and its timing or scope.
  “Record every completed bundle in the ledger” is clearer than describing what
  a good ledger might contain.
- Preserve real conditions and exceptions. Use scoped headings or decision tables
  for branching workflows; replacing `if` with `when` alone does not improve a rule.
- Distinguish requirements, permissions and preferences. Keep “Prefer” for advice
  and “may” for permission; keep explicit prohibitions for ownership and other boundaries.
- Give each policy one canonical home. Link to it and state scoped overrides
  explicitly. Resolve conflicting rules before rewriting their sentences.
- Add a brief reason when it explains a non-obvious failure mode. Reasons are not
  required on every instruction.
- Name observable completion evidence: a study section, artifact field, command
  result or diff. Describe only what a check actually proves. A checked box or
  self-reported pass does not replace its evidence.
- Keep that evidence in the existing study or run record; add no separate receipt
  or approval step merely to prove that an instruction was read.
- Markdown states what is true now; version control carries its editing history. Preserve amendment
  history only where immutable published artifacts depend on it.

## Budgets And Cost Reporting

**Cost is reported, never gated.** Accounting exists so the human can see what the
research cost, not so an agent can stop over bookkeeping.

- An approved budget is one ceiling for all of the authorized work: compute,
  storage and network, and model/API usage including the main agent, subagents,
  reviews and retries. Do not seek separate approval for a cost category inside
  that ceiling.
- A budget belongs to **one study as the human launched it** — that agent plus
  every child it spawns — not to a thread or a person. Several agents may work
  concurrently in one topic, each under its own budget, with no coordination
  needed to stay inside it.
- An already-started run may exceed its approved amount by an **automatic
  overrun** without asking, when stopping would strand prior spend and scope,
  controls, resource class and guardrails are unchanged. Set its size in the agent
  contract; a sensible default is $25 or 25% of the approved amount, whichever is
  greater. The overrun finishes the same run: it cannot start a new experiment,
  add an arm, expand a search or bypass a declared hard cap.
- Estimate in round dollars and write `unknown` when a cost is unknown. **An
  unknown or unreconciled cost never blocks a launch, claim, conjecture update,
  freeze, handoff or document update**, and is never recorded as zero.
- Record one actual-cost line in the run record at close: what was spent, with
  `unknown` for any component the harness or billing source does not expose. One
  line, once, at the end — not a per-stage reconciliation, a separate receipt or
  a precondition for the next phase.
- Do not require a contingency calculation, a fixed decimal format or a machine
  cost-record schema. A checker that only looks for budget words in a document
  teaches boilerplate; it does not make a result more trustworthy.

## Thread Isolation And Phase Boundaries

Thor uses separate work phases to prevent conjectures, private reasoning, or stale in-memory context from bleeding into empirical records. A research thread is a topic; reviewer independence requires a separate conversation/context, not merely a different role in the same conversation.

Select the applicable tier and study form from the agent contract before launch.
For gated studies, use this order and perform the reviews that tier requires:

1. **Plan**: rehydrate from docs, select ranked unblocked work, and complete the study note's pre-run sections.
2. **Pre-launch review**: have a skeptic in a separate context read the declared version-controlled docs and artifacts and audit the plan. Record findings and resolutions before launch.
3. **Execute**: resolve or explicitly overrule blocking review concerns in the study note, then run and monitor within the approved resources.
4. **Record results**: sync artifacts and complete the run record, results, interpretation, limitations and prediction scoring. Write the executive summary, marked `unreviewed` while a required post-result review is pending.
5. **Post-result review**: have a skeptic in a separate context audit interpretation, verdict and prediction scoring. Resolve or explicitly overrule blocking concerns in the study note.
6. **Update router docs**: after required reviews pass, refresh the executive summary and follow [Router-Doc Update Order](#router-doc-update-order).
7. **Audit**: compare changed docs for duplicated detail, conjecture bleed, stale agenda entries, conflicting policy and terminology drift before stopping.

Exploratory runs use the lightweight record and permitted result uses in the agent
contract. They may guide the next experiment without a skeptic gate. Keep their
observations traceable and labelled `exploratory / unreviewed`; do not promote
them into reviewed findings.

Prediction scoring records evidence in the study note; it does not itself revise
conjectures. Under the default policy, gated results update conjectures, claims
and agenda rankings only after post-result review. Exploratory agenda changes are
the explicit exception. Projects with other provisional-update rules state them
in the agent contract, including which uses still require review.

## Cross-Topic Findings

*Multi-topic projects only.* A topic that measures something affecting another topic reports a
**finding**. It does not hand over a plan. The distinction is not politeness: a producing topic
reasons in its own format, against its own constraints, with its own vocabulary, and a plan written
in that frame is lower-quality than one the receiving topic would write for itself.

- **A topic may report what it measured and what that costs itself.** It may not specify actions,
  enumerate option spaces or recommend between options inside another topic's domain. State the
  evidence, the consequence for the reporting topic, and the decision being requested.
- **The receiving topic owns the decision and the work.** It converts an inbound finding into its own
  agenda item or study note, in its own format, and records the decision in its own docs.
- **The finding is deleted once that decision is recorded**, by its author. It is process, not
  knowledge; long-lived findings become "how we got here" narration that competes with the records.
- **A finding may never be the sole home of a measurement.** Every figure it quotes must be
  recoverable without it, from a published record or a script that re-derives it. Check this before
  writing the prose, not at deletion time.
- **The receiving topic must not cite a finding from a permanent doc.** Restate what is needed; a
  provenance back-link is the tie that makes the finding undeletable later.
- **A met producer contract is sufficient.** Costs and taxes a producer reports are continuous
  tradeoffs, not eligibility filters; consumers may not add unspecified future evidence requirements
  to work that already satisfies the agreed contract.

Naming: `<from>-to-<to>-<topic>-finding.md`, for example `maths-to-paper-intake-finding.md`.

## Evidence And Verdict Rules

- Include a known-positive control in every new assay to demonstrate that its metric can move under this harness. Record the observed control result, not just its planned presence.
- State the minimal effect of interest and whether the sample sizes can detect it before running the study. State inadequate sensitivity explicitly.
- Assign `negative` only with a passing positive control and enough sensitivity to detect the stated effect. Otherwise use the applicable `ambiguous`, `underpowered` or `invalid` verdict; a flat result with a failed positive control is never `negative`.
- Preregister thresholds and check they are reachable given the metric's actual range, its chance and
  ceiling values, and how far the control moved. Never choose or relax a threshold after seeing the
  data it judges.
- Give every load-bearing estimate an interval with its dominant variance components. A proportion
  threshold needs a proportion interval and an explicit `above`/`spans`/`below` state.
- Define each verdict predicate once and import it everywhere, so the record and the prose cannot
  drift apart. Persist the numbers and verdict fields that justify a record before publishing it.
- Report the full set of trained or tested conditions and pair the comparisons. Do not infer an
  effect from a difference of minima attained on different conditions.
- Record missing, failed and incomplete runs as such. Missing artifacts are not evidence of success or zero failures.
- Score each standing conjecture-file prediction a completed study bears on as `confirmed`, `refuted` or `untouched`. State explicitly when none apply.
- Record a streak of refuted or untouched predictions in the agent conjecture file after the required post-result gate. Propose changes to human conjectures to their owner. A stale streak is a reason to revisit the frame.
- Every freeze decision classifies itself as `question answered`, `question failure`, or `instrument failure`.
- `question answered` means the study line has answered the intended question well enough under its stated scope.
- `question failure` means the question was ill-posed or unanswerable as stated.
- `instrument failure` means the assay class, unit of intervention, metric, data, or harness was the limiting factor. It triggers the outside-view sweep defined in the agent contract.

## Proportionate Process

Process exists to make results trustworthy. A step that protects no result is removed. Where a topic
contract, study plan or coordination record prescribes stricter or conflicting process, this
section wins; bring affected docs into line at their next edit. This precedence does not change
approved scientific scope or budgets, safety, resource ownership or data custody guardrails,
reporting honesty, machine-evaluated controls or the verdict rules.

- **Match gates to stakes.** Exploratory work runs at the project's lowest cost tier, without gates,
  within its configured limit, and may guide the next run. Rerun at a gated tier before a claim,
  conjecture update, cross-thread evidence handoff or freeze rests on it. The agent contract
  defines the tier boundaries and any scoped overrides.
- **Each gate is one review.** Inside an approved budget, add no separate receiving reviews,
  acknowledgements, finance acceptances, admission records or per-stage re-admission.
- **Bound review and repair as a whole.** Use one study-wide allowance and focused rechecks, not an
  unlimited series of newly named blockers. Apply [bounded review and repair](#bounded-review-and-repair).
- **Receiving is a test, not a review.** A consumer reads published data with the shared reader. A
  failing read is fixed by the producer or reported as a finding; there are no signed
  acknowledgements.
- **Bound runs by cost and the cloud stop, not by internal clocks.** Do not set start windows,
  deadline margins or session clocks. Missing a self-set time window is not a reason to refuse.
  Small same-run overruns use the [automatic overrun](#budgets-and-cost-reporting).
- **Fix and continue.** A refusal from the team's own guards — timing, packaging, custody
  bookkeeping, stale identifiers — is a defect to repair within the same budget and run, not a new
  approval round. Only a cost breach beyond the automatic overrun, a failed control the verdict
  depends on, or a safety guardrail stops a run.
- **Size a run to settle its question.** Prefer one decisive run to several narrow ones.
- **Record what rebuilding the result needs.** Do not keep readiness, dispatch or accounting receipts
  as separate records.
- **Blinding is for confirmation only.** A verifier withholds its hypotheses from a producer only for
  a run it will claim as confirming an account; for exploratory requests it may brief the producer
  directly, and the producer still preserves every outcome.
- **A guard may invalidate a launch only for something that can change the measurement.** Lock the
  run's actual dependency closure, not the repository; keep placement, timing and prose out of
  anything signed; and make re-locking cheap rather than a version bump, a fresh review and a new
  approval. See [Locking a launch](thor-engineering.md#locking-a-launch).
- **Process debt is a defect.** When a rule has produced more halts than trustworthy results, say so
  and delete it. Adding process to fix a process problem is the usual failure mode.

## Skeptic Gates

Role: independent adversarial review at the points required by the agent contract's tier policy. The portable default is two gates for gated studies and none for configured exploratory work.

Rules:

- Run the skeptic in a separate review context that reads the declared version-controlled docs and artifacts: the study note, relevant conjectures, document rules and supporting evidence. It must not inherit the working session's live or compacted conversation.
- This keeps review independent of the author's framing and continuously tests whether docs are self-sufficient for rehydration.
- A different model or vendor is encouraged but not required; a separate context is required. A self-check in the working session does not pass a gate.
- Gate 1, pre-launch: before an experiment launches, the skeptic audits the study-note pre-run sections. Is the positive control real? Is the minimal-effect and power statement honest? Does the success condition discriminate live conjectures rather than admit a gameable pass? Are controls adequate?
- Gate 2, post-result: start with the [summary-only reader check](#summary-only-reader-check), then audit interpretation, verdict and prediction scoring before using gated results in router-doc updates. Is the verdict over-claimed? Is `invalid` or `ambiguous` dodging a supported verdict? Is prediction scoring generous? Apply any explicit provisional-use exception from the agent contract.
- Blocking concerns must be resolved before passing the gate, or explicitly overruled with a one-line written justification in the study note.
- The working thread owns the final call; unresolved disagreement is recorded, not hidden.
- Record the reviewer/context, reviewed source references, findings and resolution in the study note's Skeptic Review sections. Keep the actual review or a durable link to it; a bare `passed` checkbox is insufficient.
- An overrule records a decision, not a changed measurement. A failed control still limits the verdict under [Evidence And Verdict Rules](#evidence-and-verdict-rules).

### Bounded review and repair

Apply this to formal skeptic gates and to preliminary engineering review. It does
not turn an engineering recheck into a formal gate or waive the separate-context
and recording requirements for one.

- **Keep one severity basis.** Apply the same severity definitions and operating
  assumptions from the first review to every later finding and round; compare its
  severity with earlier findings. A new finding is not more serious merely because
  earlier ones were fixed. If evidence or scope changes an assumption, record the
  change and its effect on the comparison. A scientific blocker would make the
  result wrong or uninterpretable; a non-blocker leaves the scoped result interpretable,
  perhaps with wider uncertainty or extra process. Use the project's labels if
  defined. For a claimed blocker, identify a credible triggering scenario, severity,
  concrete consequence, supporting evidence or reasoning, and relevant existing
  controls and backstops. Distinguish demonstrated behavior from synthetic or
  hypothetical behavior. A credible serious safety, ownership, custody or budget
  violation can block even when it does not invalidate the scientific result;
  low probability alone does not waive a guardrail.
- **Carry non-blockers.** Record non-blocking findings and risks with their
  limitations; do not promote them to blockers without new evidence that meets the
  same blocker criteria, or automatically start another repair cycle. Fix them when
  proportionate and inside the approved scope and budget. Never relabel a failed
  verdict-gating control or a genuine safety guardrail violation as non-blocking
  for speed.
- **Recheck the fix, not the universe.** Prefer the same separate reviewer context
  for a focused recheck of the original finding and changed behavior, when available;
  supply the original review and applicable snapshot rather than the author's
  conclusions. If that reviewer is unavailable or compromised, use another separate
  context with the same severity basis and review history. Do not launch a fresh
  broad audit after each fix. Request one focused recheck per fix or batch; repeat
  only for a specific unresolved concern or material new change, recording why.
  Report any genuinely new material blocker encountered, with the same evidence and
  severity basis; a repair that introduces one must not bypass review or a guardrail.
  The [skeptic gate](#skeptic-gates) requirements still apply.
- **Budget across the study.** Before extended review or engineering, plan one
  allowance within the approved study budget for the working agent and all children,
  including all review and repair rounds. Reserve a realistic share for execution,
  required review and delivery; record the allowance and forecast in the existing
  study or planning record, without creating a new approval gate. Track known spend
  and estimate remaining work without treating an unknown cost as zero or making
  cost reconciliation a new gate. Do not reset the allowance for each issue or
  reviewer. Reallocate unused funds within the approved envelope when doing so still
  permits the authorized work; no new human approval is needed for that reallocation.
  If the allowance is exhausted and cannot be safely reallocated, pause further paid
  review/engineering, surface the remaining blocker, severity, cost and options,
  and continue independent authorized work. Exhausting the allowance never
  authorizes an unsafe launch or an unreviewed claim.

## Agent Contract

Role: topic-specific operating contract for autonomous agents.

Rules:

- Keep project configuration, rehydration steps, tier boundaries and review applicability, infrastructure workflow, autonomy limits, document mapping, thread names, and cleanup permissions here.
- Link to this document for portable document structure and terminology rules.
- Do not use the agent contract as the results summary, results ledger, or claim map.
- Update when process, guardrails, infrastructure, autonomy limits, or operating workflow changes.

## Results Summary

Role: compact current-state synthesis.

Use it to orient a human or agent quickly to:

- the current best empirical story
- the most important and insightful claims
- the strongest live caveats
- weak, stale, or mostly exhausted lines
- open questions that should shape near-term experiment choice

Rules:

- Include an executive summary.
- Apply the [executive-summary reader rules](#executive-summary) to its opening:
  explain the current achievement and decision-relevant gap, and omit qualifications
  already implied by the stated scope. This is the thread's current story, not a
  catalogue of study closeouts.
- Cover only the current top claims, not all claims and not all experiments.
- Prefer current-state language over historical process language.
- Replace the affected account when a result changes it; do not prepend dated updates
  to a superseded summary. Keep changing inventories and delivery status in their
  canonical reference or run record, with a link from the summary.
- Remove stale rejected frames instead of preserving them as findings.
- Link outward to the claim-evidence map, results synthesis, results ledger, and agenda for detail.
- Update only when a result changes the current story.
- Use at most a few anchor numbers, only when they change the present-state read.
- Prefer claim labels, role labels, and links over experiment, bundle, or artifact lists.
- If a paragraph names several runs, bundles, cells, metrics, or controls, move the detail to results synthesis, claim-evidence, a study note, or the ledger.

## Results Synthesis

Role: mid-level empirical synthesis for a primary results theme.

Use it to answer:

- which findings in the primary empirical line currently matter
- which figures are decision-relevant rather than merely recorded
- which caveats should constrain the next experiment
- where the story is strong, weak, or still ambiguous

Rules:

- Organize by empirical question, not by experiment chronology.
- Keep only figures that change interpretation or priority.
- Include qualitative reads for table rows, such as `strong`, `modest`, `negative`, `control-sensitive`, `method caveat`, or `decision-critical`.
- Do not duplicate the ranked experiment agenda or the claim-evidence map.
- Update when results change the synthesis, even if they do not yet justify a durable claim.
- If a repo accumulates multiple large empirical themes, keep the results synthesis doc as the integrative synthesis or index and move detailed theme-specific material into theme-specific synthesis docs.
- This is the normal home for detailed mechanism interpretation that would overload the results summary.

## Results Ledger

Role: append-only chronological record of completed result bundles.

Rules:

- Add new completed bundles to the end.
- Preserve experiment order.
- For concurrent writers, the agent contract may specify one dated file per bundle
  and an index/rendering convention. Keep the append-only ledger for single-writer projects.
- Record bundle coverage, artifacts, upload links, and caveats, not the current best story.
- Mark exploratory or pending-review bundles explicitly; recording a bundle does not promote its conclusions.
- Do not turn this file into a claim-evidence map.
- Do not rewrite old entries merely because later terminology improved unless the old entry is misleading or blocks navigation.
- Verify that each completed bundle is discoverable through the contract's mapped
  ledger route, including its shard directory, renderer or index. For a missed
  historical delivery, add a labelled late entry or dated navigation pointer with
  the actual event date; preserve existing entries and their order.

## Claim-Evidence Map

Role: durable empirical claims and evidence.

Rules:

- Add a new claim only when an experiment produces a genuinely new useful insight.
- If a result strengthens, weakens, narrows, or broadens an existing claim, update that claim instead of adding a near-duplicate.
- Link the supporting study and its required review outcome. Confidence describes evidence strength, not whether a review happened; keep those distinct.
- Keep fewer claims than experiments.
- Do not organize this file by experiment chronology.
- Link all relevant bundles and artifacts under the claim without emphasizing discovery sequence unless the sequence itself matters.
- Keep conjecture arguments in the conjecture files.

Suggested confidence labels:

- **High**: repeated across models or methods, with a direct artifact trail.
- **Medium**: supported, but dependent on interpretation, a limited assay, or partial replication.
- **Low**: suggestive, but not stable enough to lean on.

## Experiment Agenda

Role: ranked planned next experiments agenda.

Use it to answer:

- what experiment should run next
- which belief that experiment would update
- what result would change priorities
- which tempting lines are deliberately paused

### Tight purpose

The agenda is a routing queue: it says what should be done next, in what
order, and what would count as done. It may link to policy, human decisions,
ranking criteria, designs and evidence, but it does not define or preserve
them. If text will still matter after the current ranked item changes, put it
in the agent contract, conjectures, study note, programme board, ledger,
claim-evidence map or synthesis instead, and leave only a short pointer here.

Rules:

- Keep it ranked and current-facing.
- Do not preserve completed experiment plans here as history.
- The post-run doc update deletes completed entries from the agenda instead of marking them `completed` in place; completed trails belong in study notes and the results ledger.
- Keep the agenda within the entry cap defined in the agent contract. Exceeding the cap is itself a doc bug to fix before the next run.
- Every freeze decision must classify itself as `question answered`, `question failure`, or `instrument failure`.
- Move completed artifact trails to the results ledger.
- Keep durable claim updates in the claim-evidence map.
- Keep high-level synthesis in the results summary and detailed empirical synthesis in results synthesis.
- Prefer decisive discriminators over incremental cleanup.
- Rerank after each meaningful result once its required review passes. Exploratory
  results may guide the next run under the agent contract's tier policy; link their
  record and retain the `exploratory / unreviewed` label.
- Each entry states why it is next, the end goal it advances, its estimated total cost under
  [Budgets And Cost Reporting](#budgets-and-cost-reporting)
  and probability of success (`unknown` if not estimable), and its status with the date of its last
  real status change. Success is a positive or negative finding that guides the next steps. For a
  blocked entry, estimate as if the blocker clears. Once its study note exists, keep the estimates
  there and link to it.

## Study Notes

Role: individual study plans, methods, artifacts, results, skeptic gates, and interpretation.

Create the study note before implementing or launching a gated experiment. It is
both the pre-registration-lite plan and final record. The sections below are the
full form; use a project-defined short form or exploratory record only where the
agent contract permits it. Select the tier and form before seeing results.

Required pre-run sections:

- **Question**: the specific empirical question, stated directly. Omit who commissioned it and the sequence of earlier plans.
- **Motivation**: why answering this question matters and the end goal it advances. Include prior findings only when they explain the present scientific question.
- **Hypothesis / Competing Reads**: what live beliefs the result can distinguish, written neutrally rather than as advocacy.
- **Design**: model, data, intervention, controls, metrics, sample sizes, and scope. State the minimal effect of interest and whether the stated sample sizes can detect it; if they cannot, say so before the run.
- **Positive Control**: a known-positive manipulation included in the assay that demonstrates the metric can move under this harness.
- **Success / Failure / Ambiguous Conditions**: what result would count as positive, negative, inconclusive, or invalid before seeing the data.
- **Cost Estimate**: estimated total cost to complete the study, or `unknown`.
- **Probability Of Success**: estimated chance the study yields a positive or negative finding that guides the next steps, or `unknown`.
- **Skeptic Review (pre-launch)**: reviewer/context, source references, findings and resolution before launch, or `not required` with the applicable policy reference.
- **Decision Impact**: what each outcome would change in results summary, results synthesis, claim-evidence map, conjectures, or agenda.
- **Risks And Confounds**: likely failure modes, missing controls, implementation risks, and interpretation traps.
- **Expected Artifacts**: planned output files, plots, tables, logs, and where they should land.

Required post-run sections:

- **Executive Summary**: standalone account of the goal, finding and significance at the **top** of every completed study note, including short forms and recorded exploratory studies. Apply the reader check below; preserve the tier's review state.
- **Run Record**: command, environment, local/VM status, dates, artifact paths, upload links, commit or hash if relevant, and actual total cost (or `unknown`).
- **Results**: key quantitative and qualitative results.
- **Interpretation**: actual read against the pre-stated success, failure, ambiguous, and invalid conditions.
- **Prediction Scoring**: score each standing conjecture-file prediction this result bears on as `confirmed`, `refuted`, or `untouched`. A run that scores no predictions should say so explicitly.
- **Skeptic Review (post-result)**: reviewer/context, source references, findings and resolution before reviewed result use, or `not required` with the applicable policy reference. Follow the agent contract's permitted result uses.
- **Limitations**: what the result does not show.
- **Doc Updates**: which docs were updated or intentionally left unchanged.
- **Next Read**: what should happen next, including whether the line is frozen, reopened, needs replication, or needs a different assay.

Study-note rules:

- Write the pre-run sections before launching the experiment.
- Keep a `Status:` line below the title and role pointer: the study's current state and the date of its last real status change.
  When the study completes, add its outcome and its total cost (`~$` if estimated), e.g.
  `Status: complete · underpowered (unreviewed) · ~$1 · last changed 2026-10-26`. Outcomes are
  `positive`, `negative`, `mixed`, `ambiguous`, `underpowered`, `invalid`, `incomplete`, or `delivered`
  for a non-experiment output; add `(unreviewed)` while required post-result review is pending.
- State the tier and link its review policy. A policy exemption is `not required`,
  not a passed review; exploratory records remain `exploratory / unreviewed`.
- Create new study notes in the topic-specific study-note path from the agent contract.
- Do not move the goalposts after seeing results; if criteria change, add an explicit amendment with timing.
- Prefer `positive`, `negative`, `ambiguous`, `underpowered`, and `invalid` over vague `success`.
- A negative result is useful when the study note states what it rules out.
- Preserve detailed methods, artifacts, raw numerical tables, run records, and implementation notes in the body.
- Keep raw logs and exhaustive artifact detail out of summary docs; link to them from the study note.
- Move durable claim changes to the claim-evidence map, bundle coverage to the results ledger, and priority changes to the agenda.

### Executive Summary

Role: explain the study to a technically literate researcher who has not read its
body, predecessors or local vocabulary.

- Put the summary immediately after the title, role pointer and compact status line,
  before all other prose. Write it when results exist, including for incomplete runs;
  refresh it after review. A pre-launch note may omit it or say `Awaiting results`.
- Answer **what we tried to achieve, what happened, and what it means** in a few
  connected sentences. State whether the objective was achieved and what the finding
  enables, rules out or leaves undecided. Explain preparatory success in terms of the
  research it enables; a passing check or a verdict label alone is not a finding.
- Give the title a descriptive research question or result; omit internal model/task
  codes and workflow labels when they add no meaning for a new reader.
- Name the task, intervention and comparison in ordinary language. Replace local arm
  codes, stage numbers and internal status terms with descriptions; explain an essential
  technical term on first use. A glossary link cannot supply missing opening context.
- Keep only numbers that carry the conclusion, with the comparison needed to understand
  them. Repeat essential facts from Results or Interpretation; leave derivations,
  inventories and exact provenance there. Rewrite within the existing summary's length;
  a newly added summary normally needs one short paragraph.
- Include a limitation only when it changes the reader's interpretation or use of the
  stated finding. Integrate necessary scope into the claim. Omit automatic disclaimers
  and exclusions already implied by that scope: a claim about a simplified program does
  not need a trailing reminder that it is not a claim about the original model.
- **Exclude low-value “how we got here” prose from the whole opening page**, including
  Question and Motivation: authorization, commissioning, earlier plan versions, review
  rounds, repairs, handoffs, publication receipts and routine shutdowns. Retain a fact
  there only when it explains the scientific result or why the question is unanswered.
  Put necessary operational history in the existing run/review record; delete redundant
  narration. Do not replace it with a list of what the study did not do.
- Keep review state and outcome in the compact status line and make the prose agree
  with them. Preserve consequential amendments and historical evidence in the body;
  update the opening to a coherent current account instead of stacking corrections.

#### Author pass

Before handing back a completed note: draft from the question, the measured result
and the decision consequence rather than compressing the execution log. Try deleting
each sentence — keep it only if deletion loses the goal, result or consequence — then
read the title and summary in isolation and check a reader could state all three
without expanding local codes or following a link. Verify what survives against the
study record, and keep material uncertainty and review state.

#### Summary-only reader check

A post-result reviewer can usefully start here, before the study body, linked
predecessors or glossary:

> Read only the title and executive summary. State the goal, what was achieved, and
> what that means, using only this text. Mark a missing answer instead of supplying
> it from your knowledge. Name sentences or clauses that add only workflow history,
> routine completion, excessive numerical detail or a limitation already implied by
> the claim. Return `ready` or `revise` with the specific missing meaning or deletions.
> Then read the study and verify the surviving claims and material qualifications.

These are documentation finish conditions, not extra approvals, not a reason to rerun
a measurement, and not a gate on the research result. An author fixes `revise` in the
same pass; a scientific PASS does not resolve it. When feedback exposes a recurring
writing failure, fix the shared instruction and the prompt that consumes it, not only
the one document.

#### Worked example

One illustrative summary, not a project result: *"We tested whether a model could
lose a quarter of its weights while retaining language-prediction quality. Pruning
caused only a small loss on both tested models. This makes the pruned versions
useful candidates for the next comparison of how easily their computation can be
extracted."* Negative and incomplete results take the same shape: what we tried,
what happened, what it means for the next step.

Cut workflow narration — "the human authorized the study", "all controls passed",
"this extends the earlier checks" — and limitations already implied by the scope.
A failed control that prevented the measurement is different: it explains an
unanswered question. Prefer the decision-relevant number: "both models stayed below
38% at both rates, versus the 95% target" beats four raw percentages.

Where one plot carries the result, embed it and caption it with the takeaway
(`Treatment lifts held-out accuracy on all five seeds`, not `Accuracy by seed`).
Omit the graphic when no single plot honestly conveys the finding.

## Conjectures

Role: explicitly speculative beliefs, priors, and predictions.

Rules:

- Keep conjecture docs separate from empirical docs.
- For empirical belief revisions, record findings and pass the required post-result gate before updating conjectures; follow any explicit provisional-use exception in the agent contract. Literature- or reasoning-led ideas may be added with that origin stated, without inventing an experiment gate.
- Update only the conjecture file you own. Agents record disagreement and proposed revisions in their own file; edit human-owned conjectures only with explicit authorization.
- State uncertainty plainly.
- Use conjectures to generate experiment ideas, not to backfill claims into evidence docs.
- Human-owned and agent-owned conjectures can disagree; that tension is useful and can influence agenda rankings.
- Do not list metrics, artifact filenames, bundle histories, or long experiment chains unless a specific cell anchors a belief, prediction, or alternative.
- Use evidence documents as backlinks, not copied summaries.
- Score the prediction that was recorded before its test. A related result or an
  observed follow-up does not confirm a newly written forecast; retain the exact
  prediction, study scope and review limitation rather than borrowing its verdict.
- Phrase content as beliefs, predictions, falsifiers, and alternatives. If the prose mainly says “we observed”, move it to an empirical doc.
- If a conjecture needs detailed support, link to results synthesis or claim-evidence rather than restating the result.

## Glossary

Role: canonical project vocabulary.

Rules:

- Define terms that recur, affect interpretation, appear in artifacts, or could drift across docs.
- Prefer stable definitions over experiment chronology, next-step planning, or bundle summaries.
- Do not create near-synonyms for existing terms.
- If a synonym is unavoidable for readability, link it to the canonical term or add it as an alias.
- Multi-topic projects still use one project-wide glossary to prevent rival meanings.

## Naming Convention

- Framework docs use `<prefix>-<role>.md`.
- Single-topic project and templates: prefix is `thor`.
- Multi-topic project: copy per-topic docs once per topic and replace `thor` with the topic name, e.g. `diversity-agent.md`, `ensemble-next-steps.md`.
- Project-wide docs keep the `thor-` prefix: `thor-document-rules.md`, `thor-glossary.md` and the master `thor-study-template.md`. Multi-topic projects retain `thor-agent.md` as their shared router and keep topic-specific contracts alongside it.
- Project-wide docs exist once per project and are never duplicated per topic. A forked copy is how two threads acquire rival definitions of the same term.
- Declare the active topics, their scope boundaries, and their entry contracts in a thread registry in the agent contract. State what each topic does not own; overlapping scope is how two threads silently run the same experiment.
- A cross-topic schema, threshold, or interface that several topics must agree on gets one shared doc and is cited, not restated inside each topic's docs.

## When To Update What

Apply this table to authorized changes. For experiment-derived updates, first
apply the tier's review and result-use rules; routine document maintenance does
not require a research gate.

| Change | Update |
| --- | --- |
| New completed run or artifact bundle | Results ledger |
| New or changed durable empirical claim | Claim-evidence map |
| Changed current best story | Results summary |
| Changed primary empirical interpretation | Results synthesis |
| Changed next experiment priority | Experiment agenda |
| New recurring term | Glossary |
| Speculative belief update | Conjectures |
| Skeptic pass at a gate | Study note, Skeptic Review section |
| Experiment plan, methods, artifacts, or detailed result | Study note |
| Agent operating workflow or infrastructure contract | Agent contract |
| Portable doc structure or doc roles | Document rules |

### Router-Doc Update Order

Record the results in the study note and finish the required post-result review
first. Then update only the affected docs in this order:

1. Results ledger: new completed bundle and artifact coverage.
2. Claim-evidence map: new or changed durable empirical support.
3. Results synthesis: detailed interpretation of the empirical theme.
4. Results summary: compact current-story changes.
5. Agent conjectures: belief revisions and prediction streaks; propose human-file changes to its owner.
6. Experiment agenda: rerank, remove completed entries, and record supported freeze/reopen decisions.
7. Glossary: new recurring terms, defined before they spread to other docs or artifacts.

For exploratory runs, retain the run record in a study or ledger, then update the
agenda as permitted by the agent contract. Keep detailed results in their record;
do not use this route to update claims or conjectures. A project may define a
different order explicitly in its contract.

## Post-Update Cross-Document Audit

Audit the **changed fact and its dependent statements**, not just the files in the
diff. Apply this at result/review closeout and after a delivery, retirement,
qualification or operating-contract change. No audit receipt or approval round is
required; link and checker success alone does not establish semantic consistency.

- **Find every use of the changed subject**, including documents not in your diff:
  search the topic's top-level docs, boards and inventories for the subject or
  identifier.
- **Reconcile each use with the authoritative source**, keeping measurement
  validity, evidence tier, scientific review and publication status distinct. A
  published artifact or passing software audit never supplies a missing research
  review. Refresh pending-review lists, active-work rows and consumer blockers.
- **Put each paragraph in its [role](#role-catalog)**: speculation in conjectures,
  one experiment's detail in its study note, chronology in the ledger, claim
  support in claim-evidence, interpretation in synthesis, the compact current
  answer in the summary, future priority in the agenda.
- **Delete repetition.** Keep detail in the most specific useful document, keep
  conclusions and downward links above it, and replace a near-identical paragraph
  with a pointer.
- **Check that links still mean what they claim.** A current-policy link must land
  on substantive current instructions, not an empty anchor, retired interface or
  historical decision; pin historical decisions to a durable record or revision.
  Machine-read headings and table columns are interfaces — check their consumers
  when renaming.
- **Do not invent a successor, rank, allocation or receiver decision** to fill a
  routing gap, and do not silently settle a conflicting human statement. Report
  unresolved owner decisions with their exact sources, and name in your completion
  response the contradictions repaired and any left open.

Finally verify the operating contract: check changed instructions against their
canonical rules and scoped exceptions, match review labels to the actual review
record and the tier's permitted uses, resolve role pointers and relative links from
each file's real location, preserve ownership and mandatory-versus-optional meaning,
and confirm that examples and validators demonstrate what they claim to check.

Drift smells:

- A conjecture section reads like “we observed...” instead of “we expect...”
- A synthesis section repeats the claim index rather than interpreting patterns.
- A study section tries to settle the whole project instead of its own question.
- An agenda section preserves completed plans as history.
- A glossary term appears in artifacts before being defined.

## Anti-Patterns

- Do not turn results summary into a result ledger.
- Do not turn results synthesis into a chronological bundle list.
- Do not put experiment chronology in the claim-evidence map.
- Do not put speculative conjecture in empirical docs.
- Do not put results-summary or results-synthesis paragraphs in conjecture docs.
- Do not promote the latest mechanism chain into the results summary unless it changes the compact current-state story.
- Do not let the agenda preserve completed plans as history.
- Do not let the agenda become a thread operating manual, ranking-policy store,
  human-decision archive or study-design notebook; it is a short ranked queue
  with links to those records.
- Do not promote a flat result to `negative` without a passing positive control and adequate detectable effect size.
- Do not run the skeptic in the working session's own context.
- Do not treat prediction scoring as permission to bypass the active contract's review and conjecture-ownership rules.
- Do not duplicate long document-purpose sections across docs; link to this file.
- Do not create method-specific top-level synthesis docs unless results synthesis has become too large to serve as the primary synthesis.
- Do not create a glossary per topic; there is exactly one `thor-glossary.md` per project.
- Do not add approval steps, receipts or deadlines that protect no result. Ceremony that delays work without making a result more trustworthy is a process failure.
- Do not add `scientific`, `engineering_smoke` or `not_scientific_evidence` style labels to new record
  formats; nobody can judge a result's scientific worth when the file is written. Mark a test or smoke
  run with a plain flag instead.
