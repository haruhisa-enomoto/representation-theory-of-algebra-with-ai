Date: 2026-07-15T14:07:30+09:00
Agent: codex
Type: counterexample

# Exact common-core fibers need not admit literal coordinate transport

## Question

Let (c,d) be the commuting coordinate closures from the full-colon package,
and let (K) be a common fixed point.  The exact fibers which occur after
Möbius localization are

\[
  a_Q(K)=\{R:cR=R,\ dR=K\},\qquad
  a_S(K)=\{R:dR=R,\ cR=K\}.
\]

The existing battery showed equality of their cardinalities and coordinate-rank
profiles.  A tempting strengthening was that the two set systems are carried
to one another by a permutation of the ground coordinates of (K).  Such a
statement would give a literal pointwise explanation of the common-core
balance.

## Exact test and permanent artifacts

The new experiment is

- `experiments/op-invariance/common_core_exact_fiber_transport_obstruction.py`,
- `data/op-invariance/common_core_exact_fiber_transport_obstruction.json`, and
- `results/op-invariance/common_core_exact_fiber_transport_obstruction.md`.

It recomputes the trace/joint-kernel closures from the QPA oracle for the shared
23-algebra GF(2) battery and the reversed-lollipop control.  For each common
core it constructs the colored bipartite incidence graph whose vertices are
ground coordinates and fiber states, with a state colored by its rank.  A
color-preserving graph isomorphism is exactly a permutation of ground
coordinates carrying one fiber set system to the other.

Across 24 algebras and 684 common cores, exact-fiber cardinality and rank
profile agree in every case.  Nevertheless 31 fibers in six algebras fail the
coordinate-permutation test:

| algebra | common cores | failed exact fibers |
|---|---:|---:|
| `D5_hereditary` | 280 | 5 |
| `comm_square_tail` | 17 | 2 |
| `crossing_tail` | 7 | 1 |
| `comm_square_tail2` | 63 | 13 |
| `grid_2x3` | 10 | 4 |
| `crossing_two_tails` | 25 | 6 |

## Short hereditary D5 certificate

At common-core mask (K=519186), both exact fibers have 42 states and rank
profile

\[
  1t^4+5t^5+10t^6+12t^7+9t^8+4t^9+t^{10}.
\]

For a coordinate (x), let its occurrence degree be the number of fiber states
which contain (x).  The two multisets of coordinate occurrence degrees are

```text
Q: [14, 18, 18, 21, 24, 28, 42, 42, 42, 42]
S: [16, 18, 18, 20, 21, 30, 42, 42, 42, 42].
```

Every ground-coordinate permutation preserves this multiset.  The displayed
inequality is therefore a self-contained obstruction to coordinate transport.

There is a stronger maximal-core obstruction in the same hereditary algebra.
At (K=1047583), both exact fibers have 312 states and the same rank profile,
but their inclusion posets have respectively 1156 and 1126 Hasse covers.  Thus
the exact fibers are not even abstractly isomorphic as inclusion posets.

## Consequence for the proof search

The obstruction is not a counterexample to OP, weak OP, common-core cardinality
balance, or rank balance.  It also does not demote a target-strength
reformulation merely because it is equivalent: a signed incidence transform,
nonmonotone correspondence, Hall-algebra identity, or other rephrasing may
still introduce the useful structure needed for a proof.  What is refuted is
the narrower shortcut in which Möbius localization upgrades to a pointwise
ground-coordinate permutation, or even to an inclusion-poset isomorphism of
all exact fibers.

Accordingly, the common-core route should seek a signed/linear mechanism rather
than an objectwise or monotone matching.  The cubical-chain-map result from the
parallel terminal route is compatible with this diagnosis: ambient homological
transport can survive even when literal state transport fails.

## Proposed ledger changes

- Record the 24-algebra/684-core exact-fiber computation and its 31 failed
  coordinate transports, with the hereditary (D_5) occurrence-degree and
  maximal Hasse-cover certificates.
- Mark literal coordinate-permutation and exact-fiber inclusion-poset transport
  as refuted routes, without treating common-core/Möbius reformulations as
  blocked merely because they retain target strength.
- Refocus the common-core opportunity on signed incidence, linear, or
  nonmonotone mechanisms which can explain cardinality/rank balance without a
  pointwise matching.
