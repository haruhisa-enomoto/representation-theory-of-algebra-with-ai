# Cubic Galois-orbit OP probe

Date: `2026-07-11T17:05:41+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/galois_orbit_profile_probe.py --mode c3`

Conventions: right modules. The split algebras are taken over `GF(8)`. The generator of `Gal(GF(8)/GF(2))` acts on scalars by `x -> x^2` and on the bound quiver by the displayed order-three diagram action. The descended rank is the number of selected Galois orbits of split indecomposables.

This is a targeted form/descent test, not a census.

| case | split indecs | module orbits | descent certified | Q invariant closed | S invariant closed | weighted OP |
|---|---:|---:|---|---:|---:|---|
| `D4_triality` | 12 | 6 | YES | 12 | 12 | MATCH |
| `crossing_C3_sink_fan` | 24 | 18 | YES | 3024 | 3024 | MATCH |

## D4_triality

Presentation action: a -> b -> c -> a; there are no relations.

GF(8) action cycles (zero-based QPA indices): `[[0], [1, 3, 2], [4], [5, 7, 6], [8], [9, 11, 10]]`.

All 12 GF(8)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 2, 2, 2, 2, 2, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 2, 2, 2, 2, 2, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(8) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(8) list. Hom base change also transports the exact Horn closure systems.

## crossing_C3_sink_fan

Presentation action: crossing core fixed; 5 -> 6 -> 7 -> 5 and e1 -> e2 -> e3 -> e1; c e1, c e2, c e3 are cycled.

GF(8) action cycles (zero-based QPA indices): `[[0], [1], [2], [3], [4], [5, 7, 6], [8], [9], [10], [11, 13, 12], [14], [15], [16], [17], [18, 20, 19], [21], [22], [23]]`.

All 24 GF(8)-indecomposables have one-dimensional endomorphism algebra: `True`.

Brick-orbit/scalar-extension shortcut certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 6, 20, 50, 101, 172, 254, 331, 386, 405, 383, 326, 248, 167, 98, 49, 20, 6, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 6, 20, 50, 101, 172, 254, 331, 386, 405, 383, 326, 248, 167, 98, 49, 20, 6, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(8) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(8) list. Hom base change also transports the exact Horn closure systems.

Design obstruction: making c e1,c e2,c e3 live creates the hereditary affine-D4 convex subquiver on vertices 0,3,5,6,7.

Representation-finite Tits certificate: weak positivity is certified, and all `24` positive roots are exactly the QPA dimension vectors.

Forced-interface factorization: `R_descent(crossing_C3_sink_fan;q) = (1+q+q^2+q^3+q^4+q^5) R(crossing;q)`.

## Interpretation

For the rows marked descent-certified, the brick hypothesis makes Galois descent controlled: finite-field norm surjectivity removes the fixed-orbit `H^2` obstruction, and Hilbert 90 removes `H^1` ambiguity.  Thus split indecomposable orbits are exactly descended indecomposables, and invariant Fac/Sub closed sets are exactly the corresponding closed subcategories of the fixed algebra.
