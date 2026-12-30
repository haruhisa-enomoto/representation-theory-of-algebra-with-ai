# Poset incidence weak/graded OP hunt

Date: 2026-07-12T08:41:12

Script: `experiments/op-invariance/poset_incidence_op_hunt.py`; exact
command in the JSON scope field. Backend: QPA AR-knitting over GF(2)
via `lib/python/subcat/nonsb_op_test.py` + the Rust profiler.
Data: `poset_incidence_op_hunt_v1.json` (paired).

Scope: connected non-self-dual poset incidence algebras, 4 <= |P| <= 6, one per dual pair, non-hereditary only. Convention: right modules; A^op(kP) = k(P^op),
so self-dual posets are excluded (OP trivial) and one poset per dual
pair is run. Posets with forest Hasse diagrams are excluded (hereditary,
covered by the weak-OP hereditary theorem). Cases whose AR knitting hits
the 60-module cap are reported as capped (likely representation-infinite,
NOT certified) and carry no evidence weight.

- cases run: 43
- completed (rep-finite, exact triple profile check): 23
- knitting-cap skips (likely representation-infinite, NOT certified): 18
- GAP timeouts (undecided — possibly rep-finite but heavy): 2 [poset_n6_01_02_03_04_05_13_14_15_23_24_25, poset_n6_02_03_04_05_12_13_14_15_24_34]
- graded OP mismatches: 0

| case | n_indec | states/side | op_ok | dual_ok | Aut(P) |
|---|---|---|---|---|---|
| poset_n5_01_02_03_04_13_23 | 18 | 1536 | True | True | 2 |
| poset_n5_01_02_03_04_13_14_23 | 19 | 1800 | True | True | 1 |
| poset_n5_01_02_03_04_12_13_14_24_34 | 18 | 1536 | True | True | 2 |
| poset_n6_01_02_03_04_05_13_14_23 | 34 | 48000 | True | True | 1 |
| poset_n6_01_02_03_04_05_13_15_23_24 | 35 | 51120 | True | True | 2 |
| poset_n6_02_03_04_05_12_14_24_34 | 34 | 48000 | True | True | 1 |
| poset_n6_01_02_03_04_05_12_14_24_34 | 28 | 23040 | True | True | 1 |
| poset_n6_04_05_12_13_14_24_34 | 27 | 17280 | True | True | 2 |
| poset_n6_02_04_05_12_13_14_24_34 | 29 | 22320 | True | True | 1 |
| poset_n6_01_02_03_04_05_12_13_14_24_34 | 27 | 17280 | True | True | 2 |
| poset_n6_01_02_03_04_05_15_24_34 | 27 | 17280 | True | True | 2 |
| poset_n6_01_02_03_04_05_14_15_24_34 | 38 | 172800 | True | True | 2 |
| poset_n6_01_02_03_04_05_12_14_15_24_34 | 32 | 40320 | True | True | 1 |
| poset_n6_01_02_03_04_05_13_14_23_24_34 | 26 | 15744 | True | True | 2 |
| poset_n6_01_02_03_04_05_14_15_23_24_34 | 27 | 18720 | True | True | 1 |
| poset_n6_01_02_03_04_05_13_14_15_23_24_34 | 34 | 48000 | True | True | 1 |
| poset_n6_01_02_03_04_05_14_15_25_34 | 30 | 34560 | True | True | 2 |
| poset_n6_01_02_03_04_05_12_14_15_25_34 | 29 | 22320 | True | True | 1 |
| poset_n6_01_02_03_04_05_12_14_15_24_25_34 | 32 | 40320 | True | True | 1 |
| poset_n6_01_02_03_04_05_12_13_14_15_24_25_34 | 34 | 48000 | True | True | 1 |
| poset_n6_01_02_03_04_05_12_13_15_25_35_45 | 32 | 63360 | True | True | 2 |
| poset_n6_01_02_03_04_05_12_13_14_15_23_25_35_45 | 28 | 23040 | True | True | 1 |
| poset_n6_01_02_03_04_05_12_13_14_15_23_24_25_35_45 | 27 | 17280 | True | True | 2 |

Completed cases with |Aut(P)| > 1 are candidates for a future
folded/Galois-form probe (GF(4)/GF(2) descent on the incidence algebra).
