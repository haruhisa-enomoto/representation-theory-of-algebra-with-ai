# Rank-four degree-zero cap certificate

## Result

The verifier certifies the one-variable endpoint-cross cap gaps for the
constant orientation word, equivalently the minimal phase family
`(1,1,...,1)`.  For each endpoint type `(1,1)`, `(1,2)`, `(2,2)` and each
parity of the phase count `h`, the gap is an exact degree-six Newton
polynomial in `(h-5)/2` or `(h-6)/2`.

All `42` displayed Newton coefficients are strictly positive.  The smallest
is `1450`.  Exact evaluations at five further points verify each interpolated
degree-six identity.

## Reproduction

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_degree_zero_cap.py
```

Expected output:
`rank_four_degree_zero_cap_v1.json`.

## Scope

The certificate covers all constant orientation words of length at least
five.  Lengths three and four lie in Claim 75's bounded-phase theorem.  Claim
80's degree-one deletion inequality reduces every minimal parity word to this
family or to that bounded-phase scope.
