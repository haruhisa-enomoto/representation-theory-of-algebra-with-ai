# Ordered E1 foreign-flux boundary audit

- Date: 2026-07-13
- Script: `experiments/op-invariance/e1_foreign_flux_boundary.py`
- Data: `data/op-invariance/e1_foreign_flux_boundary.json`
- Command: `bash tools/uv-run python experiments/op-invariance/e1_foreign_flux_boundary.py`

Conventions: right-module AR orientation; valuation one; decorated arrow occurrences retained under folds; E=-M2-M3+M5+M6; crossing means min occurrence <= L-4 and max occurrence >= 2.

Across 18 fixed AR meshes, all 76 foreign ordered
rows attached to 27 chain sigma-orbits of length at least five
satisfy

```text
E_Q(O,C) = E_S(O,C) = # crossing decorated C-components.
```

There are 48 nonzero foreign rows and zero mismatches.  This is
a handedness/fold control, not the proof of the universal statement.
The complete Q/S ordered matrices also agree in every hook sector, including
all short-chain and cyclic rows.  The controls include both certified hostile
AR meshes `general_m4_00018` and `general_m4_00197`.

The sharp eight-vertex boundary satisfies the full translation-incidence
axiom but has a sectional triangle `6 -> 3 -> 2 -> 6`.  At the chain wall,
the foreign exit `2 -> 6` is suppressed by the different-orbit return
`6 -> 3`, and

```text
E_Q(O,C)=0,   E_S(O,C)=1.
```

It is not an AR quiver: the projective cycle `5 -> 4 -> 7 -> 5` makes the
three strict radical defects sum to `0 >= 3`.
