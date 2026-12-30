# Outer local boundary index refutation sweep

Date: 2026-08-06
Time: 21:25 JST

Script: `experiments/op-conjecture-formalization/outer_local_boundary_index_test.py`

Machine-readable output:

- `data/outer_local_boundary_index_test_2026-08-06.json`

## Target

The single-skeleton candidate `OuterLocalBoundaryIndex` of the
op-conjecture formalization thread
(`formalization/op_conjecture/OpConjecture/RepresentationTheory/FourVertexOuterLocalBoundaryIndex.lean`):

```text
card O(rho) = card B(rho),

O = injective-fourth outer M6 endpoints
    + nonprojective/noninjective-second outer pairs with injective target
    + injective-second outer pairs with nonprojective translated target,
B = different-orbit projective-target common-target pairs
    + trimmed different-orbit literal-source common-target pairs
    + reverse-last boundary pairs,
```

together with the live crossed obligation
`IntrinsicOuterLocalStrataReversalBalance`:

```text
Osum(sigma) + RL(tau) = Osum(tau) + RL(sigma)
```

for aligned opposite skeletons.  The script mirrors the Lean occurrence
families combinatorially on explicit finite AR translation quivers; the
mirrored predicate dictionary is documented in its header.

## Scope

Exactly 142 skeletons, each tested with its opposite (284 sides):

- all `2^(n-1)` orientations of `A_n`, `n = 2..6` (62 quivers, knitted
  hereditary AR quivers);
- all 8 orientations of `D_4`, all 16 of `D_5`, all 32 of `E_6`;
- linear Nakayama `k(A_n)/rad^N`, `n = 2..6`, `2 <= N <= n` (15 algebras);
- cyclic Nakayama on `n` vertices with `rad^N = 0`, `n = 2..4`,
  `N = 2..4` (9 algebras; cyclic arrow orbits, self-injective).

No symmetry reduction was applied; the orientation lists are complete as
stated.

## Results

- `OuterLocalBoundaryIndex` fails on 262 of the 284 sides.  It is
  refuted; the smallest witness is `k(A_3)` (below).
- The crossed balance `Osum(sigma) + RL(tau) = Osum(tau) + RL(sigma)`
  holds for all 142 aligned pairs, with zero failures.
- Per-skeleton self-validation against identities already proved in Lean
  passed in every case: `|P| = |I|`; the different-orbit corner identity;
  `B1 + B2` equal to both the target- and source-boundary complements of
  the fixed outer intersection; and aligned invariance of `B1 + B2`.

## Hand-checked witness (`k(A_3)`, quiver `3 -> 2 -> 1`)

AR quiver: `P1 -> P2 -> P3 = I1`, `P2 -> S2 -> I2`, `P3 -> I2 -> S3`;
`tau S3 = S2`, `tau S2 = P1`, `tau I2 = P2`.  Arrow orbits: one chain
`[P1->P2, P2->S2, S2->I2, I2->S3]` and one chain `[P2->P3, P3->I2]`.

The ordered pair `(P3 -> I2, S2 -> I2)` has nonprojective common target
`I2`, first source `P3 = I1` projective and injective, different orbits,
second source `S2` nonprojective and noninjective, and injective common
target — one occurrence in `O`.  All three `B` families are empty: no
projective vertex has two incoming arrows in different orbits; the only
interior arrows are `P2 -> S2` and `S2 -> I2`, which share no common
target in different orbits; and the unique literal-source candidate
`(P2 -> S2, P2 -> S2)` fails the reverse-last arrow condition
(`S3 -> I2` is not an arrow).  Hence `card O = 1`, `card B = 0`.

The script asserts this witness exactly (`a3_witness_check`).

## Interpretation

The refuted statement was only ever recorded as an `open` sufficient
route; no Lean result depends on it.  The live crossed balance is
strictly weaker and is supported at the full scope above, including
cyclic orbits and self-injective cases.  Since `B1 + B2` is proved
aligned-invariant, the crossed balance is equivalent to aligned
invariance of `Osum - RL`, which is the transport now suggested for
formalization.
