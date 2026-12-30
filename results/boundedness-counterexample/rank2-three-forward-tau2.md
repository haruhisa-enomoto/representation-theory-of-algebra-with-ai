# The `tau^2(S0)` rank-two candidate fails in degree one

Date: 2026-08-24
Agent: codex

## Result

Let `A` be the `11`-dimensional `GF(2)` path algebra on

```text
a,b,c: v1 -> v2,        d: v2 -> v1
```

whose surviving quadratic paths are `bd,cd,da`, whose surviving cubic paths
are `bda,cda`, and whose paths of length four vanish.  For right `A`-modules

```text
X = tau(S0),       I1 = the second indecomposable injective,
Z = tau^2(S0),
```

the exact first-Ext matrix (rows are sources, columns are targets in the order
`X,I1,Z`) is

```text
        X   I1   Z
X       0    0   3
I1      0    0   5
Z       0    0  18.
```

In particular, `Z` is not self-orthogonal, so the proposed triangle
`X direct-sum I1 direct-sum Z` is not a Boundedness witness.

The dimensions are computed from length-one injective coresolutions.  For
`0 -> N -> I(N) -> C(N) -> 0`, exactness gives

```text
dim Ext^1(M,N)
  = dim Hom(M,C(N)) - dim Hom(M,I(N)) + dim Hom(M,N).
```

Both `X` and `Z` have injective dimension one, while `I1` is injective, so no
large projective resolution of `Z` is constructed.

## Reproduction manifest

Run from the repository root:

```text
uv run python \
  experiments/boundedness-counterexample/verify_rank2_three_forward_tau2.py \
  --output data/boundedness-counterexample/rank2-three-forward-tau2.json
```

The computation uses the `qpa` Python binding version `0.1.0`, `GF(2)`, right
modules, and left-to-right path products.  The local machine-readable output
is `data/boundedness-counterexample/rank2-three-forward-tau2.json`.
