# Cumulative mandatory-mark activity probe

Date: `2026-07-15T08:34:35+09:00`

Command: `uv run python experiments/op-invariance/cumulative_marked_activity_probe.py`

## Conventions

Finite-dimensional right modules; zero-based indecomposable indices are those of the stored exact AR meshes. A cell is the Boolean interval [B minus sigma_B, B], where B is a full-prefix admissible killed packet and sigma_B is its canonical mandatory plus/minus shell-label packet. The minus side is computed on the opposite translation quiver. Quotient closure and Hom support use the direct-sum-safe positive-part radical recurrence and Iyama ideal-deletion cut rule from the parent verifier.

## Summary

| case | n | admissible | common domain | overlap members + / - | holes + / - | admissible G / D | complement G / D | rank-mixed intersections | direct mark matching | pointwise incidence | component incidence / mark | marked polynomial |
|---|---:|---:|---:|---:|---:|---|---|---:|---:|---|---|---|
| A2 | 3 | 7 | 8 (True) | 0 / 0 | 0 / 0 | True / True | True / True | 0 | 6 / 7 | True | True / True | True |
| A3_fork | 6 | 42 | 64 (True) | 0 / 0 | 0 / 0 | False / False | False / False | 0 | 31 / 42 | True | True / True | True |
| A3_line | 6 | 43 | 64 (True) | 0 / 0 | 0 / 0 | True / False | False / False | 0 | 33 / 43 | True | True / True | True |
| A3_rad2 | 5 | 25 | 32 (True) | 0 / 0 | 0 / 0 | True / False | False / False | 0 | 20 / 25 | True | True / True | True |
| A4_line | 10 | 470 | 1024 (True) | 0 / 0 | 0 / 0 | False / False | False / False | 0 | 339 / 470 | True | True / True | True |
| A4_mixed | 10 | 447 | 1024 (True) | 0 / 0 | 0 / 0 | False / False | False / False | 0 | 313 / 447 | True | True / True | True |
| D4_star | 12 | 1390 | 4096 (True) | 0 / 0 | 0 / 0 | False / False | False / False | 0 | 992 / 1390 | True | True / True | True |
| comm_square | 11 | 829 | 2048 (True) | 0 / 0 | 0 / 0 | False / False | False / False | 0 | 601 / 829 | True | True / True | True |
| crossing | 13 | 2983 | 8192 (True) | 0 / 0 | 0 / 0 | False / False | False / False | 0 | 2160 / 2983 | True | True / True | True |
| kx4 | 4 | 5 | 5 (True) | 0 / 0 | 11 / 11 | True / False | True / False | 0 | 5 / 5 | True | True / True | True |
| kx5 | 5 | 6 | 6 (True) | 0 / 0 | 26 / 26 | True / False | True / False | 0 | 6 / 6 | True | True / True | True |
| lollipop_dual | 7 | 54 | 104 (True) | 0 / 0 | 24 / 24 | False / False | False / False | 0 | 42 / 54 | True | True / True | True |
| loop_two_exits | 11 | 713 | 2044 (True) | 24 / 24 | 4 / 4 | False / False | False / False | 0 | 518 / 713 | True | True / True | True |
| nak2c3 | 6 | 42 | 63 (True) | 5 / 5 | 1 / 1 | True / False | False / False | 0 | 36 / 42 | True | True / True | True |

All fourteen controls have the same plus/minus interval union and no rank-mixed plus/minus cell intersections. The interval families are not always partitions: `nak2c3` and `loop_two_exits` have overlaps. Their pointwise interval-incidence multiplicities still agree, both globally and inside every intersection component. Every component also has the same mark-size histogram on its two shores in this exact scope.

## Three distinct activity assertions

The activity mechanism separates into three claims.

1. On each side, the cells are disjoint and the plus/minus unions are    the same domain. This is the common-domain partition hypothesis;    it fails on `nak2c3` and `loop_two_exits`.
2. Whenever a plus cell and a minus cell intersect, their top packets    have the same cardinality. This rank-purity assertion survives all    fourteen controls, including the two overlap cases.
3. Disjointness in claim 1 can be replaced by pointwise incidence-   multiplicity equality. Under that equality and claim 2, mark    balance inside each intersection component follows formally by    triangular inversion. If the common    top rank is `r` and `a_s` counts cells with `|sigma|=s`, then the    number of domain members of rank `r-d` is

   ```text
   N_d = sum_{sets R of rank r-d} m(R)
       = sum_{s>=d} a_s binomial(s,d).
   ```

   The binomial matrix is unitriangular, so the common component    multiplicity function determines every `a_s`. Thus the two shores    admit a componentwise rank-and-mark preserving matching, although    that matching need not    use intersection edges.

## Incidence multiplicity as a native `q=-1` transform

Let `F_P^+(x)` and `F_P^-(x)` be the deflation- and inflation-closure polynomials of the native factor `U_P=E_P/[P]`. Direct Boolean inversion gives, on either side,

```text
m_epsilon(R) = sum_{P superset R} F_P^epsilon(-1).
```

Thus pointwise interval-incidence equality for every `R` is equivalent, by upper Boolean Mobius inversion, to the individual native relative `q=-1` identities `F_P^+(-1)=F_P^-(-1)` for every prefix `P`. The verifier checks both the upper-zeta formula and these native equalities on all fourteen controls. This is a stronger local mechanism than equality of the two interval unions: it retains overlap multiplicity and exposes exact-category Euler cancellation inside each native factor.

The full-mark slice `sigma_B=B` is empty for nonzero `B` on both sides in all fourteen controls. Hence a bare `tau^-` slide on that slice is only vacuously tested here; no universal nonexistence or transport theorem is asserted.

## The inward-A3 cross-packet component

The component containing the killed-projective packet `{0,1,2}` has five rank-three packets on each shore. Its plus and minus mark histograms are both `{0:1, 1:3, 2:1}`. This is the exact cross-packet compensation missing from the packetwise Nakayama-mark obstruction.

| top packet | plus mark | minus mark |
|---|---|---|
| `[0, 1, 2]` | `[1]` | `[]` |
| `[0, 2, 4]` | `[0, 2]` | `[4]` |
| `[0, 3, 4]` | `[0]` | `[3]` |
| `[2, 4, 5]` | `[2]` | `[5]` |
| `[3, 4, 5]` | `[]` | `[3, 5]` |

## Minimal interval-partition obstruction

For the cyclic Nakayama algebra `1 -a-> 2 -b-> 1` with relations `aba=bab=0`, the plus and minus families both contain the two cells

```text
[ {0,1,2,3}, {0,1,2,3,4} ]
[ {0,1,2,3}, {0,1,2,3,5} ].
```

They overlap at `{0,1,2,3}`. There are five excess interval incidences on each side and one uncovered Boolean-cube member, so the cells are not an activity partition. The aggregate marked polynomial still agrees on the two sides:

| rank | coefficient in t |
|---:|---|
| 0 | `1` |
| 1 | `2` |
| 2 | `3 + 4t` |
| 3 | `4 + 8t` |
| 4 | `3 + 10t` |
| 5 | `2 + 4t` |
| 6 | `1` |

The unique hole `{0,1}` has four empty shell-support edges on each side (`4` plus, `4` minus), i.e. four intrinsic cut obstructions outside the full wall. This makes a cut activity correction plausible, but not as an unsigned external interval: every other Boolean-cube member is already in the internal union, so any nontrivial interval grown upward from the hole overlaps existing cells. A singleton fills the hole but leaves the five double-covered members. The incidence correction is `+1` at the hole and `-1` at each of the five overlaps, of total augmentation `-4`, numerically matching the four cuts. No canonical cut-to-overlap incidence is asserted.

## Exchange and matching obstructions

On the inward hereditary `A3` fork, the common admissible locus contains `{0,2,4}` but none of its one-element deletions. Hence it is not accessible and is not a greedoid or antimatroid. Greedoid augmentation already fails for the larger set `{0,2,4}` and the smaller set `empty`: the only addable elements from `empty` are `[1, 3, 5]`, disjoint from the larger set.

The same locus is not a delta-matroid. For `X=empty`, `Y={0,2,4}`, and `u=0`, symmetric exchange tests exactly the candidates

```text
[0], [0, 2], [0, 4]
```

and none is admissible. The complement family also fails both the greedoid and delta-matroid axioms (full witnesses are in the JSON).

A literal mark-preserving matching along intersection edges is already impossible on hereditary `A2`. In grade `(rank,mark)=(2,0)` there are 2 plus and 2 minus cells but maximum matching size 1; globally the direct mark-preserving matching has size 6 of 7. The nontrivial component is instead an alternating path whose two shores have mark multisets `{0,1}` and `{0,1}`.

## Checks

- `fourteen_controls`: `True`
- `pointwise_admissible_loci_equal`: `True`
- `all_interval_unions_common`: `True`
- `all_pointwise_incidence_multiplicities_equal`: `True`
- `all_incidence_upper_zeta_identities`: `True`
- `all_native_minus_one_values_equal`: `True`
- `primary_five_are_disjoint`: `True`
- `all_intersections_rank_pure`: `True`
- `all_components_mark_balanced`: `True`
- `all_components_incidence_multiplicity_balanced`: `True`
- `all_marked_polynomials_equal`: `True`
- `nak2c3_overlaps`: `True`
- `a3_locus_not_greedoid_or_delta`: `True`
- `a3_complement_not_greedoid_or_delta`: `True`
- `a2_direct_bigraded_matching_deficient`: `True`
- `a3_single_mark_component_balanced`: `True`
- `full_mark_slice_vacuous_on_all_controls`: `True`
- `nak2c3_four_cut_hole`: `True`
