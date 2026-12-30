# Yamagata's conjecture, Morita algebras and uniform finite Ext tests

Date: 2026-09-13T11:38:04+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked
Scope: finite-dimensional algebras over an arbitrary fixed field k; finite left modules

## 1. Statements

Write s(A) for the number of isomorphism classes of simple A-modules.
Use the non-self-injective version of Yamagata's conjecture in claim 65:
there is a finite bound f(n) for the dominant dimensions of all connected
non-self-injective k-algebras with n simples. In particular, an algebra of
infinite dominant dimension is not exempted from this assertion. Bounds
can be replaced by their nondecreasing positive-integer envelopes, so
using at most n simples gives an equivalent formulation.

A Morita algebra means an endomorphism algebra End_Lambda(U), where
Lambda is self-injective and U is a finite generator. Such U is also a
cogenerator. This is the standard class, not all algebras Morita equivalent
to some unspecified algebra.

The following assertions are equivalent, with k fixed throughout:

1. Yamagata's conjecture for all finite-dimensional k-algebras.
2. Its restriction to Morita algebras.
3. There is a function c(s) such that, over every self-injective k-algebra
   Lambda with at most s simples, vanishing of Ext_Lambda^i(M,M) for
   1<=i<=c(s) forces every finite M to be projective.
4. There is a function a(s) such that, over every k-algebra Gamma with at
   most s simples, vanishing of Ext_Gamma^i(X,X direct_sum Gamma) for
   1<=i<=a(s) forces every finite X to be projective.

Assertions 3 and 4 are uniform finite-initial-range versions of Tachikawa II
and ARC, respectively. Their bounds depend only on the number of simples
and the fixed field, not on the dimensions of the algebra or the module.
They are not numerical GARC, eventual Ext vanishing, or finite finitistic
extension degree. In particular, no implication from ordinary all-degree
ARC to these uniform assertions is proved here.

There is also a direct quantitative reduction. If A is connected and
non-self-injective, s(A)=n and domdim A>=2, there is a connected
non-self-injective Morita algebra E over the same field such that

    s(E)<=2n-1,                 domdim E>=domdim A.       (1)

The inequality includes infinite dominant dimension. The self-injective
base of E can be chosen to be a two-fold trivial extension, whose Nakayama
automorphism squares to the identity. It need not be symmetric.

## 2. Finite-range form of the two-fold transfer

Use claim 27's algebra Lambda=T_2(Gamma), diagonal idempotent e, and
F=Lambda e tensor_Gamma -. Let q>=0. If

    Ext_Gamma^i(X,Gamma)=0             for 1<=i<=q,

then for every finite Y there are natural isomorphisms

    Ext_Lambda^i(FX,FY)=Ext_Gamma^i(X,Y),  0<=i<=q.       (2)

For q=0 this is ordinary induction--restriction adjunction and eFY=Y.
For q>0, choose a projective resolution P_bullet->X. Finite k-duality gives

    D Tor_i^Gamma(D Gamma,X)=Ext_Gamma^i(X,Gamma).

Consequently FP_bullet has zero homology in degrees 1 through q. Its
augmentation to FX is exact in degree zero by right exactness. All FP_i
are projective. Thus the sequence through FP_(q+1) is exact at FP_i for
0<=i<=q. Keep these terms and attach a projective resolution of
ker(FP_(q+1)->FP_q) to obtain a projective resolution of FX. No exactness
at FP_(q+1) of the original tensor complex is asserted or needed.

The cochain complex computing Ext through degree q is therefore
Hom_Lambda(FP_i,FY), with the original differentials for 0<=i<=q+1.
Adjunction identifies it termwise, and on differentials, with
Hom_Gamma(P_i,Y). This proves (2), including the endpoint i=q.

The same q suffices on both sides; the argument does not assume vanishing
in every degree and does not lose one degree. Claim 27's full faithfulness,
indecomposability preservation and projectivity reflection need no Tor
vanishing, so they remain available in this finite-range setting.

## 3. From a finite ARC test to a Morita algebra

Suppose Gamma is connected and basic with s simples, and X is an
indecomposable nonprojective module satisfying

    Ext_Gamma^i(X,X direct_sum Gamma)=0,  1<=i<=q.

Set

    Lambda=T_2(Gamma),  U=Lambda direct_sum FX,
    E=End_Lambda(U).                                      (3)

Lambda is basic self-injective with 2s simples, and FX is indecomposable
and nonprojective. Hence U is basic with 2s+1 summands, and

    s(E)=2s+1.

The vanishing in (2) and projective-injectivity of Lambda give
Ext_Lambda^i(U,U)=0 for 1<=i<=q. Muller's formula therefore gives

    domdim E>=q+2.                                       (4)

The algebra E is not self-injective. Indeed, if it were, applying
Hom_Lambda(U,-) to an embedding FX->I into a finite injective Lambda-module
would give a monomorphism from the projective, hence injective, E-module
Hom_Lambda(U,FX). It would split. Hom_Lambda(U,-) is fully faithful because
U is a generator, so FX->I would split. Over self-injective Lambda this
makes FX projective, contradicting projectivity reflection.

For completeness the algebras in (3) are connected. The projective graph
of each diagonal copy of Gamma is connected. The nonzero diagonal
Peirce components e_i(D Gamma)e_i connect the two copies, so Lambda is
connected. In the endomorphism algebra, the regular summands retain that
connected graph, and some map from a regular summand to the nonzero FX
is nonzero. Thus the extra vertex is attached to that graph.

For a general nonprojective X, take a nonprojective indecomposable summand.
The Ext hypotheses pass to it. If Gamma is disconnected, take the block
supporting that summand. Passing first to a basic Morita representative
does not change the number of simples, the Ext hypotheses, or projectivity.
Thus the construction works over every field, without splitting it.

## 4. Quantitative reduction of arbitrary dominant dimension

Let A be connected, basic, non-self-injective, with n simples and
d=domdim A>=2. By Morita--Tachikawa there is a connected basic algebra
Gamma and a basic generator-cogenerator G with

    A is isomorphic to End_Gamma(G), up to opposite,
    |G|=n,              s(Gamma)=s<=n-1.                  (5)

The count s is the number of indecomposable projective-injective
summands of the regular A-module. Since A is not self-injective, this
is strictly less than n. Equivalently, Gamma is, up to opposite, the
minimal faithful projective-injective corner of A. Connectedness follows
also from (5): a nontrivial block decomposition of Gamma would split
G, and hence its endomorphism algebra, into nonzero blocks.

The module G is not projective. Otherwise its cogenerator property would
make D Gamma projective, so Gamma and then End_Gamma(G) would be
self-injective. Choose a nonprojective indecomposable summand X of G.
Muller's formula gives

    Ext_Gamma^i(G,G)=0                   for 1<=i<=d-2,

with all positive degrees understood if d=infinity. As both X and Gamma
belong to add(G), this gives the hypotheses of section 3 for X in the
same range. The resulting fixed algebra E has

    s(E)=2s+1<=2n-1,                     domdim E>=d.

For d=2 use q=0; for finite d>2 use q=d-2. For d=infinity, the same X
and E work for every q. Section 3 proves that E is connected and
non-self-injective. This proves (1).

In particular, if f bounds non-self-injective Morita algebras with at most
m simples, then

    g(n)=max{1,f(2n-1)}

bounds all connected non-self-injective algebras with n simples. Algebras
of dominant dimension zero or one are covered by the first term. The
case n=1 cannot occur in (5), so requires no separate construction.
The reverse implication is restriction to a subclass. This proves 1<=>2.

## 5. The uniform finite-Ext equivalences

All functions below may be taken nondecreasing and at least one.

2=>3: Given an indecomposable nonprojective M over a connected basic
self-injective Lambda with s simples, End_Lambda(Lambda direct_sum M)
is connected, non-self-injective, and has s+1 simples. If the Morita
bound is f, self-Ext vanishing through f(s+1) would make its dominant
dimension at least f(s+1)+2, a contradiction. Thus c(s)=f(s+1) suffices.
Summands and blocks handle arbitrary M and Lambda.

3=>4: Given X with the ARC vanishing range q=c(2s), apply (2).
The algebra T_2(Gamma) is self-injective with 2s simples; its finite test
makes FX projective. Projectivity reflection gives projectivity of X.
Thus a(s)=c(2s) suffices. This is the finite-range extension of claim 27,
not a formal consequence of its all-degree conjecture equivalence alone.

4=>1: For A in section 4, if d>=a(n)+2, Muller's formula and (5) give
Ext_Gamma^i(G,G direct_sum Gamma)=0 for 1<=i<=a(n). Since Gamma has at
most n simples, assertion 4 makes G projective, contradicting (5) and
non-self-injectivity. Therefore f(n)=a(n)+1 is a Yamagata bound. This
also rules out infinite d. Dominant dimensions zero and one are harmless.

Together these prove all four equivalences. Each implies ordinary ARC,
and hence C by claim 27. No converse from C to the uniform class, and
no implication between this class and FDC, is established here.

## 6. Sources and novelty boundary

The two-fold algebra, its all-degree transfer and projectivity reflection
are those of claim 27; see the proof and first-principles audit linked
there. The new work here is the finite-range extension, the control of
the number of simples, and their quantitative reduction of Yamagata.

The classical inputs were checked in these primary sources:

- Chen, Fang, Kerner, Koenig and Yamagata, *Rigidity dimension of algebras*,
  Math. Proc. Cambridge Philos. Soc. 170 (2021), 417--443;
  arXiv:1706.08301v1, `source/arxiv-source.tex`, lines 330--345 give
  dominant dimension, opposite invariance and Morita--Tachikawa;
  lines 350--370 give the exact formula domdim End(M)=rd(M)+2.
- Marczinzik, *Upper bounds for the dominant dimension of Nakayama and
  related algebras*, arXiv:1605.09634v3, `source/arxiv-source.tex`,
  lines 242--250 identify the minimal faithful projective-injective
  corner; lines 454--464 state the non-self-injective Yamagata conjecture.
  The existing source note linked from claim 65 records its known classes.
- Kerner and Yamagata, *Morita algebras*, J. Algebra 382 (2013), 185--202,
  DOI 10.1016/j.jalgebra.2013.02.013: the publisher abstract identifies
  the standard endomorphism-algebra class used here. The needed
  non-self-injectivity and counting arguments are proved above.
- Bohmler and Marczinzik, *Tor and Ext vanishing results for commutative
  Artinian rings*, arXiv:2608.09701v1,
  `source/Mainfilenew_revised_1_.tex`, lines 1122--1142 explicitly give
  Yamagata's implication to uniform finite-vanishing versions of both
  Tachikawa conjectures in the commutative local case. The official
  arXiv page still lists v1 as the only version. This is a clear
  antecedent for the finite-range viewpoint; that implication is not
  claimed as a new idea here.

There is an important scope difference in the sources. The assertion
labelled (YC) in arXiv:1706.08301v1, lines 839--844, bounds only algebras
already having finite dominant dimension. That weaker formulation does
not by itself exclude a Nakayama counterexample. This note uses claim 65's
non-self-injective version, as also stated by Marczinzik and by
Bohmler--Marczinzik. No equivalence for the finite-dominant-dimension-only
version is silently inferred: in (1), finite d need not make domdim E finite.

Targeted current searches for Yamagata, Morita algebras, reductions,
uniform ARC and finite Tachikawa tests did not locate (1), the reverse
Morita-to-general implication, or the four-way equivalence. The checked
sources supply their classical ingredients, and the recent commutative
paper supplies the stated finite-vanishing antecedent. This is a bounded
novelty check, not proof of absence from the literature or a completed
forward-citation audit. Count the new reductions as proved/agent and
potentially new, not proved/literature or publication-certified.

## Canonical implications

Strengthen claim 27 by its finite-range Ext comparison. Strengthen
claim 65 by the quantitative Morita reduction and the four equivalent
uniform assertions. Preserve YamDom=>C, its known classes, and the lack
of a proved connection to FDC. No conjecture is resolved, no direct C
campaign is resumed, and no algebra computation or data output is used.
