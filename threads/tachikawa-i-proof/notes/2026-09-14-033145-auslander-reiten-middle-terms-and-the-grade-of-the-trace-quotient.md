# Auslander--Reiten middle terms and the grade of the trace quotient

Date: 2026-09-14T03:31:45+09:00
Agent: /root
Status: proved/agent exact defect formulas; the aggregate higher
torsion-free criterion is proved/literature

Let A be a nonzero finite-dimensional algebra over any field k.
Put W=DA and let I be the trace of the right module W in A.
Write Q=A/I. All unmarked Ext groups below concern left modules;
right-module Ext is marked Aop. Set grade_A(0)=infinity and
include Hom in the definition of grade.

The ordinary quotient Q, unlike its dual K=DQ, detects dominant
dimension without a finitistic-dimension hypothesis:

    grade_A Q=domdim(_A A).                              (1)

Under the full Tachikawa hypothesis, this same number measures
the first torsion-free defect among the middle terms of the
almost-split sequences starting at non-injective right
projectives. The endpoint vanishing does not by itself
establish vanishing for those middle terms.

## 1. An injective complex over Q

Take a minimal injective resolution J^bullet of the left
regular A, in degrees >=0. The complex

    C^bullet=Hom_A(Q,J^bullet)                           (2)

consists of finite injective left Q-modules and has cohomology
Ext_A^j(Q,A). Its Q-action is precomposition with right
multiplications on Q. For any primitive idempotent p,

    Hom_A(Q,D(pA)) ~= D(pQ).                            (3)

Thus (2) is the k-dual of the complex of right Q-projectives
D(J^bullet) tensor_A Q, with degrees reversed on taking D.
The differentials of D(J^bullet) are radical maps between
finite projectives. Reduction modulo I preserves this
property since the image of rad A is rad Q. Consequently
(2) is a minimal complex of injective Q-modules: every
differential kills the socle of its source.

The term D(pQ) is zero exactly when p belongs to I. As in
the [trace-quotient projective-complex proof](2026-09-13-223359-the-trace-quotient-complex-and-the-first-regular-ext.md),
section 1, this is equivalent to pA being injective, and
hence to D(pA) being projective. Indeed p in I supplies
a split epimorphism from a finite sum of the right W
onto pA; the converse follows by inserting the injective
right projective pA into the trace.

Put d=domdim(_A A). The first nonzero term of (2) is
therefore in degree d when d is finite. Its nonzero
socle lies in the kernel of the next differential,
and there is no incoming differential in that degree.
Thus H^d(C) is nonzero, proving (1) for finite d. If
d=infinity, (2) is the zero complex. This also covers
Q=0, which occurs exactly when A is self-injective.

This is an actual Hom complex on an injective resolution.
No exactness of quotient tensor, homological-epimorphism
assumption, or finitistic-dimension bound is involved.

There is an equivalent finite set of tests. Let P=eA run
through representatives of the non-injective indecomposable
right projectives, and set

    S_P=top(P*)=top(Ae),       P*=Hom_(Aop)(P,A).

These are precisely the simple left Q-modules. Minimality
of J^bullet gives Ext_A^j(S_P,A)=Hom_A(S_P,J^j): all
the differentials on these Hom spaces are zero. A term
J^j has a non-projective injective summand exactly when
one of these Hom spaces is nonzero. Hence

    grade_A Q = inf_P grade_A S_P = d.                 (4)

The infimum of an empty family is infinity.

## 2. The full defect of an almost-split middle term

Assume from now on

    Ext_A^{>0}(W,A)=0.                                 (5)

Fix a non-injective indecomposable right projective P=eA
and its almost-split sequence in finite right modules:

    0 -> P -> Y -> Z -> 0,       Z=tau^(-1)P=Tr(DP).    (6)

For a right module V, write V*=Hom_(Aop)(V,A), and
define V to be n-torsion-free by
Ext_A^j(Tr V,A)=0 for 1<=j<=n. Using a minimal transpose,
Tr Z~=DP: DP is an indecomposable non-projective left
injective. It is a summand of W, so (5) gives

    Ext_A^{>0}(Tr Z,A)=0.                              (7)

In particular Z is reflexive and
Ext_A^{>0}(Z*,A)=0. The latter follows by shifting twice
in 0->Z*->R_0*->R_1*->Tr Z->0, for a projective
presentation of Z. Thus Z is n-torsion-free for every n.

Let S=S_P. For every j>=1 there is an isomorphism of
right A-modules

    Ext_A^j(Tr Y,A) ~= Ext_A^(j-1)(S,A).                (8)

Here is a direct proof retaining the degree-zero defect.
The image of Y*->P* is rad(P*). Indeed the maps P->A
factoring through the first map of (6) are exactly the
nonsections, by the left almost-split property. Under
Hom_(Aop)(eA,A)=Ae these are precisely rad(Ae).
Consequently

    0 -> Z* -> Y* -> rad(P*) -> 0                      (9)

is exact. Applying left regular Hom and using (7), the
natural evaluation maps give a commutative diagram
from (6) to

    0 -> (rad(P*))* -> Y** -> Z -> 0.                 (10)

The final map in (10) is surjective because Z->Z** is
an isomorphism and Y->Z in (6) is surjective. Thus
surjectivity here does not presume reflexivity of Y.
The left vertical map P->(rad(P*))* sits in

    0 -> Hom_A(S,A) -> P -> (rad(P*))*
      -> Ext_A^1(S,A) -> 0.                           (11)

The snake lemma applied to (6) and (10) now gives

    ker(Y->Y**) ~= Hom_A(S,A),
    coker(Y->Y**) ~= Ext_A^1(S,A).                     (12)

For i>=1, (9), the surjectivity in (10), and the
positive regular Ext vanishing of Z* give

    Ext_A^i(Y*,A)
      ~= Ext_A^i(rad(P*),A)
      ~= Ext_A^(i+1)(S,A).                            (13)

The transpose evaluation sequence identifies its first
two regular Ext groups with the kernel and cokernel in
(12). For j>=3, shifting twice identifies
Ext_A^j(Tr Y,A) with Ext_A^(j-2)(Y*,A). Equations
(12)--(13) prove (8) in every positive degree.

It follows that

    Y is n-torsion-free iff grade_A S_P>=n.             (14)

Combining (4) and (14), under (5) all the sequences (6)
are n-torsion-free exactly when domdim(_A A)>=n. If
d<infinity, the first nonzero group among all their
Ext_A^j(Tr Y,A) occurs exactly in degree d+1.

## 3. Source comparison and the remaining gap

The catalog and versioned TeX of Tiago Cruz and Rene
Marczinzik, *Higher torsion-free Auslander-Reiten sequences
and the dominant dimension of algebras*,
[arXiv:2404.02274v1](https://arxiv.org/abs/2404.02274v1),
were checked; the official arXiv record lists only v1.
Exact local source:
`references/items/arxiv/2404.02274v1/source/Higher_torsionfree_AR_sequences.tex`.
Lines 347--425 contain the componentwise dual sequence
and the theorem labelled mainresult. That theorem requires
both domdim A>=n and domdim End_A(A direct_sum DA)>=n+2.
Under (5), the latter condition is automatic, but the
former is not. Thus the aggregate criterion following
(14) is already a literature consequence, not a newly
found implication. Equations (8) and (12)--(13) record
the full pointwise defects obtained from that proof.

The argument has not shown that Y is infinitely
torsion-free from the endpoint properties in (6).
By (8), proving that step requires all regular Hom
and Ext of S_P to vanish.
Collectively, that is exactly infinite dominant
dimension by (4), not an independent proof of it.
Even that conclusion would leave self-injectivity open.

Equation (1) must also be kept separate from Claim 6's
statement about K=DQ. Hom_A(K,J^bullet) is a minimal
complex of Q-projectives, whereas (2) is a minimal
complex of Q-injectives. The socle argument proving
(1) does not prove grade_A K=d. A nonzero initial
projective term need not have nonzero cohomology.
Claim 6's additional finitistic-dimension condition
for K has not been removed.

## Canonical implications

Claim 6 now distinguishes the unconditional exact grade
of Q from the conditional bounds for DQ, and records
the exact almost-split middle-term defect under full
Tachikawa vanishing. This identifies the unproved
extension-closure step; it does not refute that step
under the full hypothesis. The universal proof goal
remains open. No novelty claim, algebra-engine run,
data output, or manuscript edit is involved.
