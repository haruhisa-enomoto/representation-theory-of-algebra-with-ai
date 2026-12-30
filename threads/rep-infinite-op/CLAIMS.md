# Durable claims: rep-infinite-op

### 1. Cofinite corank-two classification

Status: proved/agent

Statement: For every Artin algebra `A`, without a representation-finiteness
assumption, the cofinite corank-two counts are finite and satisfy
`qbar_2(A)=C(r,2)+beta_Q(A)` and
`sbar_2(A)=C(r,2)+beta_S(A)`, where `r` is the number of simple modules,
`beta_Q` counts adjacent pairs from an indecomposable projective to a
nonprojective, and `beta_S` counts adjacent pairs from a noninjective to an
indecomposable injective.  Equivalently, `beta_Q` is the total number of
distinct basic summands in the radicals of the indecomposable projectives,
and `beta_S` is the corresponding number in the co-socles of the
indecomposable injectives.

Evidence:

- `notes/2026-07-29-234732-corank-two-counterexample.md`

Dependencies: none.

### 2. Representation-infinite corank-two OP counterexample

Status: refuted

Statement: The naive cofinite corank-two OP identity is false, over every
field.  For
`A=k(1 -a-> 2 -b,c-> 3)/(ac)`, the Kronecker quotient shows that `A` is
representation-infinite, while `beta_Q(A)=2`, `beta_S(A)=3`, and hence
`qbar_2(A)=5 != 6=sbar_2(A)`.

Evidence:

- `notes/2026-07-29-234732-corank-two-counterexample.md`
- `../../data/rep-infinite-op/corank_two_counterexample.json`
- `../../experiments/rep-infinite-op/verify_corank_two_counterexample.py`
- `../../results/rep-infinite-op/corank_two_counterexample.md`

Dependencies: `rep-infinite-op:1`.
