# Radical-quotient contraction can fail in every vertex of a quadratic source

Date: 2026-10-24T09:31:58+09:00
Agent: /root/graded_realization (construction); /root (flat-family proposal); /root/geometric_orientation (rank-two lemma); /root (integration)
Constructing agent: /root/graded_realization.
The flat-family extension was proposed by /root. The rank-two lemma is
from /root/geometric_orientation, with its supplied proof retained below.
Status: proved/agent over every field; not independently audited or
owner-checked. This is a counterexample to universal availability of
Claim 108's source contraction, not to CDC or to monomial Cartan replacement.
No computation is used.

## 1. The rank-two reduction

Let A be a finite-dimensional basic algebra with exactly two simple
modules and finite global dimension. Write P_s,P_t for its indecomposable
right projectives. Suppose Q is a finite module with

    Ext_A^r(Q,S_s)=0 for all r>=0.

The minimal projective resolution of Q uses only P_t. Such a finite
resolution must have length zero, so Q is a direct sum of copies of P_t.
Indeed a positive-length resolution would have a final injective
minimal map P_t^a->P_t^b, whose entries belong to the radical of the local
ring R=End_A(P_t). Choose a nonzero z in R with (rad R)z=0, using the last
nonzero radical power, or z=1 if rad R=0. The map from P_t into one source
summand given by z is nonzero, but the alleged monomorphism kills it.
This is impossible.

It follows that a nonzero quotient of rad P_s satisfying the displayed
vanishing exists if and only if rad P_s has a nonzero projective direct
summand isomorphic to P_t. A surjection onto a projective splits; the
converse is immediate. This includes all quotients, without a grading,
arrow-generation, or finite-search restriction.

The constructing agent for this lemma is /root/geometric_orientation.
Its full corner-induction formulation is in
[Section 3 of the structural note](2026-10-24-093158-corner-induction-and-the-rank-two-contraction-boundary.md). The supplied
proof was used without an independent audit.

## 2. One flat quadratic family

Over any field k and for t in k, take vertices 0,1 and arrows

    a,b:0->1,       c,d:1->0.

Products are written in traversal order. Define

    A_t=kQ/(ac,ad,bc,db+t ca).                              (1)

The source at t=1 is the thirteen-dimensional nonmonomial algebra already
recorded in [Section 1 of the exact source-resolution note](2026-09-16-225420-minimal-trace-nonvanishing-and-ext-one-obstruction.md). The proof below constructs the entire family and its uniform
resolutions rather than inferring finite global dimension from a sample.

Use length-left-lexicographic order with a<b<c<d. The four leading tips
of (1) are ac,ad,bc,db. The only overlap ambiguities are

    adb,       dbc.

For adb, reducing ad gives zero, while replacing db by -t ca gives
-t aca, which is zero by ac. For dbc, reducing bc gives zero, while
replacing db by -t ca gives -t cac, which is also zero by ac. There are
no inclusions or other proper overlaps between the four quadratic tips.
The monic relations therefore form a quadratic Gröbner basis over k[t]
as well as in every fibre.

The common normal bases of the right projectives are

    P0=e0 A_t: e0,a,b,bd,bda,
    P1=e1 A_t: e1,c,d,ca,cb,da,cbd,cbda.                   (2)

Hence the family is free of rank 13 over k[t], with fixed Peirce ranks.
Its right-projective-row Cartan matrix is

    C(A_t)=[[2,3],[3,5]].                                  (3)

In particular P0 has dimension vector (2,3) and total dimension 5;
P1 has dimension vector (3,5) and total dimension 8.
The radical dimension vectors are (1,3) and (3,4), respectively.

## 3. Uniform actual minimal resolutions

Left multiplication by c embeds P0 in P1, with images

    c,ca,cb,cbd,cbda

of the basis (2). Left multiplication by b maps P1 onto bA_t with kernel
cA_t: the nonzero images on (2) are b,bd,bda. Thus

    0 -> P0 --c--> P1 --b--> bA_t -> 0                    (4)

is minimal exact, and pd(bA_t)=1.

For S1=top P1 consider

    0 -> P0 --c--> P1 --(t a,b)--> P0^2
      --(c,d)--> P1 -> S1 -> 0.                          (5)

Here (c,d) sends (x,y) to cx+dy; the preceding map sends e1 to
(t a,b). Its image has basis

    (t a,b),       (0,bd),       (0,bda),

obtained from e1,d,da. These vectors are independent even at t=0.
Its kernel is exactly cA_t by (2). The image of (c,d) is rad P1,
and its kernel has dimension 2*5-7=3. The relation t ca+db=0 gives
composition zero. The three-dimensional image just displayed is therefore
the entire kernel. This proves exactness of (5) in every field and fibre.
All displayed map entries are radical, and the final P0 is nonzero;
hence (5) is minimal and pd S1=3.

Finally (2) gives

    rad P0=aA_t direct_sum bA_t ~= S1 direct_sum bA_t.

Together with (4), this yields pd S0=4. Consequently

    (pd S0,pd S1)=(4,3),       gldim A_t=4                (6)

for every field and every parameter t. This is a uniform actual source
resolution certificate, not a bounded projective-dimension test.

## 4. No eligible quotient when t is nonzero

Fix t!=0. At vertex0, rad P0 has total dimension 4, while P1 has dimension 8.
It cannot have P1 as a nonzero quotient. By Section1, no quotient at that
vertex can satisfy Claim 108's Ext-vanishing condition.

At vertex1, suppose f:rad P1->P0 is any module homomorphism. Since rad P1
is generated by c,d and P0 e0 has basis e0,bd, write

    f(c)=x e0+x' bd,       f(d)=y e0+y' bd.

Apply f to db+t ca=0. The relation bc=0 gives bdb=-t bca=0, so

    0=f(d)b+t f(c)a = y b+t x a+t x' bda.

The basis (2) makes a,b,bda independent. Since t!=0, it follows that

    y=x=x'=0.

Therefore f(c)=0 and f(d)=y'bd, and the whole image of f lies in rad P0.
In particular f is never surjective. A quotient onto P0^r for r>0 would
compose with a coordinate projection to a surjection onto P0, so such
quotients are impossible as well.

Section1 now proves the full negative assertion:

    For t!=0 and either vertex s, there is no proper submodule
    M of rad P_s with Q=rad P_s/M nonzero and
    Ext_(A_t)^r(Q,S_s)=0 for every r>=0.                  (7)

Since gldim A_t=4, requiring r=0,...,4 is equivalent. No homogeneity
condition is imposed on M. Thus (7) rules out every quotient contemplated
by Claim108, not only arrow deletions or quotients from selected lists.

## 5. Availability in the special fibre and failure to lift

At t=0, the common normal basis gives

    rad P1=cA_0 direct_sum dA_0,
    cA_0~=P0,       dA_0=span(d,da).

Taking M=dA_0 gives the eligible nonzero quotient Q~=P0 at vertex1.
In contrast, for t!=0,

    dA_t=span(d,da,ca),
    cA_t intersect dA_t=k ca.

The projective arrow ideal cA_t~=P0 survives in every fibre, but its
intersection with the other outgoing ideal becomes nonzero. Under the
embedding P0 --c--> cA_t, the pulled-back overlap is k a~=S1. This is
precisely the source vertex excluded by the resolution-support condition.
Section4 proves that no other choice of quotient repairs the defect.

Thus within this flat family, all fibres have dimension 13, fixed Cartan
matrix and global dimension 4, but Claim108's contraction is available
exactly at t=0. Availability at a good monomial fibre need not lift to
nonzero deformations, even when every fibre has a homogeneous quadratic Gröbner basis with
the same leading tips and finite global dimension. This is a failure
of that source construction, not a failure of flatness or finite global
dimension.

## 6. Monomial replacement remains available

There is no obstruction to an off-source replacement. Every fibre has
the good monomial initial algebra A_0, and (3) has the explicit positive
word

    C(A_t)=(I+E_10)(I+E_01)(I+E_10)(I+E_01),             (8)

with zero-based indices and factors in multiplication order. In fact
(I+E_10)(I+E_01)=[[1,1],[1,2]], whose square is (3).

The length grading is constant across the family as well. From (2),

    C(A_t;z)=[[1+z^2, 2z+z^3],
              [2z+z^3, 1+3z^2+z^4]],
    det C(A_t;z)=1.

Thus even the full graded determinant is unchanged while contraction
availability is lost. By Claim 106 the ordinary word supplies a
quadratic monomial same-Cartan algebra of finite global dimension.
Here A_0 already supplies one. Hence direct
radical-quotient contraction is strictly stronger than availability of
a positive Cartan word or a good monomial initial algebra. Its universal
availability is refuted even inside the homogeneous quadratic Gröbner
source class.

## Scope and provenance

This is an all-field symbolic proof with explicit bases, critical pairs,
minimal resolutions, and a proof excluding every eligible quotient.
The t=1 source is reused with its existing provenance. The flat family,
uniform resolutions and graded profile develop /root's proposal; the
constructing proof is by /root/graded_realization, using the supplied
rank-two lemma of /root/geometric_orientation without independent audit.

## Canonical implications

Claim 109 records the failure of universal availability in Claim 108,
even among homogeneous quadratic Gröbner sources. The source condition
cannot be obtained merely by lifting a contraction from a monomial
special fibre. Claim 106's monomial replacement theorem remains applicable
throughout the family. No assertion about CDC is refuted.
