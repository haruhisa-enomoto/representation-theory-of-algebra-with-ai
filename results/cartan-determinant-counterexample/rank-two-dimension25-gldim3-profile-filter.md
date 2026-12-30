# Dimension-25 rank-two global-dimension-three filter

Date: 2026-07-24T14:38:07+09:00
Agent: codex, with independent audits by `dim21_arithmetic_pilot` and
`dim21_independent_math`
Status: verified-computationally for the exact arithmetic; structural
exclusion proved/agent

## Question and scope

The computation enumerates every necessary radical-layer profile for a
split basic two-simple algebra of dimension `25`, Cartan determinant `-1`,
and hypothetical global dimension at most three. It works over an arbitrary
coefficient field: only dimension arithmetic and field-independent tensor
inequalities are used. It does not enumerate presentations or isomorphism
classes.

## Implementation

- Program:
  [`rank-two-dimension25-gldim3-profile-filter.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension25-gldim3-profile-filter.py)
- Backend: deterministic Python dimension arithmetic, Python `3.12.11`
- Maintained support:
  [`lib/cartan_rank_two`](../../lib/cartan_rank_two)
- Nondeterminism: none
- Exact command from the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension25-gldim3-profile-filter.py \
  > data/cartan-determinant-counterexample/rank-two-dimension25-gldim3-profile-filter.json
```

## Exact frontier

The `18` positive labeled Cartan matrices form five orbits. Claim 14
immediately removes three. The two profile orbits and their normalized
coarse-surviving arrow pairs are

```text
[[5,2],[13,5]]: (7,1),(8,1),(9,1),(10,1),(11,1),(12,1);
[[5,4],[ 9,7]]: (5,2),(5,3),(6,2),(6,3),
                 (7,2),(7,3),(8,2),(8,3).
```

The exact profile partition is:

| Cartan orbit | Profiles | Deletion | Overlap | Rectangle | Full product | Asymmetric |
|---|---:|---:|---:|---:|---:|---:|
| `[[5,2],[13,5]]` | 86 | 52 | 34 | 0 | 0 | 0 |
| `[[5,4],[9,7]]` | 322 | 89 | 222 | 4 | 3 | 4 |
| **Total** | **408** | **141** | **256** | **4** | **3** | **4** |

No profile remains.

## Structural residuals

The ordinary deletion and overlap-product capacities leave eleven profiles,
all for `[[5,4],[9,7]]`. Every one forces raw cubic-intersection dimensions
at least `(18,8)`.

- Four profiles have second arrow count two. Both contraction spaces of a
  four-dimensional quadratic layer have upper rank at most two. The
  two-sided rank-two lemma makes that layer a `2 by 2` tensor rectangle,
  giving a first cubic intersection of dimension at most `10<18`.
- Three profiles have quadratic dimensions `(3,6)`. The first cubic
  intersection reaches the product bound `18`, while the corresponding
  contraction space has upper rank one. Common-factor rigidity then bounds
  the opposite cubic intersection by `3<8`.
- Four profiles have quadratic dimensions `(4,5)` and second arrow count
  three. Reduced upper-rank-two classification gives either a
  two-dimensional middle support, which the opposite cubic bound compresses
  to a `2 by 2` rectangle, or an `R(1,1)` space. The resulting first cubic
  upper bounds are respectively `10` and `15`, both below `18`.

Thus every algebra in the stated scope has `gldim>3`. This is not a claim
of infinite global dimension.

## Output

The machine-readable artifact is
`rank-two-dimension25-gldim3-profile-filter.json`.
It records the full Cartan and arrow frontier, all `408` profiles, each
capacity calculation, and the structural certificate assigned to each of
the eleven final residuals.

## Canonical implications

- Close the complete split-basic rank-two dimension-25 frontier at
  `gldim<=3` over every field.
- Reuse the maintained cubic-forcing and contraction-rank API at the next
  rank-two frontier before considering presentation enumeration.
