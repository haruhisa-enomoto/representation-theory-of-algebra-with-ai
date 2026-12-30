# Rank-four small-interior-phase cross certificate

## Result

The verifier computes every multivariate Newton coefficient of the endpoint
cross gap when the interior deviation word has one or two phases.  It covers
all parity chambers and endpoint representatives `(1,1)`, `(1,2)`, `(2,2)`.

Every coefficient is nonnegative.  Every chamber constant is positive; the
minimum constants for one interior phase are `51,194,531`, and for two phases
are `289,856,2067`.  Hence all six all-length cross families are strictly
positive.

## Reproduction

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_small_phase_cross.py
```

Expected output:
`rank_four_small_phase_cross_v1.json`.

## Scope

These are the two small-interior cases not covered by the symmetric
three-phase cap comparison.  Reflection supplies endpoint type `(2,1)`.
