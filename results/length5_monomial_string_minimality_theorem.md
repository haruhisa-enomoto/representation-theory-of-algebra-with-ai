# Length-5 Monomial String Minimality Theorem

Date: 2026-05-26
Time: 18:11 JST

## Statement

In the connected monomial string/no-band class with monomial path relations of length at most `5`, the bowtie rank-symmetry failures are minimal non-Peck examples.

More precisely, under the project conventions and within this class:

- no non-Peck quotient-closed trace-top lattice occurs with fewer than `11` indecomposables;
- at `11` indecomposables, the only non-Peck cases found are the bowtie relabelings;
- the minimal non-Peck rank polynomial is `[1,3,7,13,18,22,21,18,12,7,3,1]`;
- the minimal non-Peck closed-set count is `126`.

## Reduction

The lower-bound reduction is unchanged from the length-3 and length-4 closures. Simples and length-one arrow string modules give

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
| `v4a7` | `data/minimal_monomial_counterexample_search_long_l5_v4a7_m11.json` | 18545 | 87 | 2 | no non-Peck below 11 |
| `v5a6` | `data/minimal_monomial_counterexample_search_long_l5_v5a6_m11.json` | 56217 | 109 | 2 | no non-Peck below 11 |
| `v6a5` | `data/minimal_monomial_counterexample_search_long_l5_v6a5_m11.json` | 7915 | 110 | 2 | no non-Peck below 11 |

Compared with the relation-length-4 final endpoint, relation length `5` adds `5` QPA-successful cap-11 rows; all are Peck. These new rows are the expected length-5 one-loop and two-arrow nilpotent cases, with rank polynomials

```text
[1,1,1,1,1,1]
[1,2,3,4,5,6,6,5,4,3,2,1]
[1,2,3,4,5,6,5,4,3,2,1]
```

The final `v6a5` endpoint adds one QPA-successful row beyond `v5a6`, and it is Peck:

```text
rank polynomial [1,6,20,45,75,96,96,75,45,20,6,1].
```

## Component A Check

After adding the length-5 final endpoint, `scripts/python/component_a_realization_scan.py` still finds no full-algebra candidate whose whole quotient-closed trace-top lattice has the bowtie Component A rank polynomial `[1,2,3,5,4,3,2,1]`.

## Limitation

This closes the class with monomial path relations of length at most `5`. It does not close broader representation-finite string/monomial algebras with longer monomial relations or non-monomial string/gentle relations.
