# Phantom-twisted Boundedness obstructions and the Yamagata width bound

Date: 2026-08-05T04:18:04+09:00
Agent: codex

## Status and conclusion

The deductions below are `proved/agent`.  They close all presently explicit
ways of turning Krah's phantom decomposition into a counterexample to
Enomoto's module Boundedness Conjecture.  The obstruction is stronger than
the earlier failure of the presilting Rank Question: a self-orthogonal stalk
module must correspond to an object with **all** nonzero-degree self-Homs
vanishing, and the phantom construction does not supply such an oversized
object.

The smallest residual categorical target is now very rigid: a nonisomorphic
exceptional pair with the same `K_0` class and radical-square-zero two-cycle
endomorphism algebra.  It would still require a nonperiodic ordinary-module
realization.  No current projection triangle or mutation gives such a pair.

The same audit gives a separate Yamagata reduction: a perfect complex of
standard cohomological width `w` returns under the relevant Serre orbit by
degree `2w+8` whenever its rank and self-Euler characteristic are not both
zero.  Hence a bounded-width growing family must use numerically isotropic
rank-zero inputs; in particular, a growing family of fully rigid inputs must
have unbounded intrinsic amplitude.  General phantom-presilting inputs remain
an escape because their numerical invariants vanish.

## 1. Exact module precursor and Cartan constraint

Under any derived equivalence, a self-orthogonal stalk module becomes a
basic object

```text
U=direct-sum_(a=1)^m U_a,
Hom(U,U[n])=0 for every n!=0.                              (1)
```

Call (1) *fully rigid*.  This is strictly stronger than presilting, which
only asks for positive-degree vanishing.

Let `H=End(U)`.  Since (1) concentrates every pairwise Euler characteristic
in degree zero, the Cartan matrix of `H`, up to transpose, is

```text
C_H=(dim Hom(U_a,U_b))=(chi(U_a,U_b)).                    (2)
```

All `[U_a]` lie in the rank-13 group `K_0(X)`.  Therefore

```text
m>13  => rank(C_H)<=13 => det(C_H)=0.                     (3)
```

A successful Boundedness object must consequently have cyclic, singular
degree-zero Hom geometry.  Any directed brick collection has triangular
Cartan matrix with diagonal one and cannot work.

If two exceptional fully rigid summands `U,V` have the same `K_0` class,
then (2) gives

```text
dim Hom(U,V)=dim Hom(V,U)=1.                              (4)
```

For nonisomorphic objects both compositions must vanish: a nonzero
composition is a nonzero scalar endomorphism of an exceptional object and
makes the maps inverse after rescaling.  Thus their endomorphism algebra is
the radical-square-zero two-cycle.  This is the smallest possible
phantom-invisible count-gain mechanism.

Enomoto's exact Boundedness statement and conventions are in
arXiv:2301.13498v2, source lines 351 and 993--1001.

## 2. Shifted line bundles never exceed rank

**Lemma.**  Let `Y` be a connected integral projective variety and

```text
V=direct-sum_a L_a[s_a]
```

be a basic fully rigid sum of shifted line bundles.  Then its summands admit
an exceptional ordering.  In particular their classes are linearly
independent in `K_0(Y)`.

**Proof.**  If `RHom(L_a,L_b)` is nonzero, full rigidity forces it to be
concentrated in one ordinary Ext degree `p_ab>=0`, and shifting gives

```text
s_b-s_a=p_ab.                                             (5)
```

For two distinct line bundles, both directions cannot be nonzero: the two
versions of (5) force both degrees to be zero, while nonzero sections of a
line bundle and its inverse multiply to a nonzero global function and hence
trivialize the line bundle.

Orient an edge `a->b` for each nonzero `RHom(L_a,L_b)`.  Along a directed
cycle, (5) telescopes to zero, so every nonnegative edge degree is zero.
The product of the corresponding nonzero sections then trivializes every
line-bundle difference, contradicting basicness.  The graph is acyclic, and
a topological ordering is exceptional.  Its Euler matrix is unitriangular,
so its classes are independent.  QED.

On the Krah surface this gives `m<=13`.  It excludes arbitrary shifts and
mixtures of Krah's line bundles with `O(E_i)`, `O(F)`, and `O(2F)`, and it
survives external tensor powers: line bundles on `X^r` remain bounded by
`rank K_0(X^r)=13^r`.

## 3. Projection lifts do not produce a same-class pair

Write the semiorthogonal decomposition and projection triangle as

```text
D^b(coh X)=<P,B>,
b_K -> K -> F_K ->,       b_K in B,       F_K=i^*K in P. (6)
```

Assume `K` is exceptional and `F_K` is a nonnegative brick.  Projection
adjunction gives

```text
RHom(K,F_K)~=RHom(F_K,F_K),                               (7)
```

and the degree-zero map induced by `K->F_K` is the identity.  Applying
`RHom(K,-)` to (6) therefore yields, for every `q>0`,

```text
Ext^(q+1)(K,b_K) ~= Ext^q(F_K,F_K).                       (8)
```

Although `[b_K]=[K]`, equation (8) makes the natural pair incompatible as
soon as `F_K` has positive self-Ext in more than one degree.  For the three
explicit line-bundle types the vectors are

```text
K=O(E_i): (1,254,1735,1482),
K=O(F):   (1,10,216,387,180),
K=O(2F):  (1,55,1296,2322,1080).
```

Thus no relative shift of `K` and `b_K` makes all their Homs degree zero;
`F_K` itself is nonrigid.  Replacing `K` by its projection triangle gains no
summand.  An isolated indecomposable summand of a decomposable `b_K` is not
formally ruled out, but no such decomposition or compatible object is known.

Mattoo's projection construction is at arXiv:2510.26107v1, source lines
224--310; the exact vectors are P21--P22.

## 4. Mutation and ordinary compilers

For an exceptional pair with

```text
RHom(E,K)=V[-d]!=0,       RHom(K,E)=0,
```

let `L=L_EK` be its left mutation.  The evaluation triangle supplies
nonzero maps around the cycle

```text
E -> K[d],       K -> L,       L -> E[1-d].               (9)
```

Their degrees sum to one.  Shifting the three objects only adds telescoping
differences, so the sum stays one; the three maps can never all have degree
zero.  An elementary mutation may replace an input but cannot be retained
beside both inputs to increase a fully rigid count.  Iterated mutation of an
exceptional collection likewise retains length 13; combining unrelated
mutation outputs would have to realize the singular cyclic Cartan mechanism
of (3).

The ordinary KLS fold also cannot compile a fully rigid complex into a
self-orthogonal module.  Every noncontractible fold has

```text
0 -> N_Z -> Q_Z -> N_Z -> 0
```

with `Q_Z` projective, so its stable identity returns in positive Ext and
then periodically.  This applies to every pure finite-period fold.  Simple
tensoring over `C` multiplies both summand count and algebra rank, while a
finite Beilinson/amplitude encoding introduces vertex layers and has no
rank-preserving Ext comparison.  No current ordinary compiler crosses (1)
without destroying the required count.

The fold sequence is in KLS, arXiv:2608.00177v1, `draft6.tex` lines
647--678.

## 5. Why the Krah presilting object is not Enomoto Boundedness

Krah's 13-summand object `S` is only presilting.  It has a concrete negative
self-Hom.  With

```text
F=-19H+6 sum E_i,
```

one has `F^2=1`, `F.K_X=-3`, and hence `chi(O(F))=3`.  Since `H` is nef and
`H.F=-19`, `H^0(O(F))=0`, so `H^2(O(F))!=0`.  The summands `O` and
`O(F)[4]` give

```text
Hom(S,S[-2]) contains Hom(O,O(F)[2])=H^2(O(F))!=0.       (10)
```

Every stalk module has zero negative derived self-Homs.  Thus neither `S`
nor an object containing it can become Enomoto's self-orthogonal module
under a triangle equivalence.  A hypothetical nonzero presilting object in
the phantom could be shifted and adjoined to `S` to exceed rank, but that
would only violate an unnamed raw presilting inequality; it would not fix
(10).

## 6. Yamagata width bound

Let `E` be a perfect complex whose standard cohomology sheaves occupy an
interval of width `w`.  Put

```text
c=chi(E,E),       r=rank(E).
```

Hirzebruch--Riemann--Roch on the ten-point blowup gives, for `k>=1`,

```text
chi(E,E tensor omega_X^(-k))
  = c-r^2*k*(k+1)/2,                                     (11)
```

because `K_X^2=-1`.  All contributing Hom degrees lie in
`[-w,w+2]`.  Assume `(r,c)!=(0,0)`.  Take `k=floor(w/3)+1`; if the integer in
(11) vanishes, replace `k` by `k+1`.  When `r!=0` the quadratic has at most
one positive integral zero, while for `r=0` it is the nonzero constant `c`.
Some degree `d in [-w,w+2]` then contributes to the trivial-extension orbit
at

```text
n=3k+d,       1<=n<=2w+8.                                (12)
```

Thus every bounded-amplitude family with `(rank,chi_self)!=(0,0)` has a
uniform Serre-orbit return bound.  A fully rigid object has
`c=dim End(E)>0`, so a growing Yamagata family made from fully rigid objects
must have unbounded intrinsic amplitude.  More generally, a bounded-width
escape must have `r=c=0`, exactly the numerical profile available to phantom
objects.  It must also verify that the ungraded degree-zero orbit
endomorphism ring is local: unlike the sheaf case of P11, terms with nonzero
orbit exponent can occur in degree zero for a wide complex.  The derived
Yamagata frontier remains open for unbounded-width fully rigid families and
for numerically isotropic phantom-presilting families.

## Canonical implications

- Close shifted line bundles, the natural projection lifts, mutation
  accumulation, tensor powers, and every finite-period fold as Enomoto
  Boundedness routes.
- Do not identify a presilting rank failure with a self-orthogonal module:
  negative self-Homs are a decisive extra obstruction.
- Require singular cyclic Cartan geometry and a nonperiodic ordinary lift in
  any renewed phantom-based Boundedness attack.
- For Yamagata, a fully rigid family must have unbounded amplitude.  Also
  retain the separate bounded-width escape through rank-zero,
  self-Euler-zero phantom-presilting objects.  Test locality of the ungraded
  orbit endomorphism rings before computing dominant dimension.
