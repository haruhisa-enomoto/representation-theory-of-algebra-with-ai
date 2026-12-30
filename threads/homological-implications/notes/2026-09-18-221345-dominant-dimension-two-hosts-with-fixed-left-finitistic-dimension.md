# Dominant-dimension-two hosts with both left finitistic dimensions fixed

Date: 2026-09-18T22:13:45+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked; publication novelty not certified
Scope: finite-dimensional algebras over each fixed field k; arbitrary modules only where explicitly stated

## 1. The sharper restriction

Write findim_L for the supremum of finite projective dimensions of finite
left modules, and Findim_L for the corresponding supremum over arbitrary
left modules. Right-hand invariants carry the subscript R. Endomorphism
algebras use composition multiplication. Put D=Hom_k(-,k).

For every nonzero finite-dimensional k-algebra A there is a connected
gendo-symmetric algebra H=H(A) such that

    domdim H = findim_L H = Findim_L H = 2,                 (1)
    id(_H H) = id(H_H) = infinity.                         (2)

Its center is local, with radical cube zero and one-dimensional radical
square. Moreover

    dim_k H = 10 dim_k A + 10,
    s(H) = 2s(A)+2,                                       (3)

where s counts isomorphism classes of simple modules. There is an exact
fully faithful functor from arbitrary right A-modules to right H-modules
preserving projective dimension, including infinity. Finite self-orthogonal
modules lift with projective dimension and rank defect unchanged. The lift
preserves Wakamatsu tilting and is classical tilting exactly when the input
is classical tilting.

Consequently each of FDC_R, BigFDC_R, WTC_R, BC_R and PIC_R, separately,
has its full universal strength on the explicit algebras H(A), hence also
on the class described by (1), (2) and the center restrictions. The WTC
reduction preserves any fixed bound on the input projective dimension.
These are restrictions of five separate conjectures, not identifications
between them. WTC_L already holds on these algebras by the same-side
finitistic-dimension implication.

GSC is deliberately absent from this sharper reduction: (2) makes GSC
true on every H(A). Its broader gendo-symmetric reduction remains the one
in the [preceding endomorphism note](2026-09-18-215655-gendo-symmetric-hosts-for-finitistic-wakamatsu-and-symmetry.md).

## 2. Compose the triangular and endomorphism constructions

Let K=k[epsilon]/(epsilon^2), and make N=D(_A A) a K–A bimodule by
letting K act through K->k. Set

    C=C(A)=[[A,0],[N,K]],
    S=T(C)=C direct_sum DC,
    H=End_S(S direct_sum C),                              (4)

where C in the final expression is the quotient right S-module. Use u,v
for the old and new idempotents of C, respectively, and e,f for the S
and C summands defining H.

The [triangular construction](2026-09-13-123023-wakamatsu-counterexample-lifts-and-left-right-symmetry.md)
proves that C is connected, right Kasch, has center K, and has dimension
2 dim A+2 and s(A)+1 simple types. Here right Kasch means that every
simple right C-module embeds in C_C. Its functor jM=(M,0) is exact,
fully faithful and projective preserving, and satisfies

    Ext_C^i(jM,Z)=Ext_A^i(M,Zu).

The same resolution proof applies to arbitrary M and Z. Thus j preserves
all projective dimensions, not just finite-module projective dimensions.

The preceding endomorphism note applies to C in place of A. Its functor
F=- tensor_C fH is exact, fully faithful and projective-dimension preserving
for arbitrary modules. Hence Fj is the asserted embedding. For a finite
self-orthogonal right A-module T the module

    U=F(jT direct_sum vC) direct_sum eH                   (5)

has the required self-orthogonality, dimension and rank properties. At
each stage the added projective summands have precisely the missing
simple-type count, so |U|-s(H)=|T|-s(A). Both stages preserve Wakamatsu
tilting and detect finite tilting termination. This proves all the
transport assertions, using the two cited proofs. Equations (3) follow
from dim H=5 dim C and s(H)=2s(C).

## 3. Right Kasch gives big left finitistic dimension zero

We need the big version, whereas the triangular note recorded only the
little version. Here is a proof valid over every field.

Let R be an artinian right-Kasch ring. Projective covers exist for
arbitrary left modules. Suppose a left module has finite positive
projective dimension, and take a minimal projective resolution. Its last
nonzero differential would be an injection of a nonzero projective P
into a projective P', with image in J(R)P'.

Choose an indecomposable summand Ra of P, for a primitive idempotent a.
The right simple aR/aJ embeds in R_R. The image x of the class of a
satisfies x!=0, xa=x and xJ=0. In particular x lies in Ra. Write P'
as a direct sum of indecomposable projectives. The image of a in P'
has finitely many coordinates, each in J. Left linearity therefore
sends x to zero, contradicting injectivity on Ra.

Thus every arbitrary left module of finite projective dimension is
projective, and Findim_L R=0. In particular

    Findim_L C(A)=0.                                     (6)

This criterion is classical. Cummings uses the dual formulation, citing
Bass, in the proof of Proposition `prop:findim(tildeA^op)_is_zero` in
arXiv:2211.04394v1; local source
`references/items/arxiv/2211.04394v1/source/content_files/fin_dim.tex`,
lines 26–33. The general big-zero principle is not a novelty claim here.

## 4. The two-step bound for the endomorphism algebra

We prove the reusable statement

    Findim_L R=0 and R!=0
      ==> Findim_L End_{T(R)}(T(R) direct_sum R)=2.         (7)

Let E denote this endomorphism algebra, with e selecting T(R) and f
selecting R. Its blocks are

    eEe=T(R), eEf=DR, fEe=R, fEf=R.

Write pi:E->R for the quotient retaining the R-part of eEe, and i for
inflation of left modules along pi. The following sequences and their
orientations are essential:

    0 -> Ef -> Ee -> iR -> 0                             (8)

is an exact sequence of E–R bimodules. The first map is right
multiplication by the element 1 in fEe=R. Also _R fE=R direct_sum R.
For every left E-projective P, multiplication gives a natural exact
sequence

    0 -> Ef tensor_R fP -> P -> i(R tensor_E P) -> 0.      (9)

Check (9) on Ee using (8), and on Ef using the identity map, then pass
to direct sums and summands. In particular this does not assume that
Ef is flat as a right R-module.

Let X be an arbitrary left E-module of finite projective dimension, and
let P^bullet be a finite projective resolution in degrees -m,...,0.
Since _R fE is projective, fP^bullet is a projective resolution of fX.
Thus fX has finite projective dimension over R and is projective.
Consequently fP^bullet is homotopy equivalent to fX in degree zero.

Apply (9) termwise. With Q^bullet=R tensor_E P^bullet, this gives

    0 -> L^bullet -> P^bullet -> iQ^bullet -> 0,
    L^bullet=Ef tensor_R fP^bullet.                       (10)

Tensor preserves the indicated homotopy equivalence, irrespective of
flatness. Hence L^bullet is homotopy equivalent to the projective
left E-module Ef tensor_R fX in degree zero. It follows from (10) that
Q^bullet has cohomology only in degrees -1 and 0. Each term Q^r is
R-projective, since R tensor_E Ee=R and R tensor_E Ef=0.

Set Z=coker(Q^{-2}->Q^{-1}), interpreting missing terms as zero. The
bounded exact tail below degree -1 is a finite projective resolution
of Z. By Findim_L R=0, the module Z is projective. Therefore Q^bullet
is quasi-isomorphic to the two-term complex

    Z -> Q^0, in degrees -1,0.

For every projective left R-module Y, tensoring (8) over R with Y
gives a natural E-projective resolution of iY of length at most one.
Apply these natural resolutions to the two-term complex. Its total
complex is E-projective in degrees -2,-1,0 and represents iQ^bullet.
The triangle from (10), whose first term is projective in degree zero,
then gives Ext_E^r(X,W)=0 for every W and every r>2. Thus

    Findim_L E<=2.                                       (11)

For completeness the upper bound is sharp. The symmetric algebra T(R)
and its generator-cogenerator T(R) direct_sum R give domdim E>=2.
Moreover iR in (8) is not projective. Indeed any E-linear map iR->Ee
has image killed by fE; in its e-component this forces the R-part of
T(R) to vanish, because fEe=R acts on it by multiplication. Its
composition with Ee->iR is consequently zero, so (8) has no section.
Thus E has a module of projective dimension one and cannot be
self-injective.

Choose a noninjective finite left projective P. Its first two injective
terms I^0,I^1 are projective. The first cosyzygy has projective
dimension exactly one: if it were projective, P would be a direct
summand of the injective I^0. Dimension shifting through I^1 gives
a second cosyzygy of projective dimension exactly two. Hence
findim_L E>=2. A third projective injective term would similarly
give a third cosyzygy of projective dimension three, contradicting
(11). We obtain

    domdim E=findim_L E=Findim_L E=2.                      (12)

Taking R=C(A) and using (6) proves (1). The little-only analogue also
holds: if findim_L R=0, the same proof with finite modules gives
domdim E=findim_L E=2, without asserting a big bound.

## 5. Self-injective dimensions and the center

Both self-injective dimensions of C are infinite. To see the first,
restriction Z->Zv from right C-modules to right K-modules sends
projectives to projectives, since uCv=0 and vCv=K. The injective
right C-module I=D(Cu) has v-component D(vCu)=DN, a nonzero sum of
copies of the simple K/(epsilon). Its projective dimension over K
is infinite. Therefore pd_C I=infinity and id(_C C)=infinity.

If id(C_C) were finite, the finite left module DC would have finite
projective dimension and hence be projective by (6). Then C would
be right self-injective, and consequently self-injective on both sides,
a contradiction. Thus id(C_C)=infinity as well. The oriented estimates
from the preceding endomorphism note say

    id(_H H)<infinity iff id(_C C)<infinity,
    id(C_C)<=id(H_H).

They prove (2).

For the center, a central endomorphism of S direct_sum C is uniquely
determined by its restriction to the regular summand S: it is right
multiplication by a central element of S on both summands. Therefore

    Z(H)=Z(T(C))=Z(C) direct_sum D(C/[C,C]),               (13)

with the dual summand square-zero. Here [C,C] is the k-span of
commutators. For the triangular C, that span has blocks [A,A], N, 0,
so C/[C,C]=(A/[A,A]) direct_sum K. Under Z(C)=K, epsilon acts as
zero on the first summand and by multiplication on the second.

Let h=dim_k(A/[A,A]). Taking x=epsilon in Z(C), taking y to be the
functional extracting the epsilon coefficient from K, and choosing
a basis z_1,...,z_h of D(A/[A,A]), we get the commutative presentation

    Z(H) = k[x,y,z_1,...,z_h]/
           (x^2,y^2,x z_i,y z_i,z_i z_j for all i,j).

The product xy is the nonzero functional extracting the constant
coefficient from K. Hence this center is local of dimension h+4,
its radical square is kxy and its radical cube is zero. This is a
restriction on the CENTER, not a radical-cube-zero assertion about H.

## 6. Concrete asymmetry and the literature boundary

For n>=1, let A_n be the path algebra of

    1 -> 2 -> ... -> n+1

modulo all paths of length two. For right modules with paths multiplied
in traversal order, the simple at vertex 1 has successive syzygies
the simples at vertices 2,...,n+1. Its projective dimension is exactly
n. Thus H_n=H(A_n) has dimension 20n+20 and 2n+4 simple types, and

    domdim H_n=findim_L H_n=Findim_L H_n=2,
    findim_R H_n>=n.

The right module realizing n is the image of that simple under Fj.
This is a symbolic construction and proof, not a computational census.
For n>=3, finitistic dimension is different on the two sides, despite
connectedness and gendo-symmetry. In particular equality of dominant
and little finitistic dimension on one side does not force equality
on the other. No upper bound for findim_R H_n is asserted here.

The terminology *finitistic Auslander algebra* refers to equality of
dominant and little finitistic dimensions, with common value at least
two; handedness must be specified. Marczinzik's *Finitistic Auslander
algebras*, arXiv:1701.00972v2, introduces this class. Its local source
`references/items/arxiv/1701.00972v2/source/arxiv-source.tex`, lines
645–646, asks whether the corresponding co-finitistic equality follows.
Do not advertise the mere asymmetry above as a newly resolved open
question: a December 4, 2023 [answer by Mare](https://mathoverflow.net/questions/260875/finitistic-dimension-equal-to-cofinistic-dimension-for-qf-3)
already reports a dominant-dimension-two example with unequal finitistic
projective and injective dimensions. That particular computational
witness was not reverified here and is not used in any proof.

The present package supplies an all-field explicit family and universal
module/conjecture transport within the sharply restricted class.
The earlier asymmetric-cover ideas of Cummings and Krause are relevant
precedents; the first endomorphism note records the other comparison
sources. No exhaustive priority determination or publication-novelty
claim is made.

## Canonical implications

Strengthen claim 183 by adding the H(A) restriction for FDC_R, BigFDC_R,
WTC_R, BC_R and PIC_R, retaining its broader B(A) statement for GSC.
The left finitistic dimensions and dominant dimension can all be fixed
at two; both self-injective dimensions are infinite and the center has
the explicit restrictions above. Record the resulting arbitrarily large
right finite-projective-dimension examples. No new arrow between the
five conjectures, no general resolution of any of them, and no extension
of the sharper restriction to GSC follows.
