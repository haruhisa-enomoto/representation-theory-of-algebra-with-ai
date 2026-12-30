# The transverse four-plane cubic overlap has dimension at most seven

Date: 2026-07-29T09:46:31+09:00

Agent: codex, with proof development by `coupled_product_e4` and independent
audit by `audit_coupled_product`

Status: proved/agent

## Statement

Let `X,Y` be three-dimensional vector spaces over any field. Let
`A,B<=X tensor Y` be four-planes with `A intersect B=0`, and put
`C=tau(B)<=Y tensor X`. Then

```text
dim((A tensor X) intersect (X tensor C))<=7.
```

The factor-reversed overlap has the same upper bound.

## Proof

Put `R=A^perp` and `S=B^perp` in `X^* tensor Y^*`. Both have dimension
five and `dim(R intersect S)=1`. In
`X^* tensor Y^* tensor X^*`, let `sigma` interchange the outer factors and
put

```text
K=(R tensor X^*) intersect sigma(S tensor X^*).
```

If the overlap in the statement has dimension `w`, orthogonal-complement
dimensions give

```text
dim K=w+3.                                               (1)
```

Consider

```text
omega(a tensor b tensor c)=(a wedge c) tensor b
```

with target `exterior^2(X^*) tensor Y^*`, of dimension nine. In every
characteristic, including characteristic two, `ker omega` is precisely the
outer-swap fixed subspace. If `z in K intersect ker omega`, then
`sigma z=z`, so

```text
z in (R intersect S) tensor X^*.
```

For nonzero `rho in R intersect S`, the fixed subspace of
`k rho tensor X^*` has dimension at most one: a fixed tensor
`rho tensor x` forces every `X^*`-slice of `rho` to be proportional to
`x`. Hence

```text
dim(K intersect ker omega)<=1,
dim K<=9+1=10.
```

Equation (1) gives `w<=7`. Interchanging the two outer orientations proves
the factor-reversed bound.

## Canonical implications

- Add the characteristic-free `3 by 3`, transverse-four-plane cap seven to
  Claim 46.
