# Long-Relation Minimal Monomial/String Counterexample Search

This search allows monomial path relations up to length `3` and uses the generalized string/no-band certificate.

## Scope

- Vertices: `1` to `1`
- Arrows: `1` to `1`
- Loops allowed: `True`
- Max parallel arrows per ordered vertex pair: `2`
- Connected underlying quiver: `True`
- Max relation length: `3`
- Lower-bound cap `vertices + arrows <= max_modules`: `True`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Arrow multisets emitted before connected/relation filters: `1`
- Lower-bound skipped arrow multisets: `0`
- Unique quiver/relation cases before prefilter: `3`
- String/no-band certified cases scanned by QPA: `2`
- QPA successful cases: `2`
- Non-Peck cases: `0`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `0`
- Minimal non-Peck indecomposable count: `None`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `True`

## Minimal Counterexamples

None found

## Counts By Indecomposable Number

| indecomposables | Peck | non-Peck | unresolved | total |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 1 |
| 3 | 1 | 0 | 0 | 1 |

## All Scanned String/No-Band Cases

| case | v | arrows | relations | indecs | closed | Peck | interest |
|---|---:|---|---|---:|---:|---|---|
| long_m1_00002 | 1 | `a1:1->1` | `a1_a1_a1` | 3 | 4 | True | `peck_by_normalized_matching` |
| long_m1_00003 | 1 | `a1:1->1` | `a1_a1` | 2 | 3 | True | `peck_by_normalized_matching` |
