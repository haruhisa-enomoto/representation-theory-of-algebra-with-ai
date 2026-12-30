# Iwanaga near misses and their complete vertex-corner census

Date: 2026-08-05T09:16:33+09:00
Agent: codex

Status: source identity and seed properties `proved/literature`; the two
near-miss constructions and all 3,070 corner classifications
`verified-computationally` over `GF(2)`; transfer to the algebraic closure of
`GF(2)` uses `ar-map-counterexample:3` (`proved/agent`).

## Target and seed

The target is the right-module Auslander--Reiten-map characterization in
[`homological-implications:56`](../../homological-implications/CLAIMS.md#56-auslander--reiten-map-characterization-conjecture): a finite-dimensional
algebra over an algebraically closed field should be Auslander--Gorenstein if
the last nonzero projective-resolution terms of its indecomposable injectives
define a bijection to the indecomposable projectives.

The seed is the example on source page 110 of Yasuo Iwanaga, *On rings with
finite self-injective dimension II*, Tsukuba J. Math. **4** (1980), 107--113.
Iwanaga takes the subalgebra of `M_8(k)` with basis

```text
c11+c88, c22+c55, c33+c44, c66, c77,
c21, c31, c32, c54, c86, c87.
```

The load-bearing `c54` was checked against the source image
`references/derived/pages/iwanaga-finite-self-injective-dimension-II_p4.png`,
not inferred from OCR.  Iwanaga states that the algebra is 2-Gorenstein, has
infinite global dimension, and that every term in its minimal injective
resolution has projective dimension two.  The last condition makes it a
particularly sharp non-Auslander seed.

Multiplication of the displayed matrix units gives the split basic
11-dimensional bound quiver algebra

```text
3 -c-> 2 -d-> 3,     2 -a-> 1 -e-> 4,     1 -f-> 5,
cd=dc=ae=af=0,
```

with traversal-order products.  All computations below use finitely
generated right modules.

## Two generator-cogenerator near misses

Let `R` be the seed and let repeated isomorphism classes be removed before
taking endomorphisms.  Over `GF(2)` define

```text
Gamma_10 = End_R(basic(R direct-sum DR direct-sum S3)),
Gamma_11 = End_R(basic(R direct-sum DR direct-sum S1 direct-sum S3)).
```

QPA obtains complete bound-quiver presentations with respectively 10
vertices and 12 arrows, and 11 vertices and 13 arrows.  Their right AR maps
are well-defined but miss bijectivity by one collision:

```text
Gamma_10: [7,10,1,9,8,2,3,4,5,10]   (missing 6),
Gamma_11: [10,11,1,9,8,2,3,4,5,7,11] (missing 6).
```

These are therefore relation-deformation targets: rerouting one terminal
summand to projective 6 would repair the only visible combinatorial defect.

## Exhaustive vertex-corner census

For each nonempty vertex subset `I`, the verifier forms the exact corner
`e_I Gamma e_I` and applies the maintained QPA AR-map classifier.  The
classification is complete, with no resolution cutoff:

| Host | Corners | Auslander--Gorenstein | Infinite injective pd | Nonbijective | Fails 1-Gorenstein | Counterexamples | Unresolved |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Gamma_10` | 1,023 | 453 | 33 | 53 | 484 | 0 | 0 |
| `Gamma_11` | 2,047 | 867 | 58 | 114 | 1,008 | 0 | 0 |
| Total | 3,070 | 1,320 | 91 | 167 | 1,492 | 0 | 0 |

Here an infinite projective dimension is certified by a closed cycle in the
indecomposable syzygy-summand graph.  The remaining finite cases are resolved
far enough to identify the terminal projectives and test every relevant
Auslander bound.

Because the seed, the two endomorphism constructions, and their vertex
corners are split basic and defined with coefficient-one relations over
`GF(2)`, scalar extension preserves the projective and injective resolutions,
terminal maps, and Auslander--Gorenstein property.  Thus the same negative
census holds for these base-changed corners over the algebraic closure of
`GF(2)`.  It does not cover deformations with new coefficients or relation
subspaces first defined over a larger field.

## Exact deformation audit of `Gamma_10`

The 10-vertex algebra has dimension 35 and arrows

```text
1->8(a1), 1->9(a2), 2->3(a3), 2->7(a4), 3->6(a5),
4->1(a6), 5->1(a7), 6->10(a8), 7->6(a9),
8->2(a10), 9->2(a11), 10->2(a12),
```

with minimal relations

```text
a1a10+a2a11, a3a5+a4a9,
a6a2, a7a1, a9a8, a10a4, a11a4, a12a3.            (1)
```

The load-bearing projective-resolution tops are

```text
I2:  P1+P3, P2, P6, P10,
I10: P3,    P2, P3, P10,
```

and `id(P6)=3`.  Thus a rerouting of the terminal term of `I10` from `P10`
to the missing `P6` would preserve a genuine degree-two Auslander violation
at `I2`, if the rest of the resolutions could be held fixed.

They cannot be held fixed by a coefficient degeneration of the second
diamond.  Every nonzero coefficient pair in the two diamonds is removed by
arrow rescaling; all 20 pairs over `GF(3)` and `GF(5)` reproduce the same
collision.  Setting `a3a5=0` does reroute `I10` to

```text
P3, P2, P3, P6,
```

but simultaneously shortens `I2` to `P1+P3,P2` and breaks the first
1-Gorenstein gate at injectives `2,6,7,10`.  The same diamond relation is
therefore inseparable in three roles: it maintains the gate, creates the
early `P6` violation, and creates the terminal collision.

Two minimal one-point repairs isolate the remaining obstruction.

- Adding a sink arrow `6->11` and only the new relation `a5(6->11)=0`
  preserves every first gate and leaves all injective projective dimensions
  finite, but the last term for `I2` is `P10 direct-sum P11`.  This is
  structural: `Omega^2(I2)=S6`, while the two outgoing arrows force
  `top(rad P6)=S10 direct-sum S11`; no admissible higher relation can make
  that top indecomposable.
- The canonical generator-cogenerator completion
  `End_R(R direct-sum DR direct-sum S3 direct-sum S2)` has dimension 39 and
  terminal permutation
  `[7,11,1,9,8,2,3,4,5,6,10]`, but is Auslander--Gorenstein.  Its relevant
  tops are

  ```text
  I2:  P1+P3, P2, P11,
  I10: P3, P2, P3+P11, P6.
  ```

  The insertion repairs the collision precisely by moving `P6` out of the
  early forbidden degree and into the matching terminal degree.

Thus the exact local deformation target is no longer merely “send `I10` to
`P6`.”  It must preserve the repaired terminal permutation while forcing a
high-injective-dimension projective to occur strictly before its permitted
degree, without recreating a decomposable terminal term.

## Reproduction

Program:

```text
experiments/phantom-counterexample/verify_ar_map_iwanaga_corners.py
experiments/phantom-counterexample/verify_ar_map_iwanaga_deformations.py
```

Command from repository root:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/phantom-counterexample/verify_ar_map_iwanaga_corners.py

UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/phantom-counterexample/verify_ar_map_iwanaga_deformations.py
```

Engine: the `qpa` Python binding to `qpa-rust 0.1.0`; Python 3.12.11;
`GF(2)`; right modules; traversal-order products.  The relation search bound
is 10, the projective/cosyzygy bounds are 24, and the syzygy-summand class
bound is 256.  The complete expected manifest is
[`ar-map-iwanaga-corner-census.json`](../../../results/phantom-counterexample/ar-map-iwanaga-corner-census.json).
The deformation manifest is
[`ar-map-iwanaga-deformations.json`](../../../results/phantom-counterexample/ar-map-iwanaga-deformations.json).

## Canonical implications

- Every vertex deletion from the two most economical Iwanaga
  generator-cogenerator near misses is closed; repeating corner selection has
  no expected value.
- The near-terminal vectors remain useful synthesis data.  The live move is a
  coupled relation or attachment that preserves the repaired terminal
  permutation while restoring an early high-injective-dimension projective.
  Coefficient-only changes, a new sink at vertex 6, and the canonical `+S2`
  completion are now closed.
- This is an exact negative stratum, not evidence for the conjecture outside
  the stated two endomorphism algebras and their corners.
