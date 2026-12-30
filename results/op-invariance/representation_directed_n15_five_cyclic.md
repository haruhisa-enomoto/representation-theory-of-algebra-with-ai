# Representation-directed n=15: five-simple cyclic controls

Date: 2026-07-16T09:44:05+09:00

Command: `bash tools/uv-run python experiments/op-invariance/representation_directed_n15_five_cyclic.py`

Conventions: right modules; paths are written left-to-right; presentations are taken up to graph automorphism and opposite; profiles use kept-set cardinality; quotient closure uses traces from arbitrary direct sums and submodule closure uses joint kernels.

The exact monomial enumeration has `20` five-cycle and `85` pendant-square presentations. Its `1+12` formal fifteen-root outputs are all impossible for a representation-directed algebra: each has an explicit field-independent thin indecomposable of Tits value zero or two.

The genuinely binomial enumeration has one five-cycle and nine pendant-square presentations. Exactly one has fifteen roots:

```text
0 -> 1 <- 2 <- 3 -> 0 <- 4,
(3->0->1)=(3->2->1),    (4->0->1)=0.
```

Its symmetrized Tits matrix has leading principal minors `2,3,4,4,4`, and inverse diagonal `5/4,5/4,1,5/4,1`. The positive-root coordinate bound therefore makes every root thin; the exact root list has fifteen elements. Their total-dimension multiplicities are `5,5,3,2` in dimensions one through four.

For the thin identity models, every Hom equation is a scalar equality or scalar zero condition. The direct-sum-safe trace and joint-kernel calculation is therefore characteristic-independent and gives

`R_Q=R_S=[2]_q [3]_q [4]_q [5]_q (q^5+q^4+q^3+2q^2+q+1)`

with coefficients `[1, 5, 15, 33, 58, 86, 110, 123, 121, 105, 80, 53, 30, 14, 5, 1]`. The nonzero-Hom graph is acyclic. QPA over GF(2) and GF(3) independently recovers the same roots, directedness, and profile.
