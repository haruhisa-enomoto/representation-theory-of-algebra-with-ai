# Adaptive depth-four recurrence and benchmark correction

Date: 2026-07-27T02:45:42+09:00

Agent: codex

Status: verified-computationally for the stated `GF(2)` presentation audits
and benchmarks; Claim 45 supplies the proved/agent closure theorem

## Purpose

Audit the apparent eleven-case bounded-GSZ residual in the former
`D20/P20` orbit-`589` benchmark, test whether one further QPA syzygy step is
worth integrating, and keep the Presentation/QPA benchmark production-faithful.

## Exact benchmark correction

The former fixed cover contained 19 rows from the historical QPA audit. Those
rows were valid presentations, but the production pipeline first quotients by
exact filtered isomorphism. Reconstructing that stage gives

```text
flat-tail assignments        256
exact ideals                 256
filtered-action components    20
```

The current cheap screens close 7 components by positive grading and 3 by the
quadratic top-socle recurrence. Exactly 10 filtered-action representatives
therefore enter QPA. The 19-row cover contains duplicates across these action
components and is not a faithful production workload.

The exact generator
[`verify-d20-p20-o589-filtered-action.py`](../../../experiments/cartan-determinant-counterexample/verify-d20-p20-o589-filtered-action.py)
rebuilds the 20-component fixture
`cartan-hunt-d20-p20-o589-post-action-fixture.json`.
The maintained benchmark checks the exact component and QPA-survivor
identities when loading it.

## Adaptive fourth step

The generic bounded QPA screen still supports a complete dimension-prioritized
search through the requested depth. The production policy is narrower:

1. Compute both right-simple syzygy chains through depth three, always
   advancing the smaller current total dimension first.
2. If no recurrence has closed the presentation, compare the two
   depth-three frontiers.
3. Compute `Omega^4` only for the smaller frontier; ties use the simple index.
4. Test every nonzero earlier syzygy on that chain as a direct summand and
   replay any positive QPA splitting test before serialization.

The maintained bounds are

```text
max depth               4
source dimension cap   64
target dimension cap  256
```

Only a positive direct-summand recurrence invokes Claim 45. Skipping the other
depth-four branch, reaching the depth bound, or reaching a dimension cap has
no mathematical implication; such a presentation continues to bounded GSZ.

Cache validation accepts the former valid depth-three certificates and the
new adaptive certificates, while binding each certificate to its own declared
depth and caps. Ordering, trace indices, and recurrence indices are checked
structurally.

## Orbit-589 achievement

On the exact 10-case post-action QPA workload, the former sequential
depth-three policy gives 5 recurrences and 5 bounded-GSZ calls. The adaptive
fourth step gives 10 recurrences and no bounded-GSZ call. All direct-summand
tests were replayed.

With five spawned workers:

| Measurement | Previous depth 3 | Adaptive depth 4 |
|---|---:|---:|
| External wall | `20.79 s` | `14.92 s` |
| Internal benchmark | `11.46 s` | `6.74 s` |
| QPA wall | `9.76 s` | `3.84 s` |
| QPA worker sum | `18.48 s` | `2.63 s` |
| Recurrence closures | `5` | `10` |
| Bounded-GSZ rows | `5` | `0` |

This reduces internal time by `41.2%` and QPA wall time by `60.7%`. Orbit
`589` is consequently an achievement/regression fixture rather than the
current performance frontier. Exact witnesses and measurements are in
`cartan-hunt-d20-p20-o589-depth4-achievement.json`.

## Successor and policy control

The initially considered dimension-23 orbit `1171` is already exhausted by
the current minimal-relation socle screen. The smallest natural whole orbit
in the maintained post-action QPA audit that still reaches bounded GSZ is
binary `D23/P25` orbit `1183`. It has 21 exact post-action representatives and
no cheap pre-QPA closure.

The three exact modes partition it as follows:

| Policy | Recurrences | Bounded GSZ | Internal | QPA wall | Worker sum |
|---|---:|---:|---:|---:|---:|
| Previous sequential depth 3 | `0` | `21` | `7.01 s` | `6.13 s` | `14.53 s` |
| Adaptive depth 4 | `5` | `16` | `8.11 s` | `7.25 s` | `16.57 s` |
| Complete depth 4 | `5` | `16` | `13.16 s` | `12.34 s` | `41.34 s` |

Thus the successor exposes a real cost: adaptive depth four removes five GSZ
calls but is `15.7%` slower internally than the previous policy on this
fixture. Complete depth four finds no additional recurrence and costs `62.3%`
more internally than adaptive. Across the corrected orbit-`589` achievement
and this successor, adaptive is `19.6%` faster internally in the two one-run
measurements combined. It is therefore the production policy; complete depth
four remains an explicit benchmark control.

The exact current-frontier record is
`cartan-hunt-presentation-qpa-benchmark-frontier.json`.

## Canonical implications

- Correct the Presentation/QPA fixture history: the raw 19-row orbit-`589`
  cover is not a production-faithful benchmark.
- Use the adaptive fourth step in the production candidate verifier, while
  retaining complete depth four as an explicit control.
- Preserve the corrected orbit-`589` cover as an achievement/regression
  fixture.
- Advance the current Presentation/QPA benchmark to the exact 21-case
  `D23/P25` orbit-`1183` post-action cover.
- Treat every unsuccessful or skipped bounded recurrence search as
  non-closing; only a replayed Claim-45 witness has mathematical force.
