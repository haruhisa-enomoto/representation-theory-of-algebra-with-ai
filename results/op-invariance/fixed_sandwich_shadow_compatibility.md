# Fixed-sandwich shadow compatibility discriminator

Date: 2026-07-15T17:37:14+09:00
Command: bash tools/uv-run python experiments/op-invariance/fixed_sandwich_shadow_compatibility.py
Conventions: right modules over GF(2); zero-based QPA indecomposable indices; H=End(G)/[injectives] in the oracle's source-to-target block convention; J_R is the stable ideal of maps factoring through coordinate vertices R; U=HaH for projective-noninjective a and V=HbH for b=tau(injective-nonprojectives); left shadow UJ_R and right shadow J_RV are multiplied as exact GF(2) subspaces modulo maps through injectives
Scope: four fixed GF(2) exact cores: maximal crossing, maximal loop, maximal hereditary D4, and mixed-sign hereditary D5. This is a mechanism discriminator, not a census.

## Exact graph comparison

| case/core | shores | relation | edges | max matching | Hall? | components | degree distributions (L / R) |
|---|---:|---|---:|---:|---|---:|---|
| `crossing`/7961 | 20/20 | realized | 192 | 20 | yes | 1 | 4:4, 8:12, 20:4 / 4:4, 8:12, 20:4 |
| `crossing`/7961 | 20/20 | product | 256 | 20 | yes | 1 | 4:4, 12:8, 16:4, 20:4 / 4:4, 12:8, 16:4, 20:4 |
| `loop_two_exits`/1991 | 8/8 | realized | 36 | 5 | no | 1 | 1:4, 8:4 / 4:7, 8:1 |
| `loop_two_exits`/1991 | 8/8 | product | 36 | 5 | no | 1 | 1:4, 8:4 / 4:7, 8:1 |
| `D4_hereditary`/3855 | 16/16 | realized | 144 | 10 | no | 1 | 2:8, 16:8 / 8:14, 16:2 |
| `D4_hereditary`/3855 | 16/16 | product | 144 | 10 | no | 1 | 2:8, 16:8 / 8:14, 16:2 |
| `D5_hereditary`/519186 | 42/42 | realized | 560 | 30 | no | 1 | 2:6, 4:8, 6:4, 16:18, 30:4, 42:2 / 4:16, 6:2, 8:8, 24:14, 42:2 |
| `D5_hereditary`/519186 | 42/42 | product | 696 | 30 | no | 1 | 2:6, 8:12, 16:6, 20:12, 42:6 / 6:18, 18:8, 24:10, 30:4, 42:2 |

Every relation is connected but nonrectangular: its sole component is not complete bipartite. No product-compatibility relation is regular with the same degree on the two shores.

## First obstruction

Realized incidence is always contained in product compatibility. If a raw coordinate `R` realizes both shadows, then the coordinate ideal is idempotent and

    (U J_R)(J_R V)=U J_R^2 V=U J_R V=W_K.

The loop core `1991` shows that the extra algebraic condition does not repair Hall: the two relations are exactly equal. Q shadows `1984` and `1986` have the unique common compatible right shadow `1991`, so their two-element set has one neighbor. Both maximum matchings have size `5<8`.

The same equality of relations and Hall failure occurs on maximal D4 (`10<16`). Mixed D5 product compatibility adds edges but still fails Hall (`30<42`). Crossing passes both matching tests, but its connected compatibility graph is irregular and nonrectangular. That explicit matching is a noncircular finite certificate for the fixed crossing core, but no uniform rule or structural theorem produces it; the other mandatory controls show that it cannot be the universal count mechanism. Merely observing that the sole connected component is balanced would instead reuse the already-equal shore sizes.

## Signed product-defect audit

| case/core | shores | distinct full-product profiles L/R | rank dim(LR) / dim-defect / 2^defect / product-poset Mobius | atomic-middle full profiles L/R / rank sum_x dim(LJ_xR) |
|---|---:|---:|---:|---:|
| `crossing`/7961 | 20/20 | 5/5 | 5 / 4 / 5 / 5 | 5/5 / 4 |
| `loop_two_exits`/1991 | 8/8 | 5/8 | 4 / 3 / 5 / 5 | 8/8 / 2 |
| `D4_hereditary`/3855 | 16/16 | 9/12 | 5 / 4 / 7 / 6 | 16/16 / 2 |
| `D5_hereditary`/519186 | 42/42 | 23/30 | 16 / 15 / 20 / 17 | 42/42 / 8 |

The top left and right shadows are universal product-compatible vertices. Hence both ordinary Dowker complexes are full simplices. Deleting those two cone points does not repair the labeled table. On loop `1991`, the distinct left shadows `[1985, 1987, 1989]` still have identical exact product subspaces against every remaining right shadow. On mixed D5 the first surviving duplicate group is `[492546, 492562]`.

Therefore no scalar pairing of the form `B(L,R)=phi(LR)` can be nondegenerate on the shadow quotients, even when `phi` retains the full product subspace before scalarization. Total product dimension, defect dimension, exponential defect weight, and the upper Mobius character of the realized product-subspace poset all have the strict ranks displayed above. In all four fixed controls every cross intersection is exactly `L intersect R=W`; the resulting elementary Mayer--Vietoris dimension character is consequently separable and does not restore rank.

The first higher word `L J_x R` is genuinely richer: its complete subspace-valued profile separates both shores on loop, D4, and mixed D5, though not crossing. Its individual dimension matrices remain very low rank, as does their unweighted sum. Thus a surviving higher index must retain actual atomic channel subspaces and further crossing data; a scalar middle-channel contraction is not enough.

## Conclusion

Exact-product compatibility is a genuine algebraic enlargement of raw incidence in crossing and D5, but it cannot universally pair the shadow sets and supplies no regular or rectangular double-count. The stronger product-defect audit rules out every pairwise scalar character of `LR`, not only the binary predicate. A structural conservation law must use a higher, nonlocal channel complex or independent representation-theoretic labels.
