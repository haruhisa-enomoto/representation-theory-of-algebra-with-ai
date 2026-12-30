# Valid-translation-quiver mesh reciprocity sweep

Script: `experiments/op-invariance/valid_tq_reciprocity_sweep.py`
Command: `uv run python experiments/op-invariance/valid_tq_reciprocity_sweep.py`
Date: 2026-07-16T11:59:33+09:00
Conventions: valid valued translation quivers per [IT2] Definition 1.7 (validator from it_abcd_battery), knitted generator and exact rational Q_num/S_num from mesh_pivot_reciprocity_sweep; H = K^{-1}; strata by full IT A-D and Hom-likeness; reciprocity = equality of the two size generating functions; exhaustive over all subsets

Specimens: 600 (cap 8) + 60 (cap 11), all valid Definition-1.7 translation quivers.

| IT A-D | Hom-like H | reciprocity | count |
|---|---|---|---:|
| False | False | True | 128 |
| False | True | True | 473 |
| True | True | True | 59 |

Reciprocity failures: 0 (data in JSON)
