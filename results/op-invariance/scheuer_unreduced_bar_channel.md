# Scheuer transport on unreduced bar channels

Recorded: `2026-07-16T10:38:37+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/scheuer_unreduced_bar_channel.py`

Conventions: right modules over GF(2); zero-based QPA indecomposable indices; stable Hom blocks are modulo maps through injectives; bar-domain and component-rank span bounds are computed exactly over Q; displayed interpolation operators are specialized over F_1000003; nonzero modular determinant certifies a nonzero integer determinant; kept-set grading.

| case/core | relative dimension | component-rank + fork upper | lifted bar linear | lifted bar + fork | inverses |
|---|---:|---:|---:|---:|---|
| crossing `7961` | 19 | 16 | 18 | 19 | yes |
| D5_hereditary `519186` | 41 | 40 | 41 | 41 | yes |
| comm_square `1934` | 13 | 12 | 12 | 13 | yes |

## Construction

For a Q state `A`, keep the tensor factors

```text
U(s,p) tensor J_A(p,q) tensor J_x(q,m)
```

instead of multiplying them to `(U J_A J_x)(s,m)`. Dually retain

```text
J_y(n,r) tensor J_B(r,u) tensor V(u,t).
```

A cross block from Q middle `m` to S middle `n` is allowed exactly
when Scheuer's reconstructed hammock boundary map contains `m -> n`.
The script chooses deterministic pivot-column bases of the resulting
state feature spaces and deterministic generic coefficients modulo
`1000003`. Nonzero determinants and explicit two-sided inverses certify
the displayed interpolation ranks.

## Exact discriminator

Collapsing the full component-Hom vector-space categories to the
numbers `h_a(X,Y)` is insufficient. Even allowing an independent
coefficient for every middle and ordinary-vertex pair in the crossed
contraction `h_a(x,t)h_b(s,y)`, the exact sum of column/row span upper
bounds remains below the relative dimension in all three controls,
even after adjoining the all-fork rank-one matrix.

By contrast, Scheuer middle transport on the unmultiplied bar domains
is full on hereditary D5. It is corank one on crossing and the
commutative square, and the already canonical all-fork exterior term
repairs exactly those two blocks. This is the first tested hammock
lift with full filtered capacity on all three directed controls.

## Status boundary

This is not an OP proof and not yet a natural chain pairing. The
pivot-column bases and generic coefficients are interpolation data.
The result proves where the information must be retained: before the
ideal products are multiplied, with Scheuer transport acting on the
middle objects. The next gate is to replace the generic coefficient
matrices by the actual unit/counit connecting maps and prove that the
bar differential and relative exterior correction give filtered
partial inverses under source insertion.
