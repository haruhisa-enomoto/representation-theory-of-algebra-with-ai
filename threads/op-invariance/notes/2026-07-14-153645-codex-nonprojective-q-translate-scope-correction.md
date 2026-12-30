Date: 2026-07-14T15:36:45+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry

# Scope correction: the translate of nonprojective Q need not leave P0

## 1. Exact correction

In Section 2 of
`2026-07-14-153533-codex-affine-double-wall-projective-q-closure-and-nonprojective-residual.md`,
withdraw the assertion

```text
tau(Q) outside P0 if Q is nonprojective.
```

Injectivity of `tau` excludes the already occupied values
`A,U,X,Y,Q`, but it does not exclude the internal value `Z`.  Nor would
`tau(Q)=Z` by itself create a forbidden arrow `Z->Q`; the no-arrow
`tau(v)->v` condition does not assert that such an arrow must exist.

Thus the exact status is

```text
Q nonprojective ==> tau(Q) exists;
its value may be Z or may lie outside P0.              (1.1)
```

No claim about that value is needed in the source-family proof.

## 2. Dependency audit

The projective/nonprojective-Q theorem and the residual `5/6` are
unchanged.

When `Q` is nonprojective, the induced arrow list on

```text
P0={A,Q,U,X,Z}
```

has no path from the unique projective `A` to `Q`.  The factor-ladder
rootedness criterion therefore excludes every nonempty good subset
containing `Q`, independently of `tau(Q)`.  Among subsets avoiding `Q`,
the exact chain

```text
empty < A < AU < AUZ
```

and the killing hook `(U,Z,X)` use only

```text
tau(X)=U,       tau(Z)=X.
```

Hence `kappa_Q(P0)=1/6`, the projective-Q two-root closure, and

```text
Omega_npQ=(I_B-s_B)+(I_Z-s_Z)-I_BZ,
kappa(Omega_npQ)=5/6
```

all remain proved exactly as stated.  Future sigma transport at
nonprojective `Q` must retain the additional branch `tau(Q)=Z` rather than
silently treating every translate as exterior.

## Proposed ledger changes

- Consolidate the 15:35 projective/nonprojective-Q theorem through this
  correction.
- Do not record `tau(Q)` as exterior in the nonprojective sector; retain
  `tau(Q)=Z` versus exterior as a decoration of the remaining root-current
  gate.
