# Peck / Rank Baseline Analysis

This report checks exact rank-polynomial properties, exact Sperner width, and the normalized matching property for computed quotient-closed lattices.

Normalized matching is used as a positive certificate: if rank symmetry, rank unimodality, exact Sperner width, and normalized matching all hold, then the poset is certified Peck. If normalized matching fails, this script reports that Peck is not certified; it does not by itself prove non-Peck.

## Summary

| input | case | relation case | indecs | closed sets | symmetric | unimodal | log-concave | width=max rank | normal | Peck status |
|---|---|---|---:|---:|---|---|---|---|---|---|
| data/string_7_6_rank_beta_delta.json | string_7_6_rank | beta_delta | 11 | 96 | True | True | True | 15=15 | False | `rank_ok_but_strong_sperner_not_certified` |
| data/string_7_6_rank_delta_beta.json | string_7_6_rank | delta_beta | 12 | 120 | True | True | True | 18=18 | False | `rank_ok_but_strong_sperner_not_certified` |
| data/string_7_6_rank_both.json | string_7_6_rank | both | 8 | 48 | True | True | True | 10=10 | True | `peck_certified_by_normalized_matching` |
| data/gentle_6_4_verify.json | gentle_6_4 | both | 14 | 400 | True | True | True | 60=60 | True | `peck_certified_by_normalized_matching` |

## Normality Details

### data/string_7_6_rank_beta_delta.json

- rank 6->7: max violation 2
- rank 8->9: max violation 4
### data/string_7_6_rank_delta_beta.json

- rank 4->5: max violation 1
- rank 5->6: max violation 3
### data/string_7_6_rank_both.json

No normalized-matching failures.
### data/gentle_6_4_verify.json

No normalized-matching failures.
