# Artinian bridge duality turns the two tails into one Ext bifurcation

Date: 2026-08-08T12:55:03+09:00
Agent: codex
Type: proof and finite-dimensional realization reduction

## Statement

Assume the bounded one-loop setup of claims 6 and 16.  Thus `A` is a
finite-dimensional split basic algebra, `p` is the marked primitive
idempotent, and

```text
f=1-p,             Gamma=fAf,
U=pAf,             V=fAp.
```

Let `X` be the final corner tail from claim 6 and let
`M=f rad(Aa^j/Aa^(j+1))` be the terminal loop-power quotient from claim 16.
Put

```text
T=D(U)=Hom_k(pAf,k),
```

viewed as a finite left `Gamma`-module.  Then

```text
Ext_Gamma^i(X,T)=0                         for every i>0,       (1)
Ext_Gamma^i(M,T)!=0                        for infinitely many i>0.  (2)
```

Moreover

```text
D(Af) ~= D(Gamma) direct-sum T                         (3)
```

as left `Gamma`-modules.  Since `D(Gamma)` is injective, (1)--(2) are
equivalently the same assertions with `D(Af)` in place of `T`.

Thus ambient Artinianity converts the Tor-orthogonal final submodule and
the Tor-infinite loop-annihilator quotient into opposite Ext behaviours
against one and the same finite module.  Both `X` and `M` are selected from
the incoming bridge `V`: `X`, up to a projective summand, embeds in a finite
sum of copies of `V`, while

```text
M ~= V/(fAa+fL_j).
```

## Proof

For every finite right `Gamma`-module `Y` and finite left `Gamma`-module
`Z`, finite-dimensional tensor--Hom duality gives

```text
D Tor_i^Gamma(Y,Z) ~= Ext_Gamma^i(Z,DY).               (4)
```

Indeed, take a resolution of `Z` by finitely generated projective left
`Gamma`-modules.  Degreewise tensor--Hom adjunction identifies the dual of
`Y tensor_Gamma P_bullet` with `Hom_Gamma(P_bullet,DY)`, and `D` is exact
over the field.

Claim 6 gives

```text
Tor_i^Gamma(U,X)=0                    for every i>0.
```

Apply (4) with `(Y,Z)=(U,X)` to obtain (1).  Claim 16 gives

```text
Tor_i^Gamma(U,M)!=0
```

for infinitely many positive `i`; (4) gives (2).

Finally the right `Gamma`-module `Af` decomposes by the left idempotents:

```text
Af=fAf direct-sum pAf=Gamma direct-sum U.
```

Dualizing proves (3).  Positive Ext into `D(Gamma)` vanishes because it is
the injective cogenerator of finite left `Gamma`-modules, which proves the
last assertion.

## What finite-dimensionality contributes

Claims 18--20 showed that the perfect Pagoda complex, its balancing
homotopy, the full derived coring, and periodic cyclic homology do not see
the missing Artinian realization condition.  The present package does:
when `A` is finite-dimensional, both `U` and `T=D(U)` are objects of the
finite module categories of the Artinian corner `Gamma`.  Booth's Pagoda
NCCR has an infinite-dimensional complementary corner, so its `k`-dual
bridge is not a finite corner module and does not give this finite
Ext-orthogonality packet.

This is not yet a contradiction.  For arbitrary Artin algebras,
Ext-orthogonality to a fixed finite module is not closed under passing
between a submodule and a quotient of copies of another module.  Nor does
`T` have a known finite injective dimension here: by (3), that would require
finite projective dimension of the outgoing bridge `U`, whereas (2) already
forces `pd_(Gamma^op)(U)=infinity`.

The remaining theorem is now a differential-level rigidity statement for
the *same* finite bridge triple `(U,V,T)`: the finite syzygy prefix must be
used to show that the infinitely many groups in (2) cannot all disappear
on the particular submodule `X` in (1).  Generic Tor-persistence or
cotilting arguments do not provide this, because their required finite-
dimension hypothesis on `U` or `T` is explicitly false.

## Canonical implications

- The Artinian realization problem has a finite dual formulation over
  `Gamma`: one test module `T=D(pAf)` sees the terminal quotient in
  infinitely many degrees and the final tail in none.
- This dual packet is genuinely stronger than the dg quotient/coring data
  realized by the infinite-dimensional Pagoda NCCR.
- A continuation must transport Ext through the actual finite prefix; a
  general orthogonality, cotilting, or additive-invariant argument cannot
  close the gap.
