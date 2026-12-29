# <Project> Engineering Rules (thor-engineering.md)

Read role and rules: [Engineering Rules](thor-document-rules.md#role-catalog).

How agents share one repository, fork shared code, keep the test gate green, run
detached work and record resource ownership. Research process lives in
`thor-agent.md` and `thor-document-rules.md`; platform commands live in the
project's own infrastructure doc.

Read the section that matches what you are about to do, not the whole file. Delete
any section the project does not need: a single-agent project needs none of the
concurrency rules, and a laptop-only project needs no detached-run rules.

## Concurrent agents in one clone

**A dirty shared checkout is normal during concurrent work. It is not a request
to commit other agents' files, and it does not prevent creating an isolated worktree.**

- **Ownership is per workstream, not per topic.** Two agents on the same topic do
  not own each other's changes. Identify your branch, worktree, base commit and
  intended paths before editing. Treat unfamiliar staged, unstaged and untracked
  files as another collaborator's work.
- **One live workstream, one branch and worktree**, outside the repository, even
  for a one-file edit. Resume only your own worktree; otherwise create one from a
  known committed revision, normally the published default branch. Never place a
  worktree under an ignored repository directory. A new worktree has its own index
  and files; the shared checkout need not be clean first.
- **Leave unrelated changes alone.** Do not stage, commit, stash, restore, discard,
  move or delete them to satisfy a clean-tree check or to unblock a pull, review or
  launch. Being able to name a file does not confer ownership of it. A transfer of
  responsibility requires an explicit owner or human handoff, not an inference from
  `git status`.
- **Uncommitted dependencies need an owner handoff.** A new worktree does not
  inherit another workstream's uncommitted agenda, contracts or code. Read
  explicitly identified draft paths for planning and record that they are drafts;
  ask the owner for a committed revision before using them as a frozen review or
  launch dependency. Continue independent work meanwhile. Do not commit their
  drafts or copy a dirty checkout into your source snapshot.
- **Committing and pushing your own work needs no approval.** Publishing your
  owned paths, once they have passed the reviews their tier requires, is ordinary
  work — including when a controller needs a published revision to stage from. Do
  not ask; do it, and say what you pushed. What stays out of bounds is other
  people's work and published history: stage only your owned paths and inspect the
  entire staged diff before committing, never `git add -A` or `git commit -a`,
  never sweep another author's staged changes into your commit, and never rewrite,
  force-push or amend anything already published. Fast-forward before pushing and
  resolve conflicts in your own branch.
- **Run hooks in the owning worktree.** Hooks may temporarily stash unstaged files.
  "Clean worktree" means a clean source snapshot for the relevant operation, not a
  globally clean clone. Do not run commit or push hooks across another
  collaborator's active edits.
- **Serialize conflicting integration, not research.** Each workstream publishes
  its own scoped changes within granted authority; no coordinator agent is
  required. Authors agree a per-change handoff for overlapping shared files and
  reconcile concurrent pushes in their own branches. Consume committed dependencies
  at safe checkpoints and pin the exact revision for each review or run. Never
  switch, rebase, reset, amend or advance another worktree's checked-out branch;
  updates to the shared default branch belong to its owner at an agreed handoff.
- **Freeze only the relevant source.** A skeptic reads a declared committed
  snapshot; a launch additionally meets the project's published-commit rules.
  Missing required dependency commits can block that review or launch; unrelated
  dirty files cannot.
- Use sharded ledger entries where the project's
  [results ledger](thor-document-rules.md#results-ledger) requires them, so
  concurrent authors do not contend for one append-only file.

### Commit subject convention

*Optional. Keep it if the project has stable experiment or subject identifiers.*

Lead the subject with the identifier a reader would search for, then the change:

- one experiment: `<experiment id> <subject id>: <what changed>`;
- a subject outside any experiment: `<subject id>: <what changed>`;
- several: give the ranges, e.g. `<id>–<id>: <what changed>`.

Name the register that issues those identifiers. Other commits are unchanged.

## The agent registry

*Optional. Keep it where several agents claim machines, buckets or spend.*

A small local registry makes concurrent ownership and spend decidable: register a
topic/workstream, claim only its reserved resource-name prefix, record spend, and
inspect live state. Keep it untracked and per worktree, and inspect the copy beside
the launch when resuming. Resource names carry the owning prefix, so an unclaimed
or foreign prefix is a refusal, not a warning.

## Shared code

Put shared run behaviour and contract schemas in one place each, and import them.
Do not make a per-script copy of preflight, encoding, publication, transport or log
shipping. Logs are diagnostics, never evidence; redact them centrally and never add
a per-topic credential-bearing uploader.

### Forking a shared runner

- Derive the caller contract from the shared helper's actual signature and reads,
  not from memory; import the helper rather than reimplementing its predicates.
- Execute the new path end-to-end on cheap hardware with realistic lightweight
  fixtures, including serialization and publication preparation, before paying for
  the expensive resource.
- Test the real entry-point order and explicit values for every helper-consumed
  field; do not inherit another study's defaults accidentally.
- Mutation-test guards for the defect they claim to prevent. A path no test
  executes is not reviewed by a green suite.

### The dependency-free test gate

Keep a fast test suite that collects without heavy optional packages, so a
documentation or contract change can be checked on any machine. Tests needing
heavy packages skip at import rather than importing them unconditionally at module
scope.

## Locking a launch

*Optional. Keep it where a run is frozen against a source snapshot.*

**A guard may invalidate a launch only for something that can change the
measurement.** Placement, timing, prose, documentation and unrelated modules
cannot. Reproduction needs to know what ran; it does not need to prove what could
have run. The failure mode this prevents is a chain that re-signs itself: a
capacity stockout or an edit to an unrelated error string invalidates a frozen
source, which forces a version bump, fresh locks, a new approval and a lost run.

- **Lock the entry point's dependency closure, not the repository.** Follow the
  launch entry point's own imports and hash only what it reaches, declaring any
  file reached outside them. A training run must not be invalidated by another
  topic's code that it never imports.
- **Sign the science; leave placement out.** Bind the source commit and closure
  lock, the input, treatment and recipe locks, the review reference, the resource
  *class* and the budget. Which machine the scheduler had free is an accident:
  record it per attempt, so a stockout retries against the same plan.
- **No start windows or session clocks.** Derive the stop deadline from the
  remaining budget at launch, so an approved plan never expires.
- **Append attempts; never re-sign.** One plan per study plus a log of placements,
  outcomes and spend — not a new intent, nonce and cost file per attempt.
- **Make re-locking cheap.** When reachable code genuinely changes, regenerate the
  lock and carry the study, inputs, treatment, recipe, review and budget over
  unchanged with a stated reason. Re-review only when behaviour changed, not
  wording.
- **Name the review by committed path and revision**, not by a hash of its prose,
  so a typo fix cannot void a passed review.
- **One shared implementation.** Per-study launch machinery guarantees the next
  study reinvents it, with its own novel invalidation modes.

## Detached runs

*Optional. Keep it where runs outlive the session that started them.*

- **Run hosts have no inbound path.** Stage work from a pushed commit, attest the
  guest's identity, monitor through log shipping, and bound every run with a
  platform-enforced stop. One controller owns lifecycle changes and fails closed
  when the requested resource does not match the control plane. Do not add a second
  controller, transport, shutdown owner or uploader; a controller documented as
  blocked stays fail-closed until its owner adopts a detached design.
- **Unattended gaps are expected, including overnight.** Each workstream owns its
  own monitoring. No coordinator agent, external watchdog, long-lived monitoring
  identity or notification service is required to launch an otherwise approved
  bounded run, and no monitoring waiver is needed for an expected gap.
- Budget reservations and the verified platform stop bound unattended exposure;
  durable progress and publication support recovery. Agents monitor on a
  best-effort basis, record authentication gaps as unknown health rather than
  failure, retry read-only checks with the human's current credentials, and resume
  observation automatically when those credentials work again. Recovering
  authentication does not grant another run, retry, deadline or budget.
