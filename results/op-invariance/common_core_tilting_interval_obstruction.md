# Common-core tilting interval obstruction

Date: 2026-07-15T13:42:24+09:00
Command: `uv run python experiments/op-invariance/common_core_tilting_interval_obstruction.py`
Conventions: right B-modules; zero-based module masks; interval order is inclusion of full additive matrix-image-closed subcategories; coordinate rank omits the fixed injective/projective wall.
Scope: exact GF(2) `crossing` and `loop_two_exits` controls read from the cited rank-forgetting certificate; this is not a census.

## Categorical obstruction

At the maximal core `K=Omega`, both relative walls are the whole additive module category:

```text
I_Omega=P_Omega=add(ind B).
```

Hence the relative exact structure is split and `T_Omega=Hom_B(G,G)` is the regular module for the Auslander endomorphism algebra, up to the fixed left/right convention. The associated one-tilting/HRS equivalence is therefore a Morita identity; it supplies no exchange of the two different lower image-closed filters.

More generally, if an additive equivalence and its quasi-inverse transport every object-generated subcategory in the two truncated intervals, then the induced assignments preserve and reflect inclusion. They give an isomorphism of the two interval posets, which must preserve Hasse-cover counts.

The maximal loop intervals refute this possibility. They each have `52` elements with the same rank profile `{'1': 1, '2': 6, '3': 12, '4': 13, '5': 10, '6': 6, '7': 3, '8': 1}`, but their Hasse diagrams have `132` and `127` covers. At coordinate rank three the degree profiles already differ:

```text
Q: {'2,2': 6, '2,4': 6}
S: {'2,2': 3, '2,3': 6, '2,4': 3}
```

Thus no equivalence-induced, inclusion-preserving bijection can identify the whole maximal predecessor intervals on this actual module category. A successful common-core proof must compare cardinalities or rank enumerators by a non-pointwise mechanism such as incidence/Mobius data; it cannot be the literal restriction of the one-tilting equivalence to interval objects.

This does not refute use of nonmaximal tilting bridges, a signed transform between incidence modules, or a nonmonotone cardinality proof. It refutes only the requested direct two-sided functorial transport of whole predecessor intervals.

## Exact interval diagnostics

| control | core | maximal | Q/S elements | Q/S covers | covers equal |
|---|---:|---|---:|---:|---|
| `crossing` | 6168 | no | 4/4 | 4/4 | yes |
| `crossing` | 7961 | yes | 24/24 | 48/48 | yes |
| `loop_two_exits` | 192 | no | 2/2 | 1/1 | yes |
| `loop_two_exits` | 194 | no | 4/4 | 4/4 | yes |
| `loop_two_exits` | 196 | no | 4/4 | 4/4 | yes |
| `loop_two_exits` | 448 | no | 4/4 | 4/4 | yes |
| `loop_two_exits` | 704 | no | 4/4 | 4/4 | yes |
| `loop_two_exits` | 1216 | no | 4/4 | 4/4 | yes |
| `loop_two_exits` | 198 | no | 8/8 | 12/12 | yes |
| `loop_two_exits` | 450 | no | 8/8 | 12/12 | yes |
| `loop_two_exits` | 452 | no | 8/8 | 12/12 | yes |
| `loop_two_exits` | 706 | no | 8/8 | 12/12 | yes |
| `loop_two_exits` | 708 | no | 8/8 | 12/12 | yes |
| `loop_two_exits` | 960 | no | 7/7 | 9/9 | yes |
| `loop_two_exits` | 1218 | no | 8/8 | 12/12 | yes |
| `loop_two_exits` | 1220 | no | 8/8 | 12/12 | yes |
| `loop_two_exits` | 454 | no | 16/16 | 32/32 | yes |
| `loop_two_exits` | 710 | no | 16/16 | 32/32 | yes |
| `loop_two_exits` | 962 | no | 14/14 | 25/25 | yes |
| `loop_two_exits` | 964 | no | 14/14 | 25/25 | yes |
| `loop_two_exits` | 1222 | no | 16/16 | 32/32 | yes |
| `loop_two_exits` | 1476 | no | 14/14 | 25/25 | yes |
| `loop_two_exits` | 1730 | no | 14/14 | 25/25 | yes |
| `loop_two_exits` | 966 | no | 28/28 | 64/64 | yes |
| `loop_two_exits` | 1478 | no | 28/28 | 64/64 | yes |
| `loop_two_exits` | 1734 | no | 28/28 | 64/64 | yes |
| `loop_two_exits` | 1991 | yes | 52/52 | 132/127 | **no** |

Crossing does not exhibit this obstruction: its maximal intervals have `24` elements and `48` covers on both sides. The loop maximal core is the first discriminator in the requested pair.

## Source integrity

- `data/op-invariance/full_hull_rank_forgetting_divergence.json`: `0a2db2a30696bc6572cdc07ae048600265aaecbe46f3aa8d8c7837c1bf8e6e40`
- `data/op-invariance/active_defect_corner_exchange_probe.json`: `b42150396d3568e56745a113eb36a9c8794205c5d196383464e5aa05a16c8f37`
