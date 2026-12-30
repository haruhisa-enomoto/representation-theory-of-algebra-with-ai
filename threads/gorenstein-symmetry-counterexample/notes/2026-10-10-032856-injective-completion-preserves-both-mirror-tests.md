# Injective completion preserves both complete mirror seed tests

Date: 2026-10-10T03:28:56+09:00
Agent: /root/cotilting_construction
Status: proved/agent; not independently audited or owner-checked.
No new computation or data output is used.

This strengthens the companion [injective kernel completion and scalar return](2026-10-10-032856-injective-kernel-completion-and-scalar-return.md).
It preserves both actual regular-dimension finiteness tests, including all
new kernel summands, rather than only tensor-nilpotence of the return.
The initial observation concerning the second Serre powers was supplied
by /root; the seed comparison below is the constructing agent's deduction.

## 1. Conventions and the actual mirror tests

Let k be perfect, let A be a finite-dimensional algebra of finite global
dimension, and let G be an ordinary selforthogonal finite left A-module.
Assume E=End_A(G)^op has finite global dimension. Put B=thick(G), let
h:Db(E)->Db(A) be its fully faithful embedding, and let L be the left
projection onto B^perp, characterized by the evaluation triangle

    h h^R -> Id -> L.

Write S for the Serre functor of Db(A) and set Q=L S. The actual inflated
mirror of G has the right seed W=S G and left seed

    Z=S^-1 h S_E^-1(E)[-1].

These are the seed formulas proved in [the exact placed-block mirror](2026-10-10-031320-ordinary16994-mirror-has-two-finite-sides.md).
Consequently its two finiteness tests are, respectively,

    Q^n(S B)=0 for some n,
    (Q^R)^n(S^-1 B)=0 for some n.                  (1)

Here vanishing on a subcategory means vanishing on every object. These
are equivalent to the tests on W and Z: each seed generates the stated
subcategory, and an exact functor kills a generator precisely when it
kills its thick closure. The shifts of Z do not affect vanishing.

## 2. The ordinary full-preimage completion

Let C=k(1->2->3), I=P2, U=S2, and a=DI tensor_C^L -. Put

    A'=A tensor C,  b=Id_A tensor a,  R=b^R,
    G'=(G tensor I) direct_sum (DA tensor P1)
                         direct_sum (DA tensor U),
    B'=thick(G')=b^-1(B).

The companion note proves that G' is ordinary selforthogonal, that its
endomorphism algebra has finite global dimension, and that these three
summands include the entire added kernel. Thus the actual enlarged mirror
has the analogues of (1) with B', S', and

    Q'=R L b S',

where S' is the Serre functor of Db(A'). In particular no auxiliary
mirror seed is omitted by working with S'B' and S'^-1B'.

The small A3 Serre calculations give

    S_C^2 I=I[1],
    S_C^2 P1=U[1],       S_C^2 U=P1[1],
    S_C^-2 I=I[-1],
    S_C^-2 P1=U[-1],     S_C^-2 U=P1[-1].          (2)

For clarity these follow from S_C P1=S1, S_C S1=U[1],
S_C U=S3[1], S_C S3=P1, S_C I=I2, and S_C I2=I[1].
The short projective resolutions of S1, U and I2 give the shifted
identities. Also aI=k and aP1=aU=0. Therefore

    b S' R=S[1],
    b S'^2 G'=S^2 G[1],
    thick(b S'^-2 B')=S^-2 B.                     (3)

The last equality includes all summands of G': both kernel summands
are killed by aS_C^-2, while the first maps to S^-2G[-1].

## 3. Forward seeds, with equality at every positive power

The middle equality of (3) gives an object identity

    Q' S'G'=R Q SG[1].

Since Q'R=RQ[1], induction gives, for every n>=1,

    (Q')^n S'G'=R Q^n SG[n].                       (4)

R is fully faithful. Hence the enlarged right test at every specified
positive power n is equivalent to the original right test at that power.
In particular the new kernel summands die at the first application in
(4), rather than supplying unexamined forward defects.

## 4. Reverse seeds, including the endomorphism-algebra Serre term

The companion return identity is

    (Q')^n=R Q^(n-1) L b S'[n-1]  (n>=1).

Taking right adjoints yields

    ((Q')^R)^n=S'^-1 R L^R (Q^R)^(n-1) R^R[1-n]. (5)

Serre adjunction gives R^R=S b S'^-1. Applying its rightmost occurrence
to the entire left-seed category S'^-1B', and using (3), gives

    thick(R^R S'^-1B')
      =thick(S b S'^-2 B')=S^-1B.                 (6)

Finally Q^R=S^-1L^R, or L^R=S Q^R. After (6), the middle part of (5)
therefore vanishes precisely when

    (Q^R)^n(S^-1B)=0.

The remaining outer functor S'^-1 R S is fully faithful, so it cannot
create additional vanishing. We have proved, at every n>=1,

    ((Q')^R)^n(S'^-1 B')=0
       iff (Q^R)^n(S^-1 B)=0.                     (7)

Using the thick seed categories in this step is necessary: the individual
enlarged left seed involves S_(End G'^op)^-1, which is not identified with
the old seed by a mere direct-sum formula. Equations (5)-(7) retain that
term through its full generating category and so prove the complete test.

## 5. Exact conclusion and the direct-cube boundary

The ordinary injective completion preserves finiteness of each regular
injective dimension separately. It also preserves the first positive
power at which each of the two complete mirror tests vanishes. No equality
of numerical regular injective dimensions is asserted: finite offsets
in the triangular realization may differ.

For the placed Gamma225/H1893 example, both original tests terminate
because Q^2=0. The enlarged example therefore has two finite regular
dimensions as well. Applying this completion after the old line placement
cannot change its finite/infinite profile.

The direct A25 cube problem is distinct. Its desired starting generator
T is a complex, while the completion above requires an ordinary G. The
ordinary staircase module J(T) is available, but an ordinary selforthogonal
completion by its entire cube kernel has not been constructed. The
nonzero scalar return alone does not establish that completion or a GSC
counterexample.

## Canonical implications

Claim49 now preserves each mirror regular-side finiteness test separately,
at every positive return power, including all added kernel summands.
The method transports a finite/infinite profile; it does not change it.
Direct placement of the original complex into the cube preimage is open.
