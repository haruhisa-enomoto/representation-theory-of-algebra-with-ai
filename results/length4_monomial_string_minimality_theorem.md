# Length-4 Monomial String Minimality Theorem

Date: 2026-05-26
Time: 16:13 JST

## Statement

In the connected monomial string/no-band class with monomial path relations of length at most `4`, the bowtie rank-symmetry failures are minimal non-Peck examples.

More precisely, under the project conventions and within this class:

- no non-Peck quotient-closed trace-top lattice occurs with fewer than `11` indecomposables;
- at `11` indecomposables, the only non-Peck cases found are the bowtie relabelings;
- the minimal non-Peck rank polynomial is `[1,3,7,13,18,22,21,18,12,7,3,1]`;
- the minimal non-Peck closed-set count is `126`.

## Reduction

The lower-bound reduction is unchanged from the length-3 closure. Simples and length-one arrow string modules give

```text
indecomposables >= vertices + arrows.
```

Connectedness gives `arrows >= vertices - 1`, so any connected cap-11 case has `vertices <= 6`. The string local condition gives `arrows <= 2 * vertices`. Combining these bounds, all cap-11 cases are covered by the endpoint runs:

| endpoint | vertices | arrows |
|---|---:|---:|
| `v4a7` | at most 4 | at most 7 |
| `v5a6` | at most 5 | at most 6 |
| `v6a5` | at most 6 | at most 5 |

## Evidence

| endpoint | data | certified cases | QPA ok | non-Peck | conclusion |
|---|---|---:|---:|---:|---|
| `v4a7` | `data/minimal_monomial_counterexample_search_long_l4_v4a7_m11.json` | 10318 | 82 | 2 | no non-Peck below 11 |
| `v5a6` | `data/minimal_monomial_counterexample_search_long_l4_v5a6_m11.json` | 36977 | 104 | 2 | no non-Peck below 11 |
| `v6a5` | `data/minimal_monomial_counterexample_search_long_l4_v6a5_m11.json` | 5786 | 105 | 2 | no non-Peck below 11 |

Compared with the relation-length-3 final endpoint, relation length `4` adds `8` QPA-successful cap-11 rows; all are Peck.

The final `v6a5` endpoint adds one QPA-successful row beyond `v5a6`, and it is Peck:

```text
rank polynomial [1,6,20,45,75,96,96,75,45,20,6,1].
```

## Limitation

This closes the class with monomial path relations of length at most `4`. It does not close broader representation-finite string/monomial algebras with longer monomial relations or non-monomial string/gentle relations.

