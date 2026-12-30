# Elementary projective cuts retain more information than maximal cuts

Date: 2026-10-26T04:31:49+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Work over an algebraically closed field. The first result works on either
module side; use one side consistently. The explicit example uses right
modules and paths in traversal order.

The generic-cut theorem from Claim 159 can be tested using only
indecomposable projective kernels. This retains information lost by
keeping just maximum-dimensional projective cuts and a positive Euler
bound. The existing Omega_3 family satisfies both of those weaker
conditions but fails the elementary-cut test. No conjecture changes status.

## 1. An elementary criterion for generic injective presentations

For a fixed finite-dimensional algebra A, the following conditions are
equivalent.

1. For any projectives Q_1,Q_0 with Q_1 embedding in Q_0, a generic
   injection Q_1 -> Q_0 has tau-rigid cokernel.
2. For any tau-rigid M with pd M<=1 and any projective P embedding in
   M, a generic injection P -> M has tau-rigid cokernel.
3. The assertion of condition 2 holds when P is indecomposable.

Here generic means on a nonempty open subset of the monomorphism locus
in the indicated Hom space. Each cokernel has projective dimension at
most one, where rigidity is equivalent to tau-rigidity and is open.
E-finiteness implies all three conditions by Claim 35. An equivalence
with E-finiteness on arbitrary presentation classes is not asserted.

Condition 2 immediately implies 3, and condition 2 implies 1 by taking
M=Q_0. The proof of Claim 159 gives 1 implies 2 without using any
further E-finiteness input. Explicitly, for an initial quotient C and
a projective resolution Q_1 --f--> Q_0 -> C, write

```text
M = coker[(u,f):Q_1 -> P direct-sum Q_0].
```

Vary f through injective maps while fixing u. Rigidity of M makes the
middle module isomorphic to M on a nonempty open subset containing f.
Condition 1 makes the quotient rigid on a dense open subset. Intersect
these sets, and then use openness in Hom(P,M), as in the
[generic-cut proof](2026-10-26-033642-generic-projective-cuts-and-finite-quotient-summands.md#1-a-generic-projective-cut-of-a-tau-rigid-module-is-tau-rigid).

It remains to prove 3 implies 1. Decompose Q_1 into indecomposable
projectives and remove them one at a time. At a given stage let M be
the current rigid quotient, and suppose the remaining projective
P direct-sum R embeds in M. The set of injections P -> M which extend
to injections P direct-sum R -> M is nonempty and open. Indeed, it is
the image of the nonempty open monomorphism locus in

```text
Hom(P direct-sum R,M)=Hom(P,M) direct-sum Hom(R,M)
```

under the projection onto Hom(P,M); this projection is an open map.
Condition 3 gives a nonempty open set of injections P -> M with rigid
cokernel. The two open sets meet. For a choice in their intersection,
the new cokernel is rigid and still contains R.

Start at the projective module Q_0 and repeat. The composite quotient
of Q_0 has projective kernel isomorphic to Q_1: its kernel has a
filtration with the prescribed projective factors, and each such
extension splits. This constructs one injection Q_1 -> Q_0 with rigid
cokernel. Openness and irreducibility of the monomorphism locus make
rigidity generic, proving condition 1.

Thus an attempted E-finite counterexample must pass every single-projective
cut, not merely its final maximal cuts. The criterion by itself does not
bound the multiplicities in those final quotients.

## 2. The positive-Euler example also has fixed maximal-cut quotients

Take the seven-dimensional algebra Omega_3 of Claims 37--38:

```text
1 --mu--> 2,     loops alpha,beta at 2,
alpha^2=alpha beta=beta alpha=beta^2=0.
```

Put R=k[alpha,beta]/(alpha,beta)^2. The projectives are
P_1=(k -> R), with 1 mapped to 1, and P_2=(0 -> R), of total
dimensions four and three. For r>=1, in R^r write

```text
H_r=span(e_1,...,e_r),
S_r=span(alpha e_i+beta e_(i+1):1<=i<r),
T_r=(H_r direct-sum S_r -> R^r),
```

with the inclusion as arrow. The
[existing construction](2026-09-05-113455-positive-euler-minimum-and-quadratic-translates.md#faithful-tau-rigid-modules-with-quadratic-endomorphism-dimension)
proves that T_r is faithful, indecomposable and tau-rigid, with pd<=1,
dimension 5r-1 and endomorphism dimension r^2-r+1. Its associated bricks
are faithful, rigid and open. The same note proves the positive Euler
bound chi(X,X)>=(dim X)^2/28 for every module X of projective dimension
at most one, and minimal brick-infinitude under proper quotients.

The free generators e_i give an injection P_1^r -> T_r with quotient
S_1^(r-1). It is a maximum-dimensional projective submodule. Indeed,
if P_1^a direct-sum P_2^b embeds in T_r, its middle dimension gives
a+b<=r, and hence 4a+3b<=4r. The displayed submodule has dimension
4r and attains the bound. The quotient S_1^(r-1) is tau-rigid.

Therefore a positive quadratic Euler bound, fixed maximal-projective-cut
quotient types, faithful open associated bricks, and even minimality
under proper quotients do not suffice to bound the T_r or their bricks.
Omega_3 has infinitely many unfaithful bricks and is E-infinite. It
does not meet the global hypotheses of a minimal U counterexample.

## 3. Removing one projective exposes the missing family

Already T_2 distinguishes elementary from maximal cuts. Its source
space has basis e_1,e_2,s, with s=alpha e_1+beta e_2, and its middle
space is R^2. For lambda in k, the vector e_1-lambda e_2 generates
a submodule P_1. In the quotient identify e_2 with the free generator
of R. Then e_1=lambda e_2 and the quotient is

```text
C_lambda=(k^2 -> R),      arrow image span(1,lambda alpha+beta).
```

Write l_lambda=lambda alpha+beta. An R-endomorphism of R is
multiplication by c+h, with h in rad R. It preserves the displayed
arrow image precisely when h is a multiple of l_lambda. Thus

```text
End_A(C_lambda)=k[epsilon]/(epsilon^2),
epsilon acts by multiplication by l_lambda.
```

The cut gives g(C_lambda)=(2,-1) and pd C_lambda<=1. The Cartan
quadratic form is q(x,y)=x^2+3xy+3y^2, so chi(C_lambda,C_lambda)=1.
Its endomorphism dimension is two, whence dim Ext^1(C_lambda,C_lambda)=1.
These quotients are not tau-rigid.

This failure is generic among injections P_1 -> T_2. Such a map is
determined by a source vector a e_1+b e_2+c s. It is monic exactly
when (a,b) is nonzero: its middle generator then has a nonzero free
component. On the dense chart a!=0, scale a=1 and put lambda=-b.
After taking the quotient, its source image is again
span(1,lambda alpha+beta); the coefficient c only changes the choice
of free generator and of source basis. For example the relation

```text
(1+c alpha)e_1+(-lambda+c beta)e_2=0
```

gives e_1=(lambda-c beta-c lambda alpha)e_2 and
s=(lambda alpha+beta)e_2. The quotient therefore is C_lambda.
All injections on this dense chart have nonrigid cokernel.

There is an explicit semibrick behind this failure. The image of
epsilon on C_lambda has dimension vector (1,1). Its quotient is

```text
D_lambda=(k -> R/k l_lambda),      1 mapped to the class of 1.
```

This is a brick of dimension vector (1,2), with alpha u=v,
beta u=-lambda v, and both loops killing v. A map D_lambda -> D_mu
must send the framed generator u to a scalar multiple of u, and then
commutation with alpha gives the same scalar on v. The beta equation
makes the scalar zero when lambda!=mu. Thus {D_lambda:lambda in k}
is an infinite semibrick. Each member is unfaithful, annihilated by
lambda alpha+beta.

No computation is used: the cut and the family are given by these
symbolic matrices in every characteristic.

## Canonical implications

- Add the elementary criterion to Claim 159. It specifies exactly what
  part of E-finiteness the generic-cut proof uses.
- Strengthen Claim 38 with the fixed maximal quotients and this
  elementary-cut obstruction. Keep Claim 37's positive Euler theorem
  as the separate numerical input.
- In the active route, retain generic rigidity of every elementary
  projective cut. Keeping only the Euler bound and the final finite
  quotient types loses information even on the existing examples.
