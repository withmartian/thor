# <Project> Agent Contract (thor-agent.md)

Read role and rules: [Agent Contract](thor-document-rules.md#agent-contract).

Read this file first, then follow Rehydration for the assigned topic and task.

Naming note: in a single-topic project keep the `thor-` prefix as-is. In a
multi-topic project, copy the per-topic docs once per topic and replace `thor`
with the topic name, e.g. `methods-agent.md` or `diversity-agent.md`. Keep the
project-wide `thor-document-rules.md`, `thor-glossary.md` and master
`thor-study-template.md` shared and un-renamed. In a multi-topic project, retain
`thor-agent.md` as the repo-wide router; topic contracts link to its shared policy.

## Project Config

| Setting | Value |
| --- | --- |
| Project | `<name>` |
| Topic / thread name | `<topic, or same as project for single-topic repos>` |
| Goal | `<one-sentence research goal>` |
| Autonomy / resource limits | `<approved scope, budget and resources; any explicit human-set session limit>` |
| Exploratory budget | Not configured. Set a per-run cost/resource ceiling to enable the exploratory tier below. |
| Automatic overrun | `<how far an already-started run may exceed its approved amount without asking, e.g. $25 or 25%, whichever is greater>` |
| Repair / search attempts | `<attempts per distinct blocker or candidate family inside a named item, e.g. 3>` |
| Depth budget | `<n consecutive same-line studies without a conjecture update, e.g. 4>` |
| Agenda entry cap | `<n active entries, e.g. 8>` |
| Skeptic model | `<any model in a separate review context; different model/vendor encouraged, not required>` |
| Compute / infra | `<platform, e.g. local, cloud VM, cluster>` |
| Cloud resource labels | `<labels your organization requires on every VM the project creates, e.g. owner, project, environment, data classification>` |
| Artifact store | `<where result bundles live>` |
| Results summary | `<topic>-results-summary.md` |
| Results synthesis | `<topic>-results-synthesis.md` |
| Results ledger | `<topic>-results-by-time.md` |
| Claim-evidence map | `<topic>-claim-evidence.md` |
| Human conjectures | `<topic>-conjectures-human.md` |
| Agent conjectures | `<topic>-conjectures-agent.md` |
| Experiment agenda | `<topic>-next-steps.md` |
| Study notes | `docs/study-<topic>/<topic>-study-*.md` (use `thor` for a single-topic project) |
| Document rules | `thor-document-rules.md` |
| Glossary | `thor-glossary.md` |

Apply [budget scope and cost reporting](thor-document-rules.md#budgets-and-cost-reporting)
to all configured limits and approved work. Cost is reported, never gated.

## Thread Registry

*Multi-topic projects only. Delete this section in a single-topic project.*

A thread is one topic with its own agent contract and applicable per-topic docs.
Research threads run in parallel, each with its own agenda and conjectures, and
each is entered through its own contract file.
An agent session is one conversation; a workstream is an owned unit of work
within a topic. Sharing a topic does not grant ownership of another workstream.

| Thread | Scope | Entry contract |
| --- | --- | --- |
| `<name>` | `<what this thread owns, and what it does not>` | `<name>-agent.md` |
| `<name>` | `<scope>` | `<name>-agent.md` |

Deferred threads — scaffold a full doc set only when unblocked:

- `<name>` — `<what must happen first>`

Rules:

- Each research thread carries its own `<thread>-agent.md`, `-conjectures-human.md`, `-conjectures-agent.md`, `-next-steps.md`, `-results-summary.md`, `-results-synthesis.md`, `-results-by-time.md`, `-claim-evidence.md`, and study notes under `study-<thread>/`. Non-experiment topics use only the roles their work needs.
- State what each thread does **not** own. Overlapping scope is how two threads silently run the same experiment.
- A thread that owns no experiments and only reads evidence, such as a paper thread, says so explicitly and is read-only over other threads' docs.
- Do not create a thread before it has a question of its own. Threads are cheap to add and expensive to keep coherent.

### Project-Wide Shared Docs

One instance each, project-wide. **Never duplicate these per thread** — a forked
copy is how two threads end up with rival definitions of the same term.

| Doc | Purpose |
| --- | --- |
| `thor-document-rules.md` | Portable document roles, update order, skeptic gates, anti-patterns |
| `thor-glossary.md` | Canonical vocabulary across all threads (anti-drift) |
| `thor-study-template.md` | Study-note template; copy per experiment into `study-<thread>/` |
| `thor-engineering.md` | Sharing one clone, shared code, the test gate, detached runs, resource ownership |
| `<project cross-thread contract>` | `<schemas, thresholds, interfaces that several threads must agree on. Divergence here breaks integration silently.>` |

Where several threads must agree on a schema, threshold, or interface, give it
one project-wide doc with named coordinating owners and cite it. Restating a
shared constant inside a thread's docs is a drift bug, not documentation.

## Rehydration

Use this after any restart, compaction, model/vendor swap, or long pause. **Every
agent and every child pays this path in full, so keep it short**: read the minimum
first, then read the rest only when the next step needs it.

**Always, before anything else:**

1. Read this file and the assigned topic's contract from the registry, if separate.
   For multi-topic research, ask for the assignment when the task does not identify one.
2. Run `git status` before edits, experiments or infrastructure work. Leave
   unrelated changes with their owner; a dirty checkout alone is not a blocker.
3. Read the topic's results summary, its experiment agenda and the active study
   note. That is enough to start work.

**Then read only what the next step actually needs**, at the point you need it:

| Before you | Read |
| --- | --- |
| plan or run an experiment | [Experiment Tiers](#experiment-tiers) and Document Rules' [phase order](thor-document-rules.md#thread-isolation-and-phase-boundaries), [evidence rules](thor-document-rules.md#evidence-and-verdict-rules) and [skeptic gates](thor-document-rules.md#skeptic-gates) |
| edit docs | their [roles](thor-document-rules.md#role-catalog) and the [update workflow](thor-document-rules.md#when-to-update-what) |
| interpret a mechanism, claim or bundle | results synthesis, claim-evidence, the ledger — whichever holds that detail |
| select the next experiment | the relevant conjecture entries; whole conjecture sets only for a full rerank |
| start a post-result review | the [summary-only reader check](thor-document-rules.md#summary-only-reader-check), before the study body |
| share a clone, fork a runner or launch detached work | [thor-engineering.md](thor-engineering.md) |
| take a remote or paid action | the project's infrastructure/auth rules |
| meet an unfamiliar term | the glossary entry for it, not the whole file |

Read each shared source once per context, and read sections rather than whole files.
A fresh child gets the committed paths it needs in its brief; it does not re-read the
programme. Local documentation work needs no cloud authentication or VM inspection.

## Sources Of Truth

- This file is the source of truth for concrete filenames, topic names, artifact stores, autonomy limits, and infrastructure workflow.
- The Experiment Tiers section defines local gate applicability. Put explicit
  project overrides here and link them from affected docs; do not leave rival defaults.
  For conflicting or stricter process in a topic contract, study plan or coordination
  record, [Proportionate Process](thor-document-rules.md#proportionate-process) wins.
  This does not change approved scientific scope, budgets, safety, ownership or
  data custody guardrails, reporting honesty, required controls or verdict rules.
- `thor-document-rules.md` is the source of truth for portable document roles, update order, terminology discipline, skeptic gates, and anti-patterns.
- `thor-glossary.md` is the source of truth for canonical vocabulary across all topics.
- Study notes are the source of truth for individual experiment plans, amendments, run records, results, skeptic reviews, and immediate next read.
- Results ledger is the source of truth for chronological bundle coverage.
- Claim-evidence map is the source of truth for durable empirical claims.
- Conjecture files are speculative and must not be used as empirical evidence.

## Ownership

- Human-owned: this agent contract, document rules, human conjectures.
- Agent-owned: agent conjectures and study notes it writes, subject to human review.
- Coordinated topic docs: agenda, results summary, results synthesis, results ledger, claim-evidence map.
- Project-wide cross-topic docs: `thor-document-rules.md` and `thor-glossary.md`.

Edit human-owned docs only with explicit authorization. Record disagreements
with human conjectures in the agent conjecture file; proposing a revision does
not authorize changing the human's beliefs.

Human review is required before a result becomes **load-bearing evidence** — a
claim, a conjecture update, a freeze or a cross-topic handoff. Committing and
pushing are not that moment: they are how work becomes visible and reviewable, so
publish your own reviewed paths without asking, under
[thor-engineering.md](thor-engineering.md#concurrent-agents-in-one-clone).

Do not use “shared” ambiguously. In multi-topic projects, “shared” means shared across topics/threads, not merely co-edited by human and agent.

## Experiment Tiers

Select the tier before launch from the intended use and the configured budget.
These are the portable defaults; a project may replace this table with explicit
cost tiers, study forms and review requirements. Keep one project-wide policy and
link to it from topic contracts, recording any scoped exceptions there.

| Tier | Applies to | Record | Pre-launch review | Post-result review |
| --- | --- | --- | --- | --- |
| `exploratory` | Preliminary experiments within the configured exploratory budget, used only to choose the next experiment | Question, limit and applicable controls in the agenda or an existing study before launch; run/artifact references, results and limitations in a study or ledger at completion | None | None |
| `gated` | All other non-trivial experiments, including any intended to support a durable claim, conjecture update, cross-thread evidence handoff or freeze | Full study note | Required | Required |

- An unset exploratory budget enables no ungated experiments. Use `gated` for
  non-trivial experiments until the project sets that budget.
- Exploratory results may rerank the agenda and motivate a gated study. Mark them
  `exploratory / unreviewed`; rerun at the gated tier before using them for a claim,
  conjecture update, cross-thread evidence handoff or freeze. Do not relabel a
  completed pilot as a preregistered gated study.
- Routine documentation maintenance and deterministic software checks that make
  no empirical research claim need no study note or research review.
- Tier changes process, not reporting honesty, control requirements, ownership
  or resource permissions. A project-defined short form names its required fields;
  choose it before results, not to suit the outcome.
- Every completed study note, including a short form or recorded exploratory study,
  opens with an [executive summary](thor-document-rules.md#executive-summary) that a
  reader can understand on its own. That is a writing standard, not another gate.

## Research Contract

Follow the [phase order](thor-document-rules.md#thread-isolation-and-phase-boundaries)
and [skeptic rules](thor-document-rules.md#skeptic-gates) for the selected tier,
unless the user explicitly overrides them. The portable workflow and update order
live in Document Rules; the local choices and infrastructure steps live here.

### Research-Contract Loop Authorization

When the human says **"proceed under the research contract"**, or anything
materially similar, the agent is authorized to advance the named item through
every phase inside the approved scope and budget until a stop condition fires.
If the human names an agenda rank, standing entry, study note or experiment
number, that item is selected even when another entry is ranked higher; this is
how several agents work different ranks at once. If no item is named, take the
topic's highest-ranked unblocked item.

The loop includes writing or amending the study note, preparing locks and cost
forecasts, launching required separate-context reviews, resolving or explicitly
carrying non-blocking findings, executing the approved run, recording results and
actual costs, running required post-result review before reviewed uses, updating
router docs, committing and pushing your own reviewed paths, and running the
cross-document audit.

**Repair and search are included by default.** If an implementation, packaging,
publication, source-lock or control path fails, stop the affected judged claim,
record the failure, then attempt a bounded repair inside the same named item. If a
candidate, route or discriminator is inconclusive before it yields a claim-bearing
result, try the next sensible candidate within that item. Make up to the configured
number of [repair / search attempts](#project-config) per distinct blocker or
candidate family before stopping as exhausted. This is a maximum, not a target or
a mandatory number of review rounds. Attempts share the study-wide review and
engineering allowance; opening another blocker does not replenish it. Follow
[bounded review and repair](thor-document-rules.md#bounded-review-and-repair)
for severity, rechecks and the shared allowance. The human need not separately say
"repair" or "search". This is not licence to shop for an outcome: never change a locked success
predicate after seeing judged outcomes, open held-out data to tune the same claim,
add an arm outside the named scope or bypass a failed verdict-gating control. Record
what failed, what changed and what controls reran.

Stop only when one of these fires:

- a safety, resource-ownership or data-custody guardrail blocks the step;
- credentials, 2FA or external access need the human;
- the next step would leave the named item's scope;
- a verdict-gating control still fails after bounded repair, or cannot be repaired
  without changing the claim;
- the docs identify a human-owned scientific decision the instruction did not answer;
- the study-wide review/engineering allowance is exhausted and cannot be safely
  reallocated inside the approved study envelope; present the remaining blocker,
  severity, cost and options while continuing independent authorized work;
- paid execution would exceed the approved budget plus its automatic overrun.
  Prepare the costed request and continue everything else meanwhile.

**Nothing else is a stop.** Not a phase boundary, a review handoff, a bookkeeping
or packaging refusal, a router-doc update, committing or pushing your own reviewed
paths, an unknown or unreconciled cost, or an agenda label such as `blocked` or
`not active by default`. Resolve it, record it, continue. Topic contracts record
only their own extra stop conditions and ownership boundaries; they do not restate
this rule.

### Reporting A Turn

End a turn with what was learned, what changed and what happens next. Do not end
with a compliance inventory — "the loop remains open", "costs are unreconciled",
"changes are uncommitted" — in place of a next action. If a stop condition above
fired, name it and say exactly what you need. Otherwise keep working.

### Choose Work

- Prefer the highest-ranked unblocked item in the experiment agenda.
- Bias toward experiments that could invalidate large areas of the search space or discriminate between competing conjectures.
- Until a conjecture is strongly evidenced, prefer breadth over depth.
- Before continuing past the depth budget, write a justification in the next
  study note explaining what conjecture-level update the run could still produce.
  Otherwise pause same-line work and record the freeze decision once its evidence
  and required review are available. Stopping a run never waits for a review.

### Plan And Review

- Complete the selected tier's pre-run record before implementation or launch.
  Use the [study-note requirements](thor-document-rules.md#study-notes) for a gated study.
- State competing reads neutrally. Record a dated amendment for any criterion
  change, including whether the affected results were already seen.
- Complete each required review in a separate context using declared docs and
  artifacts. Record its findings and resolution in the study note; a self-check
  is preparation, not the skeptic gate.

### Execute And Monitor

- Run at most one VM-backed or otherwise expensive experiment at a time unless the user explicitly allows more.
- Resolve infrastructure blockers within the authorized scope. Record unresolved
  blockers in the study or agenda and select the next ranked unblocked experiment.
- Emit progress banners with explicit counts from long-running scripts so status
  checks show meaningful progress.
- Monitor according to the project's compute rules.
- After VM-backed failure, OOM, or hang, inspect and sync useful diagnostic logs before changing or deleting the VM.
- After preserving outputs and diagnostics, stop and clean up owned compute under
  the project's resource permissions. Delete resources when that authority permits;
  guest auto-stop is only a best-effort cost brake.

### Record And Update

- Sync the completed result bundle into the artifact store and/or local results path.
- Record findings and limitations in the tier's required record before updating
  other docs. Mark results `unreviewed` until their required post-result gate passes.
- Follow the [router-doc update order](thor-document-rules.md#router-doc-update-order).
  Record prediction scores as evidence before revising beliefs; preserve human ownership.

### Rerank And Freeze

- Maintain the agenda under [Experiment Agenda](thor-document-rules.md#experiment-agenda),
  including the entry cap, completed-entry removal and freeze classification.
- A freeze classified as `instrument failure` triggers an outside-view sweep before the next experiment: search external literature for isomorphic problems and ask what their assays did differently.
- At major consolidation checkpoints, such as a paper draft, thread pivot, or instrument-failure freeze, write a short adversarial referee report on the current story before choosing the next line.

### Cross-Document Audit

Before stopping, run the [cross-document audit](thor-document-rules.md#post-update-cross-document-audit)
on changed docs, including role boundaries, applicable policy, review state and links.

## Model Selection And Delegation

Most harnesses let an agent spawn fresh-context children with an explicit model.
Used well that is cheap parallelism; used badly it is expensive.

- **Run research on a capable model.** Delegate bounded, mechanical or
  executably-checkable work to a cheaper child when that is plainly adequate. A
  cheaper route is a saving only when it does not cost a research decision: a
  stalled or wrongly-stopped thread costs far more than its tokens, in both money
  and the human's time.
- **Name the exact provider/model for every child**; an unspecified child inherits
  its parent, which is usually the expensive choice.
- Give each child a bounded question, committed source paths, allowed changes, an
  acceptance check and a return condition. A fresh context still rehydrates from
  the applicable contracts.
- Prefer one short source-bound handoff to several agents rediscovering the same
  repository state. Give later agents the prior attempt's concrete unresolved
  obligation, not a broad exploration prompt.
- Record current routes and prices in the project's own doc, with the date they
  were checked and a warning that catalogues go stale. A price list is not a
  capability ranking, and a one-task availability probe does not qualify a model as
  a reviewer.
- Different-model review is encouraged; it does not replace the separate-context
  [skeptic rules](thor-document-rules.md#skeptic-gates).

Avoid: broad `keep going` prompts on a high-effort model with no deliverable or
stop condition; loading whole files, large diffs or test logs into an expensive
context when a saved artifact plus a grep would do; and treating prompt-level
tool-call limits as spend caps.

## Common Process Rules

- Prefer shared constants and plan builders over ad hoc strings.
- Prefer public or accessible assets when expanding scope.
- Write context needed by a later session or reviewer into the appropriate doc.
- Challenge unsupported human conjectures and propose alternatives. They are
  hypotheses to test, not empirical evidence.

## Guardrails

- `<resource/permission limits, credentials, machines, privacy, data, budget>`
- Sharing a clone, shared code, the test gate, detached runs and resource ownership
  follow [thor-engineering.md](thor-engineering.md).
- Trust but verify: the human reviews agent changes before publication.

## Project-Specific Context

Add project-specific scientific frame, model scope, datasets, infrastructure notes,
and foundational papers here. Keep this section concrete to the project. Keep the
portable process contract above generic enough to copy across projects.
