# Next Steps (thor-next-steps.md)

Read role and rules: [Experiment Agenda](thor-document-rules.md#experiment-agenda).

Rank the next experiments and keep this file current-facing. Rerank after
meaningful results under the active contract's review policy; exploratory results
may guide the next run with their `exploratory / unreviewed` label and record link.
Move completed trails to the study note or ledger, then delete the completed
entries here. Keep the queue within the configured agenda cap.

Estimate total cost under [Budgets And Cost Reporting](thor-document-rules.md#budgets-and-cost-reporting)
and probability of a decision-useful result here until a study note
exists, then link to its estimates rather than maintaining two copies. Use
`unknown` for an unestimable value; estimate blocked work assuming its blocker clears.

## Ranking logic

- `<state the rules that govern ranking — e.g. prefer experiments that
  invalidate large search-space areas, or discriminate between conjectures;
  prefer breadth over depth until a conjecture is strongly evidenced>`

## Ranked queue

| Priority | Status · last changed | Next step | Information it would produce | End goal it advances | Which belief it updates | Total cost estimate | P(success) | Done when |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Ready · `<YYYY-MM-DD>` | `<the experiment>` | `<what we'd learn>` | `<goal>` | `<Cxx / Axx>` | `<$range or unknown>` | `<range or unknown>` | `<criterion>` |
| 2 | Blocked · `<YYYY-MM-DD>` | `<the experiment>` | `<what we'd learn>` | `<goal>` | `<Cxx / Axx>` | `<$range or unknown>` | `<range or unknown>` | `<criterion>` |

## Frozen lines

For each freeze, link its supporting study/review, classify it as `question answered`,
`question failure` or `instrument failure`, and state a reopen condition. Apply
the active contract's review requirements; an exploratory result alone does not
support a freeze. An `instrument failure` freeze triggers the outside-view sweep.

- `<line>` — `<classification>`: `<one-line read; study/review link>`. Reopen only `<condition>`.

## Deliberately paused

- `<tempting lines we are NOT doing, and why>`
