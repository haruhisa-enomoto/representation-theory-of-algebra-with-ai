# Relation-mixing Galois-orbit OP probe

Date: `2026-07-11T17:32:19+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/galois_orbit_profile_probe.py --mode mixing`

Conventions: right modules over `GF(4)`. The semilinear generator acts by `lambda -> lambda^2`, fixes the bound-quiver diagram, and sends the truncated loop matrix `X` to `X^(2)+X^(2)^2`. The descended rank is the number of selected module orbits.

This is a targeted form/descent test, not a census.

| case | split indecs | module orbits | descent certified | Q invariant closed | S invariant closed | weighted OP |
|---|---:|---:|---|---:|---:|---|
| `lollipop_loop_transvection` | 7 | 7 | YES | 20 | 20 | MATCH |
| `crossing_loop_transvection` | 21 | 21 | YES | 3720 | 3720 | MATCH |

## lollipop_loop_transvection

Presentation action: vertices and a fixed; loop x maps to x+x^2 before Frobenius.

GF(4) action cycles (zero-based QPA indices): `[[0], [1], [2], [3], [4], [5], [6]]`.

All 7 GF(4)-indecomposables have one-dimensional endomorphism algebra (brick shortcut): `False`.

Finite-field orbit/scalar-extension descent certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 2, 3, 4, 4, 3, 2, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 2, 3, 4, 4, 3, 2, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

The inline no-band certificate gives the complete field-independent string-module list over both fields. Every string stays indecomposable after arbitrary scalar extension, so its local endomorphism algebra has residue field equal to the ground field. The finite-field absolute-split descent theorem then replaces the brick hypothesis: connected unit groups give existence and uniqueness of forms by Lang's theorem, and Hom base change transports the exact trace/joint-kernel Horn systems.

Representation-finite string certificate: no band and exactly `7` field-independent string modules.

Connected-automorphism obstruction: the family `tau_t(x)=x+t*x^2, t in G_a` lies in the identity component and fixes every indecomposable isomorphism class. The explicit `GF(4)` additive-Hilbert-90 coboundary also makes the fixed form split.

## crossing_loop_transvection

Presentation action: all vertices and arrows a,b,c,d fixed; loop x maps to x+x^2 before Frobenius.

GF(4) action cycles (zero-based QPA indices): `[[0], [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13], [14], [15], [16], [17], [18], [19], [20]]`.

All 21 GF(4)-indecomposables have one-dimensional endomorphism algebra (brick shortcut): `False`.

Finite-field orbit/scalar-extension descent certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 5, 15, 36, 72, 125, 193, 269, 342, 399, 429, 426, 391, 331, 258, 184, 119, 69, 35, 15, 5, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 5, 15, 36, 72, 125, 193, 269, 342, 399, 429, 426, 391, 331, 258, 184, 119, 69, 35, 15, 5, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

The inline no-band certificate gives the complete field-independent string-module list over both fields. Every string stays indecomposable after arbitrary scalar extension, so its local endomorphism algebra has residue field equal to the ground field. The finite-field absolute-split descent theorem then replaces the brick hypothesis: connected unit groups give existence and uniqueness of forms by Lang's theorem, and Hom base change transports the exact trace/joint-kernel Horn systems.

Design obstruction: the additive path transvections x -> x+t*x^2 form a connected G_a subgroup of Aut(B), hence fix every indecomposable isoclass in finite representation type.

Representation-finite string certificate: no band and exactly `21` field-independent string modules.

Connected-automorphism obstruction: the family `tau_t(x)=x+t*x^2, t in G_a` lies in the identity component and fixes every indecomposable isomorphism class. The explicit `GF(4)` additive-Hilbert-90 coboundary also makes the fixed form split.

## Interpretation

For the rows marked descent-certified, finite-field Galois descent is controlled. In the brick case the Brauer/norm and Hilbert-90 arguments apply; in the absolute-split case Lang's theorem applies to connected local unit groups. Thus split indecomposable orbits are exactly descended indecomposables, and invariant Fac/Sub closed sets are exactly the corresponding closed subcategories of the fixed algebra. Both genuine path transvections act trivially on indecomposable isomorphism classes, exactly as the connected-automorphism theorem predicts.
