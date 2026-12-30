# Length-3 Monomial String Minimality Theorem

Date: 2026-05-26
Time: 14:58 JST

## Statement

In the connected monomial string/no-band class with monomial path relations of length at most `3`, the bowtie rank-symmetry failures are minimal non-Peck examples.

More precisely, under the project conventions and within this class:

- no non-Peck quotient-closed trace-top lattice occurs with fewer than `11` indecomposables;
- at `11` indecomposables, the only non-Peck cases found are the bowtie relabelings;
- the minimal non-Peck rank polynomial is `[1,3,7,13,18,22,21,18,12,7,3,1]`;
- the minimal non-Peck closed-set count is `126`.

## Reduction

For monomial path-relation quotients with relations of length at least `2`, the simple modules and the length-one arrow string modules give

```text
indecomposables >= vertices + arrows.
```

Connectedness gives `arrows >= vertices - 1`. Therefore any connected case with at most `11` indecomposables has

```text
2 * vertices - 1 <= vertices + arrows <= 11,
```

so `vertices <= 6`.

The string local condition gives `arrows <= 2 * vertices`. Combining this with `vertices + arrows <= 11`, the cap-11 endpoint bounds are:

| vertices | maximum arrows to check |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 6 |
| 4 | 7 |
| 5 | 6 |
| 6 | 5 |

Thus the completed endpoint runs through `v4a7`, `v5a6`, and `v6a5` cover every connected cap-11 case in this length-3 monomial string/no-band scope.

## Evidence

| endpoint | data | certified cases | QPA ok | non-Peck | conclusion |
|---|---|---:|---:|---:|---|
| `v4a7` | `data/minimal_monomial_counterexample_search_long_l3_v4a7_m11.json` | 3951 | 74 | 2 | no non-Peck below 11 |
| `v5a6` | `data/minimal_monomial_counterexample_search_long_l3_v5a6_m11.json` | 17748 | 96 | 2 | no non-Peck below 11 |
| `v6a5` | `data/minimal_monomial_counterexample_search_long_l3_v6a5_m11.json` | 3532 | 97 | 2 | no non-Peck below 11 |

The `v5a6` endpoint adds `22` QPA-successful cap-11 rows beyond the 4-vertex endpoint; all are Peck.

The `v6a5` endpoint adds one QPA-successful cap-11 row beyond the 5-vertex endpoint:

```text
rank polynomial [1,6,20,45,75,96,96,75,45,20,6,1],
Peck true.
```

## Limitation

This closes the class with monomial path relations of length at most `3`. It does not close broader representation-finite string/monomial algebras with longer monomial relations or non-monomial string/gentle relations.

