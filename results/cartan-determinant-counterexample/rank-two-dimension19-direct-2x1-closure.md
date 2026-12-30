# Dimension-19 direct-`(2,1)` closure

Date: 2026-07-23T23:49:18+09:00
Agent: codex
Status: proved/agent

## Result

There is no split basic finite-dimensional algebra over any field with

```text
C=[[4,3],[7,5]],       direct arrows (2,1),
det C=-1,              finite global dimension.
```

The exact dimension-19 arithmetic has seven profiles in this arrow stratum.
Two violate tensor-overlap capacities. Three have a simple splitting from
the second syzygy by relation-top dimensions. The remaining two close by:

1. a radical-filtration top forced at the opposite vertex; and
2. a split-or-positive-grading dichotomy in which cubic arrow lifts remove
   every residual tail.

The complete proof is in
[`2026-07-23-234918-dimension19-direct-2x1-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-23-234918-dimension19-direct-2x1-closure.md).

## Exact binary cross-check

Over `GF(2)`, the complete homogeneous quotient-dual recursion has

```text
243 fixed-label flags,
45 arrow-change orbits,
73 filtered all-tail assignments.
```

The tail assignments are intentionally redundant before residual gauge, but
cover every filtered presentation. QPA verifies all `73` are admissible
dimension-19 algebras with the target Cartan matrix and a root simple
splitting from its second syzygy.

| Profile | Graded orbits | Tail assignments | Recurrence-certified |
|---|---:|---:|---:|
| C | 2 | 16 | 16 |
| D | 1 | 4 | 4 |
| E | 2 | 4 | 4 |
| F | 3 | 12 | 12 |
| G | 37 | 37 | 37 |

Profiles A and B have no homogeneous flags, matching the
characteristic-free tensor contradictions.

## Reproduction

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-profile-audit.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-profile-audit.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x1-graded-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x1-graded-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x1-complete-gf2-python-qpa.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x1-complete-gf2.json
```

The last certificate records Python `3.12.11`, `qpa-rust 0.1.0`, `GF(2)`,
right modules, left-to-right path multiplication, and the Cartan-convention
conversion. Ruff, Python compilation, the targeted rank-two library tests,
and a complete regeneration passed.
