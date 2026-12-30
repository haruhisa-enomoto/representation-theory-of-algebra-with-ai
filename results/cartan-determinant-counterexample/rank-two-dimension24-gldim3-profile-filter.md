# Dimension-24 rank-two global-dimension-three filter

Date: 2026-07-24T14:17:27+09:00
Agent: codex, with independent audits by `dim21_arithmetic_pilot` and
`dim21_independent_math`
Status: verified-computationally for the exact arithmetic; structural
exclusion proved/agent

## Question and scope

The computation enumerates every necessary radical-layer profile for a
split basic two-simple algebra of dimension `24`, Cartan determinant `-1`,
and hypothetical global dimension at most three. It works over an arbitrary
coefficient field because it enumerates dimensions and checks
field-independent tensor inequalities; it does not enumerate presentations
or isomorphism classes.

## Conventions and encoding

Cartan rows index terminal simples and columns index projective sources.
Radical layers are source-indexed, and `(m,n)` denotes the two oriented
arrow dimensions. Opposition normalizes the nine coarse-surviving ordered
arrow pairs to

```text
(3,3), (4,3), (5,3), (4,4), (5,4), (5,5).
```

Claim 14 supplies looplessness and a nonzero fourth radical layer. The
off-diagonal budgets show uniformly that `J^9=0`.

## Implementation

- Program:
  [`rank-two-dimension24-gldim3-profile-filter.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim3-profile-filter.py)
- Backend: deterministic Python dimension arithmetic, Python `3.12.11`
- Maintained support:
  [`lib/cartan_rank_two`](../../lib/cartan_rank_two)
- Nondeterminism: none
- Exact command from the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim3-profile-filter.py \
  > data/cartan-determinant-counterexample/rank-two-dimension24-gldim3-profile-filter.json
```

## Output

The machine-readable artifact is
`rank-two-dimension24-gldim3-profile-filter.json`.
Its decisive invariants are:

| Direct arrows | Profiles | Deletion | Overlap product | Rank one | Rank two |
|---|---:|---:|---:|---:|---:|
| `(3,3)` | 161 | 47 | 94 | 20 | 0 |
| `(4,3)` | 81 | 25 | 42 | 12 | 2 |
| `(5,3)` | 23 | 6 | 9 | 6 | 2 |
| `(4,4)` | 51 | 2 | 20 | 27 | 2 |
| `(5,4)` | 22 | 2 | 4 | 13 | 3 |
| `(5,5)` | 14 | 2 | 1 | 8 | 3 |
| **Total** | **352** | **84** | **170** | **86** | **12** |

No profile remains.

## Result

The first `254` profiles fail graded minimal-relation capacity. In each of
the remaining `98`, the Euler lower bound forces large cubic
first/last-deletion intersections. The resulting quotient-map inequalities
bound every left and right contraction of the first quadratic layer.

For `86` profiles both contraction spaces have upper rank one, forcing
incompatible common tensor factors. In the other `12`, the
four-dimensional quadratic layer has two-sided contraction rank at most
two. The reduced bounded-rank classification forces a `2 by 2` tensor
rectangle, whose cubic intersection has dimension at most `2 dim(F)<12`,
again a contradiction.

Thus every algebra in the stated scope has `gldim>3`. This is not a claim
of infinite global dimension.

## Canonical implications

- Close the complete split-basic rank-two dimension-24 frontier at
  `gldim<=3` over every field.
- Reuse the cubic-lower-bound and two-sided contraction mechanism before
  attempting presentation enumeration at later dimensions.
