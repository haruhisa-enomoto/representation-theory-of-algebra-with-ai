# The final tail survives the relative bridge-stable quotient

Date: 2026-08-10T07:10:45+09:00
Agent: codex
Type: exact Morita-context form of stable tail nonvanishing

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
put

```text
f=1-p,       Gamma=fAf,
U=pAf,       V=fAp,
F(-)=- tensor_Gamma fA.                                (1)
```

For finite right `Gamma`-modules `X,Y`, define `C_p(X,Y)` to be the span of
the contraction maps

```text
c_(a,tau):X -> Y,
a in Hom_Gamma(X,U),       tau=sum_j y_j tensor v_j in Y tensor_Gamma V,
c_(a,tau)(x)=sum_j y_j(v_j a(x)).                     (2)
```

Here `v_j a(x)` belongs to `fApAf subset Gamma`. Let `P_Gamma(X,Y)` be the
subspace of maps factoring through a finite projective `Gamma`-module. Then
restriction to the `f`-corner induces a natural isomorphism

```text
stableHom_A(FX,FY)
   ~= Hom_Gamma(X,Y)/(P_Gamma(X,Y)+C_p(X,Y)).          (3)
```

In claim 61's bounded dual-numbers setup, put

```text
X=Omega_A^(M+1)(S_p)f,
Y=Omega_A^M(pAfA)f.                                   (4)
```

Both ambient tails are ordinarily induced from `X,Y`. The canonical tail
comparison therefore corresponds to a corner map

```text
gamma:X -> Y.                                         (5)
```

Claim 64 and (3) imply

```text
gamma notin P_Gamma(X,Y)+C_p(X,Y).                    (6)
```

Thus the final comparison survives not only ordinary `Gamma`-projective
factorizations but also every finite sum of contractions through the two
opposite bridge modules. This is characteristic-free.

## Full faithfulness of ordinary induction on induced modules

For every right `Gamma`-module `Z`,

```text
(FZ)f=(Z tensor_Gamma fA)f
      ~=Z tensor_Gamma fAf
      ~=Z.                                             (7)
```

Tensor--Hom adjunction and (7) give

```text
Hom_A(FX,FY)~=Hom_Gamma(X,Y).                         (8)
```

Under (8), factorization through a projective supported at a complementary
vertex is exactly factorization through the corresponding projective
`Gamma`-module. Their span is `P_Gamma(X,Y)`.

## Factorization through the marked projective

The remaining indecomposable projective is `pA`. Adjunction gives

```text
Hom_A(FX,pA)~=Hom_Gamma(X,Hom_A(fA,pA))
             ~=Hom_Gamma(X,pAf)=Hom_Gamma(X,U),       (9)
```

while evaluation at `p` gives

```text
Hom_A(pA,FY)~=(FY)p
             ~=Y tensor_Gamma fAp=Y tensor_Gamma V.  (10)
```

Let `a` and `tau=sum_j y_j tensor v_j` represent the two legs. The first
map sends `x tensor f` to `a(x) in pAf`; the second sends `p` to `tau`.
Their composite restricts at the `f`-corner to

```text
x |-> sum_j y_j(v_j a(x)),                            (11)
```

which is exactly (2). Conversely, (2) is induced by these two ambient maps.
Finite direct sums of `pA` give precisely the span `C_p(X,Y)`.

Every finite projective right `A`-module lies in
`add(pA direct-sum fA)`. Quotienting (8) by the two factorization spaces
therefore proves (3).

## Application to the exact final tails

After the final marked degrees, the minimal projective resolutions of

```text
Omega_A^(M+1)(S_p),       Omega_A^M(pAfA)
```

use only summands of `fA`. Restriction gives projective `Gamma`-resolutions,
and tensoring them back with `fA` recovers the original exact complexes.
Consequently the induction counits identify these modules with `FX` and
`FY` for (4).

Under these identifications, claim 61's tail map is `F(gamma)`. Claim 64
says that `F(gamma)` cannot factor through an `A`-projective under bounded
self-Ext. Formula (3) is exactly the assertion (6).

The quotient in (3) is the correct corner target. Ordinary
`stableHom_Gamma(X,Y)` is too coarse in the wrong direction: a nonprojective
factorization through `U=pAf` can still become a projective factorization
through `pA` after induction, but only when its second leg belongs to the
finite contraction image supplied by `Y tensor_Gamma V`.

Thus a closing argument cannot merely prove that (5) is nonzero or
nonprojective over `Gamma`. It must use its self-extension ancestry to put
it inside the explicit bridge-contraction subspace (2), contradicting (6),
or else use (6) to force a new marked summand.

The left-module version follows by passing to `A^op`.

## Canonical implications

- Stable maps between modules induced from an idempotent corner are computed
  by the exact quotient (3).
- Ambient marked-projective factorizations become explicit contractions
  through `pAf` and `fAp`.
- The bounded dual-numbers final comparison survives this full relative
  bridge-stable quotient.
