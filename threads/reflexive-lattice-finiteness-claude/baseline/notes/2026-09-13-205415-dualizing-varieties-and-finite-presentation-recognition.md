# Dualizing varieties and finite-presentation recognition

Date: 2026-09-13T20:54:15+09:00
Agent: /root
Status: proved/agent for the assembled assertions; classical inputs checked below

The owner asks whether ref A is a dualizing k-variety and whether working
with dualizing varieties improves the preceding recognition theorem.
The first answer is negative in general. Within dualizing varieties,
recognition has a cleaner finite-presentation formulation.

## Classical input and conventions

Categories are essentially small, Hom-finite, additive, idempotent complete
and k-linear. A dualizing k-variety C is one for which pointwise vector
space duality induces D:(mod C)^op ≃ mod(C^op). Here mod means finitely
presented functors; Mod means all functors. This duality is distinct from
conjugacy F∨(X)=Nat(F,C(−,X)).

Checked source: Yasuaki Ogawa, *Recollements for dualizing k-varieties
and Auslander's formulas*, arXiv:1703.06224v1, subsequently Applied
Categorical Structures 27(2) (2019), 125–143, DOI
10.1007/s10485-018-9546-y. Versioned source:
`references/items/arxiv/1703.06224v1/source/arxiv-source.tex`.

- Lines 287–299 give the definition, exact abelianity of both finitely
  presented functor categories, weak kernels and weak cokernels, and
  injective hulls/projective covers. The source attributes the foundational
  statements to Auslander–Reiten.
- Lines 305–327 define approximations and state that a functorially finite
  subcategory of a dualizing variety is dualizing, citing
  Auslander–Smalø, Theorem 2.3, and Iyama, Proposition 1.2.
- Lines 547–548 identify injectives in mod C as D C(X,−).

The definition and exact abelianity were also checked in Xiao-Wu Chen
and Jue Le, *A note on morphisms determined by objects*,
arXiv:1311.1854v1, local `source/arxiv-source.tex`, lines 147–177.
Its Lemma 2.2, lines 199–213, says that on either side finitely presented
is equivalent to finitely generated and finitely cogenerated for a
dualizing variety.

## When a module subcategory is dualizing

**Proposition.** Let A be finite-dimensional and X a full additive,
summand-closed subcategory of mod A containing proj A. Then

    X is a dualizing k-variety
    ⇔ X is functorially finite in mod A.                 (1)

The reverse implication is the classical inheritance theorem, since
mod A is dualizing. Here is a direct proof of the forward implication;
no resolving or extension-closure assumption is needed.

Suppose X is dualizing. For any M∈mod A, take a finite projective
presentation P₁→P₀→M→0. Restriction to X gives

    0→Hom_A(M,−)|X→X(P₀,−)→X(P₁,−).

Because mod(X^op) is an exact abelian subcategory of Mod(X^op), the
kernel is finitely presented, hence finitely generated. An epimorphism
from X(X₀,−) onto that kernel corresponds by Yoneda to a left
X-approximation M→X₀. Thus X is covariantly finite.

For the other side take an injective copresentation 0→M→Q⁰→Q¹.
Every finite injective right A-module is of the form D Hom_A(P,A)
for a finite projective P. Projectivity gives naturally

    Hom_A(−,D Hom_A(P,A))|X ≅ D X(P,−).

The right side is finitely presented because X is dualizing. The kernel
of the induced map for Q⁰→Q¹ is Hom_A(−,M)|X and is finitely
presented by exact abelianity of mod X. It is therefore finitely
generated, giving a right X-approximation. This proves (1).

In particular ref A is dualizing precisely when it is functorially
finite in mod A. This property, despite this ambient description, is
preserved by abstract k-linear reflexive equivalences.

Finite additive type always gives the property. For self-injective A,
ref A=mod A, so it also holds without finite representation type.

## The negative example remains decisive

The [six-dimensional example](2026-09-13-202907-reflexive-category-without-weak-kernels.md)
has

    R=k[x,y,z]/(x²,y²,yz,z²),
    ref R=Gproj R,
    mod(ref R) not abelian.

Consequently ref R is not dualizing. This uses the already recorded
symbolic identification and Takahashi's checked Theorem 37, rather than
a new computation. In particular even an extension-closed Frobenius
reflexive category need not be a dualizing variety. The ordinary algebra
duality (ref A)^op≃ref(A^op) does not imply the pointwise D-duality on
finitely presented functor categories required here.

## Recognition inside dualizing varieties

Write h_X=C(−,X), h^X=C(X,−). For indecomposable P put

    S_P=h_P/rad_C(−,P),       S^P=h^P/rad_C(P,−).

These simples are finitely presented: each is finitely generated and
embeds into its standard injective D h^P or D h_P, hence is finitely
cogenerated; the Chen–Le criterion above applies.

Define Σ(C) as the set of indecomposable labels P for which some X
and some j∈{0,1} satisfy

    Ext^j_mod C(S_P,h_X)≠0
    or Ext^j_mod(C^op)(S^P,h^X)≠0.                       (2)

Conjugacy sends finitely presented functors to finitely presented
functors on the opposite side: conjugating a finite presentation
expresses F∨ as the kernel of a map of covariant representables,
and mod(C^op) is exact abelian. Thus define ref_fp C simply by
F∈mod C and invertible evaluation F→F∨∨.

**Theorem.** For a nonzero dualizing k-variety C,

    C≃ref A for a finite-dimensional algebra A
    ⇔ ref_fp C=proj C and Σ(C) is finite.               (3)

When these hold, End_C(⊕_{P∈Σ(C)}P) is the canonical minimal basic
algebra, and C(⊕_{P∈Σ(C)}P,−) is a reflexive realization.

This is an assembled agent consequence of the
[finite-support theorem](2026-09-13-203841-finite-injective-support-and-realization.md),
with two additional arguments that remove its convention caveats.

First, every finitely presented functor on a dualizing variety admits
an injective copresentation by finite sums of the standard injectives:
dualize a projective presentation of its pointwise D-dual. These standard
injectives are injective in the large Mod category as well. Passing to
minimal injective terms retains direct summands, so the first two terms
of every representable are finite standard sums. The standard injectives
are the injective hulls of the displayed simples, and differentials in
minimal resolutions annihilate socles. Thus (2) is exactly their support.
Ext computed in mod C agrees here with Ext in Mod C, since these
injective resolutions serve in both categories. Consequently finiteness
of Σ(C) is equivalent to the whole earlier injective-support axiom (FI).

Second, under (FI), put G=⊕Σ(C) and B=End_C(G). The earlier proof
gives a fully faithful H:C→ref B and an equivalence

    ref_lf C≃ref B,
    M↦R(M),       R(M)(X)=Hom_B(HX,M).

For finite reflexive M, dualizing a projective presentation of M*
gives a copresentation 0→M→P⁰→P¹ by finite projective B-modules.
The left exact R sends each P^i to a representable, since
proj B=H(add G). Hence R(M) is a kernel of a map of representables,
so it is finitely presented by exact abelianity of mod C. Its conjugate
is finitely presented by the conjugacy argument above. Therefore

    ref_lf C=ref_fp C                                  (4)

under these hypotheses. Equation (4) closes exactly the gap that was
left in the previous general recognition argument, and proves (3).

In fact this particular gap closes under (FI) whenever C has both weak
kernels and weak cokernels; dualizing is used additionally to turn (FI)
into the simple finite-support condition (2).

## Dualizing alone does not impose the needed finiteness

Let C be the category of finitely supported families (V_n)_{n≥1} of
finite-dimensional k-vector spaces, with componentwise maps. It has
pairwise orthogonal indecomposables E_n with End(E_n)=k.
Finitely presented functors are exactly finitely supported families of
finite-dimensional vector spaces, so pointwise D preserves them. Every
such functor is projective and representable. Consequently C is dualizing
and ref_fp C=proj C.

Nevertheless Σ(C) consists of all E_n, since h_{E_n}=S_{E_n} has
nonzero degree-zero self-Hom. Thus Σ(C) is infinite and (3) excludes
a finite-dimensional realization. Directly, in any ref A the regular
module is an object G with Hom(G,X) nonzero for every nonzero X.
Every object of this C has finite support and misses some E_n, so no
such G exists.

## Canonical implications

The dualizing subclass of reflexive categories is precisely the subclass
functorially finite in its finite module realizations. The six-dimensional
Frobenius counterexample excludes making dualizing a universal axiom.
Within dualizing varieties the original finite-presentation language is
valid, and finiteness of the intrinsic simple Ext support in degrees 0,1
is exactly the extra condition needed for realization. This does not
claim equivalence of locally finite and finitely presented reflexivity
for arbitrary dualizing varieties without the finite-support condition.
