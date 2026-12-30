# A first-Ext obstruction for quotients of a one-point projective

Date: 2026-07-22T15:36:07+09:00
Agent: codex
Status: proved/agent

## Statement

Let `A` be a finite-dimensional `k`-algebra and let `B` be a split
one-point extension with new-source indecomposable projective `P` and

```text
rad P = R,
```

where `R` is a right `A`-module supported on the old vertices.  If `L` is an
`A`-submodule of `R` and `N_L=P/L`, then

```text
Ext_B^1(N_L,N_L) = Hom_A(L,R/L)
```

naturally as `k`-vector spaces.

Consequently, suppose `R=M_1 direct-sum ... direct-sum M_r` and
`Hom_A(M_i,M_j)` is nonzero for every `i != j`.  For every nonempty proper
subset `S` of `{1,...,r}`, put

```text
L_S = direct-sum_{i in S} M_i.
```

Then `P/L_S` is not rigid.  If every cross-Hom space has dimension one, then

```text
dim Ext_B^1(P/L_S,P/L_S) = |S|(r-|S|).
```

There is a stronger local consequence.  If `A` is local and `X,Y` are
nonzero finitely generated `A`-modules, project `X` onto the unique simple
module and include that simple into `soc Y`.  Their composite is nonzero, so
`Hom_A(X,Y)` is nonzero.  Hence for every nonzero proper `L<R`,

```text
Ext_B^1(P/L,P/L) = Hom_A(L,R/L) != 0.
```

This closes arbitrary diagonal and graph submodules as well as direct-sum
kernels.

## Proof

Apply `Hom_B(-,N_L)` to

```text
0 -> L -> P -> N_L -> 0.
```

Since `P` is projective,

```text
Ext_B^1(N_L,N_L)
  = coker(Hom_B(P,N_L) -> Hom_B(L,N_L)).
```

Let `e` be the new vertex idempotent.  Because `Le=0`, every `B`-map from
`L` to `N_L` lands in the old-vertex part

```text
N_L(1-e) = R/L.
```

Thus `Hom_B(L,N_L)=Hom_A(L,R/L)`.  On the other hand,
`Hom_B(P,N_L)=N_Le` is one-dimensional.  It is spanned by the quotient map
`P -> N_L`, whose restriction to its kernel `L` is zero.  Hence the map into
`Hom_B(L,N_L)` is zero, proving the isomorphism.

For a direct-sum submodule `L_S`, additivity gives

```text
Hom_A(L_S,R/L_S)
  = direct-sum_{i in S, j not in S} Hom_A(M_i,M_j),
```

which proves both consequences.

## Application to the Schulz one-point attempt

For the two-dimensional quantum-exterior modules with distinct rational
parameters, the map from top to socle gives a nonzero Hom in every ordered
cross direction; for distinct parameters the cross-Hom space is
one-dimensional.  Therefore packaging several parameter-orbit-separated
Schulz modules in `rad P` and taking the natural quotients `P/L_S` can never
remove the bad first self-Ext.  With four parameters, the predicted
dimensions are `3,4,3` for subset sizes `1,2,3`; the QPA probe over `Q` with
quantum parameter two returned exactly these values for all 14 nonempty
proper subsets.

## Canonical implications

The new-source quotient construction over a local base cannot shift the
Schulz module's finite bad Ext degrees past zero: parameter separation
controls the higher tail, but `Ext^1` is forced for every nonzero proper
kernel, not only a direct-sum kernel.  A viable triangular extension must
change the orientation, the module operation, or the nonlocal Hom geometry.
