# Quadratic Galois-orbit OP probe

Date: `2026-07-11T16:26:27+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/galois_orbit_profile_probe.py`

Conventions: right modules.  The split algebras are taken over `GF(4)`. The generator of `Gal(GF(4)/GF(2))` acts on scalars by `x -> x^2` and on the bound quiver by the displayed diagram involution.  The descended rank is the number of selected Galois orbits of split indecomposables.

This is a targeted form/descent test, not a census.

| case | split indecs | module orbits | descent certified | Q invariant closed | S invariant closed | weighted OP |
|---|---:|---:|---|---:|---:|---|
| `D4_leaf_swap` | 12 | 9 | YES | 48 | 48 | MATCH |
| `auslander_A3_fork_arm_swap` | 18 | 12 | YES | 200 | 200 | MATCH |
| `crossing_double_arm_swap` | 13 | 8 | YES | 40 | 40 | MATCH |
| `bowtie_cycle_arm_swap` | 11 | 7 | YES | 20 | 20 | MATCH |
| `bowtie_cross_arm_swap` | 11 | 7 | NO | 20 | 20 | MATCH |
| `commutative_square_arm_swap` | 11 | 8 | YES | 40 | 40 | MATCH |
| `star_tail_short_arm_swap` | 14 | 11 | YES | 144 | 144 | MATCH |
| `commutative_square_tail_arm_swap` | 18 | 14 | YES | 288 | 288 | MATCH |

## D4_leaf_swap

Presentation action: a <-> b, c fixed; there are no relations.

GF(4) action cycles (zero-based QPA indices): `[[0], [1, 2], [3], [4], [5, 6], [7], [8], [9, 10], [11]]`.

All 12 GF(4)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 3, 5, 7, 8, 8, 7, 5, 3, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 3, 5, 7, 8, 8, 7, 5, 3, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

## auslander_A3_fork_arm_swap

Presentation action: (a1 a6) <-> (a4 a5); a2 a1-a3 a4 changes sign; a2 a1 a5 maps to a3 a4 a6=a2(a1 a6) modulo the binomial relation.

GF(4) action cycles (zero-based QPA indices): `[[0, 2], [1], [3, 5], [4], [6, 8], [7], [9, 10], [11], [12, 13], [14], [15, 17], [16]]`.

All 18 GF(4)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 4, 9, 16, 24, 30, 32, 30, 24, 16, 9, 4, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 4, 9, 16, 24, 30, 32, 30, 24, 16, 9, 4, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

## crossing_double_arm_swap

Presentation action: 1 <-> 2, 3 <-> 4; a <-> b, c <-> d; the zero paths a d and b c are exchanged.

GF(4) action cycles (zero-based QPA indices): `[[0], [1, 2], [3, 4], [5], [6, 7], [8], [9, 10], [11, 12]]`.

All 13 GF(4)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 3, 5, 7, 8, 7, 5, 3, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 3, 5, 7, 8, 7, 5, 3, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

## bowtie_cycle_arm_swap

Presentation action: 2 <-> 3; a1 <-> a2, a3 <-> a4; the two pairs of opposite-arm zero paths are exchanged.

GF(4) action cycles (zero-based QPA indices): `[[0], [1, 2], [3], [4], [5, 6], [7, 8], [9, 10]]`.

All 11 GF(4)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 2, 3, 4, 4, 3, 2, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 2, 3, 4, 4, 3, 2, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct (dimension vector, top dimension vector) signatures in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems. The no-band string certificate independently gives the same field-independent module and graph-map description.

## bowtie_cross_arm_swap

Presentation action: 2 <-> 3; a1 <-> a2, a3 <-> a4; both the return and crossed zero-path pairs are exchanged.

GF(4) action cycles (zero-based QPA indices): `[[0], [1, 2], [3], [4], [5, 6], [7, 8], [9, 10]]`.

All 11 GF(4)-indecomposables have one-dimensional endomorphism algebra: `False`.

Brick-orbit/scalar-extension shortcut certified: `False`.

Invariant Fac profile, weighted by selected module orbits: `[1, 2, 3, 4, 4, 3, 2, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 2, 3, 4, 4, 3, 2, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

Neither the pairwise-distinct-(dimension,top)-signature shortcut nor the all-brick no-band string shortcut is certified for this row. Its invariant profiles are retained only as diagnostics and cannot certify a descended algebra.

## commutative_square_arm_swap

Presentation action: 2 <-> 3; a <-> b, c <-> d; the commutativity relation a c-b d changes sign.

GF(4) action cycles (zero-based QPA indices): `[[0], [1, 2], [3], [4], [5, 6], [7, 8], [9], [10]]`.

All 11 GF(4)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 3, 5, 7, 8, 7, 5, 3, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 3, 5, 7, 8, 7, 5, 3, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

## star_tail_short_arm_swap

Presentation action: 2 <-> 3; b <-> c; the distinguished long arm a d is fixed.

GF(4) action cycles (zero-based QPA indices): `[[0], [1], [2, 3], [4], [5], [6], [7, 8], [9], [10], [11, 12], [13]]`.

All 14 GF(4)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 4, 9, 15, 20, 23, 23, 20, 15, 9, 4, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 4, 9, 15, 20, 23, 23, 20, 15, 9, 4, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

## commutative_square_tail_arm_swap

Presentation action: 2 <-> 3; a <-> b, c <-> d, e fixed; the commutativity relation changes sign.

GF(4) action cycles (zero-based QPA indices): `[[0], [1, 2], [3], [4], [5], [6, 7], [8], [9, 10], [11], [12, 13], [14], [15], [16], [17]]`.

All 18 GF(4)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 4, 9, 16, 24, 32, 38, 40, 38, 32, 24, 16, 9, 4, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 4, 9, 16, 24, 32, 38, 40, 38, 32, 24, 16, 9, 4, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

## Interpretation

For the rows marked descent-certified, the brick hypothesis makes Galois descent controlled: finite-field norm surjectivity removes the fixed-orbit `H^2` obstruction, and Hilbert 90 removes `H^1` ambiguity.  Thus split indecomposable orbits are exactly descended indecomposables, and invariant Fac/Sub closed sets are exactly the corresponding closed subcategories of the fixed algebra. The uncertified crossed-bowtie diagnostic is not a descended-algebra claim.
