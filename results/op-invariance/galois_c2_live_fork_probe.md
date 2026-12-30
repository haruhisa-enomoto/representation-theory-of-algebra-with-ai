# Live-interface quadratic Galois-orbit OP probe

Date: `2026-07-12T00:57:33+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/galois_orbit_profile_probe.py --mode livefork`

Conventions: right modules over `GF(4)`. Frobenius `x -> x^2` is composed with the diagram involution exchanging the two live fork leaves. Descended rank is the number of selected module orbits.

This is a targeted form/descent test, not a census.

| case | split indecs | module orbits | descent certified | Q invariant closed | S invariant closed | weighted OP |
|---|---:|---:|---|---:|---:|---|
| `crossing_C2_live_fork` | 33 | 28 | YES | 17664 | 17664 | MATCH |
| `crossing_C2_live_diamond` | 41 | 35 | YES | 142848 | 142848 | MATCH |
| `crossing_C2_live_diamond_tail` | 51 | 44 | YES | 1511424 | 1511424 | MATCH |

## crossing_C2_live_fork

Presentation action: crossing core fixed; 5 <-> 6 and e <-> f; the two crossing zero relations a d and b c are fixed.

GF(4) action cycles (zero-based QPA indices): `[[0], [1], [2], [3], [4], [5, 6], [7], [8], [9], [10], [11, 12], [13], [14], [15], [16], [17], [18, 19], [20], [21], [22], [23], [24, 25], [26], [27], [28], [29], [30], [31, 32]]`.

All 33 GF(4)-indecomposables have one-dimensional endomorphism algebra (brick shortcut): `True`.

Finite-field orbit/scalar-extension descent certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 6, 20, 51, 108, 198, 325, 488, 681, 892, 1104, 1297, 1450, 1546, 1574, 1531, 1422, 1260, 1064, 854, 649, 464, 309, 189, 104, 50, 20, 6, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 6, 20, 51, 108, 198, 325, 488, 681, 892, 1104, 1297, 1450, 1546, 1574, 1531, 1422, 1260, 1064, 854, 649, 464, 309, 189, 104, 50, 20, 6, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

Design obstruction: the live C2 fork is the maximal ordinary fan before the C3 attachment creates an affine-D4 convex subquiver.

Representation-finite Tits certificate: weak positivity is certified, and all `33` positive roots are exactly the QPA dimension vectors.

Exact invariant Horn-component migration: non-singleton component sizes are `Q=[26]` and `S=[22, 4]`; their profile products agree coefficientwise. The distinguished six-state factor is `[1,1,2,1,1]`.

## crossing_C2_live_diamond

Presentation action: crossing core fixed; 5 <-> 6, e <-> f, g <-> h; the mesh relation e g-f h changes sign.

GF(4) action cycles (zero-based QPA indices): `[[0], [1], [2], [3], [4], [5, 6], [7], [8], [9], [10], [11], [12, 13], [14], [15], [16, 17], [18], [19], [20], [21], [22], [23], [24], [25], [26, 27], [28], [29], [30], [31], [32, 33], [34], [35], [36], [37], [38, 39], [40]]`.

All 41 GF(4)-indecomposables have one-dimensional endomorphism algebra (brick shortcut): `True`.

Finite-field orbit/scalar-extension descent certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 7, 27, 78, 186, 384, 710, 1202, 1891, 2793, 3900, 5174, 6546, 7922, 9193, 10248, 10989, 11345, 11283, 10812, 9981, 8871, 7583, 6225, 4898, 3684, 2639, 1791, 1143, 679, 370, 181, 77, 27, 7, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 7, 27, 78, 186, 384, 710, 1202, 1891, 2793, 3900, 5174, 6546, 7922, 9193, 10248, 10989, 11345, 11283, 10812, 9981, 8871, 7583, 6225, 4898, 3684, 2639, 1791, 1143, 679, 370, 181, 77, 27, 7, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

Design obstruction: this is the first diagram fold in the hunt whose new orbit variables meet the asymmetric core through a live binomial mesh.

Representation-finite Tits certificate: weak positivity is certified, and all `41` positive roots are exactly the QPA dimension vectors.

Exact invariant Horn-component migration: non-singleton component sizes are `Q=[30, 3]` and `S=[29, 4]`; their profile products agree coefficientwise. The distinguished six-state factor is `[1,1,2,1,1]`.

## crossing_C2_live_diamond_tail

Presentation action: the diamond arms are exchanged, its mesh relation changes sign, and the post-mesh tail t is fixed.

GF(4) action cycles (zero-based QPA indices): `[[0], [1], [2], [3], [4], [5, 6], [7], [8], [9], [10], [11], [12], [13, 14], [15], [16], [17], [18, 19], [20], [21], [22], [23], [24, 25], [26], [27], [28], [29], [30], [31, 32], [33], [34], [35], [36], [37], [38, 39], [40], [41], [42], [43], [44], [45, 46], [47], [48], [49], [50]]`.

All 51 GF(4)-indecomposables have one-dimensional endomorphism algebra (brick shortcut): `True`.

Finite-field orbit/scalar-extension descent certified: `True`.

Invariant Fac profile, weighted by selected module orbits: `[1, 8, 35, 113, 299, 684, 1400, 2623, 4570, 7484, 11605, 17130, 24167, 32695, 42535, 53338, 64594, 75665, 85842, 94417, 100762, 104401, 105066, 102728, 97597, 90092, 80786, 70338, 59422, 48663, 38585, 29576, 21873, 15567, 10625, 6922, 4277, 2485, 1342, 663, 293, 112, 35, 8, 1]`.

Invariant Sub profile, weighted by selected module orbits: `[1, 8, 35, 113, 299, 684, 1400, 2623, 4570, 7484, 11605, 17130, 24167, 32695, 42535, 53338, 64594, 75665, 85842, 94417, 100762, 104401, 105066, 102728, 97597, 90092, 80786, 70338, 59422, 48663, 38585, 29576, 21873, 15567, 10625, 6922, 4277, 2485, 1342, 663, 293, 112, 35, 8, 1]`.

The QPA matrix twist, not dimension vectors alone, identifies the permutation.  The complete Horn family was independently checked to be preserved by that permutation.

GF(2) and GF(4) enumerations have the same pairwise-distinct dimension vectors in the same order; every module in both enumerations is a brick. Hom base change makes the endomorphism ring of each scalar-extended GF(2) indecomposable one-dimensional, so it remains indecomposable; the distinct signatures and equal counts then exhaust the GF(4) list. Hom base change also transports the exact Horn closure systems.

Design obstruction: the fixed tail tests whether the live-mesh compensation survives a nontrivial one-sided continuation.

Representation-finite Tits certificate: weak positivity is certified, and all `51` positive roots are exactly the QPA dimension vectors.

Exact invariant Horn-component migration: non-singleton component sizes are `Q=[34, 6, 2]` and `S=[38, 4]`; their profile products agree coefficientwise. The distinguished six-state factor is `[1,1,2,1,1]`.

## Interpretation

For the rows marked descent-certified, finite-field Galois descent is controlled. In the brick case the Brauer/norm and Hilbert-90 arguments apply; in the absolute-split case Lang's theorem applies to connected local unit groups. Thus split indecomposable orbits are exactly descended indecomposables, and invariant Fac/Sub closed sets are exactly the corresponding closed subcategories of the fixed algebra. The positive-definite finite-type and live-interface certificates are recorded in the accompanying note.
