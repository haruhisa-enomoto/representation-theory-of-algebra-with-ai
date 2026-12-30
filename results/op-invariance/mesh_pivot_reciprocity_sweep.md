# Mesh principal-pivot reciprocity sweep

Script: `experiments/op-invariance/mesh_pivot_reciprocity_sweep.py`
Command: `uv run python experiments/op-invariance/mesh_pivot_reciprocity_sweep.py`
Date: 2026-07-16T11:53:31+09:00
Conventions: synthetic loop-free translation quivers by forward knitting (generator and axiom proxies copied from ladder_profile_translation_quivers.py); mesh matrix K has columns [y]+[tau y]-[middle] and [p]-[rad p]; H = K^{-1} when |det K| = 1; Q_num/S_num as in claim 93 with exact rational linear algebra, exhaustive over all subsets; real AR anchors via QPA over GF(2); reciprocity = equality of the two size generating functions

Specimens: 440 knitted (+3 real anchors); K-not-unimodular skipped: 0

| all axioms | Hom-like H | reciprocity | count |
|---|---|---|---:|
| False | False | True | 4 |
| False | True | False | 7 |
| False | True | True | 74 |
| True | False | False | 6 |
| True | False | True | 76 |
| True | True | False | 12 |
| True | True | True | 261 |

- anchor A3_fork: reciprocity=True hom_like=True
- anchor comm_square: reciprocity=True hom_like=True
- anchor A3_rad2: reciprocity=True hom_like=True

Recorded failures: 25 (full data in JSON)
