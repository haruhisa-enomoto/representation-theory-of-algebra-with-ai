# Nonflat triangular gluing from a right Kasch corner

Date: 2026-09-10T21:40:31+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; independently audited
Scope: finite-dimensional algebras over an arbitrary field; finite RIGHT modules

## 1. Statement and consequence for the proposed construction

For an algebra B and q>=1 put

    G_q(B)=sup{q-ddell_B X : X in mod B}.

Let R be right Kasch: every simple right R-module embeds in R_R.
Let S satisfy G_q(S)<infinity for every q>=1. For ANY finite
R-S bimodule M, the triangular algebra

    Lambda=[[R,M],[0,S]]                                      (1)

satisfies G_q(Lambda)<infinity for every q>=1. There is no flatness
condition on the connecting left R-module M. No condition on its
right projective dimension is used either.

More explicitly, write ell=LL(R), and choose finite nonnegative
integers b_q with G_q(S)<=b_q. Define

    a_1=b_2+2,
    a_(q+1)=ell(a_q+1)+b_(q+2)+1.                              (2)

Then

    G_q(Lambda)<=b_q+ell(a_q+1).                               (3)

These are separate bounds for each q. They are uniform over all
finite modules and all connecting bimodules for the fixed corners.
In particular, a nonflat connection out of a local or self-injective
upper corner cannot by itself produce an infinite-DDLC example
when the lower corner has finite derived levels in every degree.
This strengthens the scope of HI136 without resolving general DDLC.

## 2. Certificate facts and the ordinary submodule step

Use the certificate convention and actual-map proofs of HI136,
Sections 2--3. Writing d_q(X)=q-ddell(X), the facts required are:

    d_(q+1)(Omega X)<=d_q(X),
    d_q(X)<=d_(q+1)(Omega X)+1;
    d_q(B)<=d_q(A)+d_q(C)+1       for 0->A->B->C->0;
    d_q(C)<=d_q(B)+d_(q+1)(A)+2  for 0->A->B->C->0.            (4)

Adding or removing a PROJECTIVE summand does not change d_q.
Finite sums preserve the maximum of certificate upper bounds.
An exact functor preserving projectives preserves all these
certificates. No cancellation of arbitrary nonprojective summands
is needed in this proof.

Here is the extra ordinary-degree fact with its actual maps. For
0->X->Y->Z->0, pull back a projective cover P_Z->Z along Y->Z.
Its pullback E fits 0->X->E->P_Z->0 and hence E=X direct_sum P_Z.
The other projection gives

    0 -> Omega Z -> X direct_sum P_Z -> Y -> 0.

Since Omega Z is a syzygy, d_1(Omega Z)=0. Applying (4) and
projective cancellation proves

    ddell X <= ddell Y+1.                                    (5)

Only degree ONE is asserted in (5). In particular the proof below
does not invoke higher-degree submodule closure.

If all simple right R-modules T obey d_q(jT)<=c, the Loewy
filtration of X_R and exactness of j give

    d_q(jX)<=ell(c+1)-1                                    (6)

for every finite X_R. Each semisimple layer is a finite sum of
the simple types; repeated use of the extension bound gives (6).
This works without a splitness or basicness hypothesis.

## 3. The actual triangular modules and covers

A right Lambda-module is (X,Y,phi), where X_R, Y_S and
phi:X tensor_R M->Y is S-linear. Set

    i(Y)=(0,Y,0),   j(X)=(X,0,0).

Both functors are exact. The functor i preserves projectives;
therefore d_q(iY)<=d_q(Y)<=b_q. The functor j is not claimed
projective-preserving.

For a finite projective P_R set

    F(P)=(P,P tensor_R M,id).

This is projective over Lambda because P is a summand of a finite
free R-module and F(R)=e_R Lambda. This argument does not require
M to be flat. We do not apply F as an exact functor on all R-modules.
There is the actual projective epimorphism

    0 -> i(P tensor_R M) -> F(P) -> jP -> 0.                   (7)

Its upper map is the identity and its lower map is zero. Its
kernel is contained in rad F(P), so it is a projective cover.
By the second estimate of (4),

    d_q(jP)<=b_(q+1)+1.                                     (8)

For every nonprojective simple T_R, right Kasch gives an embedding
T->P into some indecomposable projective P. Indeed, project the
given embedding T->R to an indecomposable projective summand and
choose a nonzero component. The simple T lies in rad P: otherwise
T maps isomorphically onto the simple top of P and splits P, forcing
P=T, contrary to nonprojectivity of T.

Consequently P->P/T is a projective cover. More importantly,

    F(P) -> j(P/T)

with upper map the quotient and lower map zero is an actual
minimal Lambda-projective cover. Its kernel is

    K=(T,P tensor_R M,psi),

where psi:T tensor_R M->P tensor_R M is induced by T->P.
The map psi need not be injective. Its injectivity is neither
asserted nor needed. The entire lower component of F(P) lies in
its radical; together with T subset rad P, this verifies minimality.
Thus K=Omega_Lambda j(P/T) and there is the actual sequence

    0 -> i(P tensor_R M) -> K -> jT -> 0.                    (9)

The first map is identity on the lower component, and the second
is identity on the upper component. These are morphisms of triples
and their exactness is componentwise, regardless of flatness.

Projective simple T is treated directly by (7) with P=T; it does
not require the nonexistent quotient-cover construction P/T.

## 4. Degree induction and uniform bounds

For a nonprojective simple T choose P as in Section 3. The actual
embedding jT->jP, (5), and (8) give

    d_1(jT)<=b_2+2=a_1.

For a projective simple T, (8) gives the smaller bound b_2+1.
Equation (6) therefore bounds d_1(jX) for all finite X_R.

Suppose d_q(jT)<=a_q for every simple T. Equation (6) gives

    d_q(jX)<=c_q:=ell(a_q+1)-1

for all finite right R-modules X. For nonprojective T, the actual
cover in Section 3 and the syzygy estimate yield

    d_(q+1)(K)<=d_q(j(P/T))<=c_q.

Apply the cokernel estimate in (4) to (9), now at degree q+1:

    d_(q+1)(jT)
      <= d_(q+1)(K)+d_(q+2)(i(P tensor_R M))+2
      <= c_q+b_(q+2)+2
       = a_(q+1).

For projective T, (8) gives d_(q+1)(jT)<=b_(q+2)+1, also at most
a_(q+1). This completes the induction for all simple types and
then for all jX by (6).

Finally every E=(X,Y,phi) has the ordinary exact sequence

    0 -> iY -> E -> jX -> 0.                                 (10)

Applying the extension estimate gives

    d_q(E)<=b_q+[ell(a_q+1)-1]+1=b_q+ell(a_q+1),

which is (3). The use of degree q+2 in the induction is explicit.
Ordinary finite ddell(S) alone is not substituted for that premise.

## 5. Concrete nonflat examples and finite iterations

For a directly nonflat example take R=k[u]/(u^2), S=k and M=k
with u acting as zero. Then M is not projective over R: finite
projectives over this local algebra are free, whereas dim M=1.
Its periodic R-resolution shows it even has infinite projective
dimension. Nevertheless (1) has finite derived levels in every
degree. Taking b_q=0 and ell=2 in (2)--(3) gives

    a_q=5*2^(q-1)-3,
    G_q(Lambda)<=5*2^q-4.                                   (11)

These bounds deliberately do not claim the exact levels.

Every finite-dimensional local algebra is right Kasch: its unique
right simple type occurs in the nonzero right socle. More generally,
right Kasch R itself has G_q(R)<=ell^q-1. To see this, all simples
are ordinary syzygies, giving a_1=0; for each nonprojective simple
T subset rad P, T=Omega(P/T). The same degree induction and (6),
now in mod R, give a_(q+1)<=ell(a_q+1)-1. Projective simple types
have every level zero.

Thus any finite upper triangular block algebra whose diagonal
algebras are right Kasch has all positive derived levels finite,
with arbitrary off-diagonal multiplication and connections.
Induct on the number of diagonal blocks, separating the first block
from the remaining upper triangular algebra. The off-diagonal row
is an ordinary bimodule for these two corners, so (1) applies.
This includes ordered local diagonal blocks without any flatness.

## 6. Source boundary and stopping point

The certificate facts (4), projective cancellation, and Loewy
bound are those already checked in HI136. Their primary sources
are Guo--Igusa, *Derived delooping levels and finitistic dimension*,
arXiv:2311.00661v2, local source `GIrevise3.tex`, lines 888--954,
and Wei--Wu--Cao, *Degree-shifted derived invariance of derived
delooping levels*, arXiv:2608.29634v1, `dell-der-equ.tex`, lines
733--824. The actual proof of (5) also repairs the compressed
rotation in Guo--Igusa lines 1157--1177 by retaining P_Z.

Guo--Igusa lines 958--973 prove the local-algebra degree induction
and a division-source one-point extension. The new argument here
uses a right Kasch source and the explicit kernel (9), retaining
the arbitrary connecting module. The bounded local-source check
found no matching nonflat right-Kasch gluing statement in those
passages, Guo arXiv:2406.00253v2, or the degree-shifted paper; this
is not a publication-novelty certification. Guo's source
`Submission_v3.tex`, line 185, expressly cautions that higher-degree
finite classes need not be torsion-free. That property is not used.

The prior [flat-gluing proof](2026-09-10-205257-flat-triangular-gluing-and-derived-delooping.md) records the load-bearing certificate facts and primary-source locators.
No settled equality or tensor-additivity question is being reopened.

This closes the proposed nonflat triangular mechanism whenever the
upper corner is right Kasch and the lower corner has finite levels
in every degree. For a general upper corner, the proof has no
replacement for the simple embedding T->P. Neither ordinary
submodule closure nor the exactness of j supplies that missing
embedding. A cyclic, nontriangular host or a source without this
property would require a different argument. General DDLC remains
open.

## Independent review

The [audit record](2026-09-10-214031-endomorphism-quotient-and-delooping-proof-audits.md) preserves the independent checks, their authors, and the corrected coefficient in the injective-generator proof. The evidence status is proved/agent; publication novelty and owner verification have not been certified.
