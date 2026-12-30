# Exact Strong Sperner Check For Normality-Failure Cases

This Sage check resolves the two current normality-failure cases using Greene-Kleitman theory.

For a finite poset, Sage's `greene_shape()` gives the Greene-Kleitman partition. Its conjugate gives the increments of the maximum size of a union of `k` antichains. Thus the table below computes the maximum `k`-family size exactly and compares it with the sum of the `k` largest rank sizes.

The poset is Peck iff it is rank-symmetric, rank-unimodal, and strongly Sperner.

## Summary

| input | relation case | closed sets | rank symmetric | rank unimodal | strong Sperner | Peck | seconds |
|---|---|---:|---|---|---|---|---:|
| data/string_7_6_rank_beta_delta.json | beta_delta | 96 | True | True | True | True | 0.213 |
| data/string_7_6_rank_delta_beta.json | delta_beta | 120 | True | True | True | True | 0.415 |

## k-Family Maxima

### data/string_7_6_rank_beta_delta.json

| k | sum of k largest ranks | max k-family size | match |
|---:|---:|---:|---|
| 1 | 15 | 15 | True |
| 2 | 30 | 30 | True |
| 3 | 43 | 43 | True |
| 4 | 56 | 56 | True |
| 5 | 66 | 66 | True |
| 6 | 76 | 76 | True |
| 7 | 82 | 82 | True |
| 8 | 88 | 88 | True |
| 9 | 91 | 91 | True |
| 10 | 94 | 94 | True |
| 11 | 95 | 95 | True |
| 12 | 96 | 96 | True |
### data/string_7_6_rank_delta_beta.json

| k | sum of k largest ranks | max k-family size | match |
|---:|---:|---:|---|
| 1 | 18 | 18 | True |
| 2 | 35 | 35 | True |
| 3 | 52 | 52 | True |
| 4 | 66 | 66 | True |
| 5 | 80 | 80 | True |
| 6 | 90 | 90 | True |
| 7 | 100 | 100 | True |
| 8 | 106 | 106 | True |
| 9 | 112 | 112 | True |
| 10 | 115 | 115 | True |
| 11 | 118 | 118 | True |
| 12 | 119 | 119 | True |
| 13 | 120 | 120 | True |
