# Shard orders: exact strong-Sperner verdicts (Greene-Kleitman)

Date: 2026-07-11. Script: `experiments/wide-sperner/shard_strong_sperner.py`.
Command: `uv run python experiments/wide-sperner/shard_strong_sperner.py --groups B3,H3,D4,B4,F4`

```
Conventions: Psi(W) = shard intersection order = core label order of the
right weak order of W, constructed as the kappa order (x <= y and
exk(x) >= exk(y), extended kappa map of Barnard-Todorov-Zhu) per Enomoto
arXiv:2201.00595; elements = all of W; rank(x) = #weak-order lower covers
= |CJR(x)|; Whitney numbers = W-Eulerian numbers. d_k = maximum size of a
union of k antichains (Greene-Kleitman); strongly Sperner iff for all k,
d_k <= sum of the k largest Whitney numbers; with rank symmetry +
unimodality (known) this is Peck. SBD = symmetric Boolean decomposition in
the subposet sense (SBD => SCD => Peck => strongly Sperner).
```

Certificates: per k, an explicit disjoint chain family (re-verified
against the kappa-order bitsets) proves d_k <= m - sum(|C|-k); the k
largest rank levels prove d_k >= the Whitney bound. Stored in the
paired JSON (counts; families reproducible by rerunning).

| group | m | Whitney | strongly Sperner | d_k (k=1..) | bounds |
|---|---|---|---|---|---|
| B3 | 48 | [1, 23, 23, 1] | YES | 23,46,47,48 | 23,46,47,48 |
| H3 | 120 | [1, 59, 59, 1] | YES | 59,118,119,120 | 59,118,119,120 |
| D4 | 192 | [1, 44, 102, 44, 1] | YES | 102,146,190,191,192 | 102,146,190,191,192 |
| B4 | 384 | [1, 76, 230, 76, 1] | YES | 230,306,382,383,384 | 230,306,382,383,384 |
| F4 | 1152 | [1, 236, 678, 236, 1] | YES | 678,914,1150,1151,1152 | 678,914,1150,1151,1152 |

Controls B3/H3/D4/B4/F4 have exactly-verified SBDs (ledger
row 4), so equality d_k = bound is forced there; H4 is the open
target (SBD undecided, no published result).
