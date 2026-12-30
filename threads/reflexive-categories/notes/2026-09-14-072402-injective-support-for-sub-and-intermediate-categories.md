# First two injective terms for Sub and intermediate reflexive categories

Date: 2026-09-14T07:24:02+09:00
Agent: /root
Status: proved/agent

## Right support and radicals of projectives

Let A be a basic finite-dimensional k-algebra, and E⊆mod A a full
additive summand-closed subcategory containing proj A. In Mod E write

    P_X=E(−,X),       I_U=D E(U,−),
    0→P_X→I_X⁰→I_X¹

for the minimal injective copresentation. Let Σ_r(E) be the set of
indecomposable labels U for which I_U occurs as a summand of one
of these first two terms for some X.

**Theorem 1.** Every I_X⁰,I_X¹ lies in add I_A. In particular the
right support is finite and Σ_r(E)⊆ind(proj A). If E contains rad P
for every indecomposable projective A-module P, then

    Σ_r(E)=ind(proj A).                                (1)

Consequently this holds for E=Sub A, and more generally for every
submodule-closed E containing proj A. The right degree-0,1 support
recovers A itself, up to Morita equivalence.

**Proof of the upper bound.** The fully faithful section
R(N)=Hom_A(−,N)|E sends DA to I_A, and sends X∈E to
P_X. Applying this left exact section to a finite injective
copresentation of X gives 0→P_X→I_A^a→I_A^b. Its minimal first
two injective terms are summands of these finite injectives.
Explicitly, the injective envelope I_X⁰ splits off I_A^a. The
cokernel I_X⁰/P_X then embeds in I_A^b, so its injective envelope
I_X¹ also splits off I_A^b.

**Proof that every projective label occurs.** Fix an indecomposable
projective P. Let S_P=P_P/rad_E(−,P) be the corresponding simple
right E-module. A map X→P is a retraction exactly when it is
surjective, since P is projective. Since P has a unique maximal
submodule rad P, its non-retractions are exactly the maps factoring
through rad P. Thus, when rad P∈E, there is a projective resolution

    0→P_{rad P}→P_P→S_P→0.                            (2)

If rad P=0, then S_P=P_P and Hom_E(S_P,P_P)≠0, so I_P occurs
in I_P⁰ (the superscript denotes the resolution term here).
If rad P≠0, apply Hom_E(−,P_{rad P}) to (2). The identity of
rad P gives a nonzero element of

    Ext¹_E(S_P,P_{rad P}).

Indeed, its vanishing would mean that id_{rad P} extends to a map
P→rad P splitting the inclusion, impossible for an indecomposable P
with a nonzero proper radical. Hence I_P occurs in I¹_{rad P},
the degree-one term of the minimal resolution of P_{rad P}. Standard injectives
I_U have essential simple socle S_U, and differentials in minimal
injective resolutions kill these socles. This justifies the support
interpretation of the Hom and Ext¹ tests and proves (1).

## Concrete finite-type formula

Suppose E=add M, with A⊕rad A∈add M, and put Γ=End_A(M).
Take a minimal injective resolution of the right regular Γ-module:

    0→Γ→I⁰→I¹→⋯.

Let J be a basic additive generator of add(I⁰⊕I¹). Then

    End_Γ(J) ≅ A,                                    (3)

with A basic; without basic choices the statement is Morita equivalence.
Indeed, evaluation at M identifies Mod E with Mod Γ. The first two
terms of the regular Γ-module combine the support of all representables,
since M is an additive generator of E. By (1), J corresponds to
⊕_{P∈ind(proj A)} D E(P,−). Dual Yoneda identifies its endomorphism
algebra with End_A(⊕P)=A, without an opposite under our conventions.

Thus if Sub A has finite additive type and M is its additive generator,
formula (3) is a literal first-two-injective-terms recovery formula.
The result also applies to M=A⊕rad A and to the classical choice of
an additive generator of mod A when A is representation-finite.
No projectivity assumption on I⁰ or I¹ is needed.

## Two-sided support of intermediate reflexive categories

**Theorem 2.** Suppose instead

    proj A⊆E⊆ref A.

Take the right support above and the corresponding left support
Σ_l(E) from the first two minimal injective terms of all P^X=E(X,−).
Then, as labels of indecomposable projective A-modules,

    Σ_r(E)∪Σ_l(E) = {e_iA : i∈K(A)},                 (4)

where K(A) is the two-sided degree-0,1 support of claim 16.
In particular the endomorphism algebra of the sum of these labels
is the canonical reflexive minimum of A, for every such E.

**Proof.** The right upper-bound argument applies. On the left,
algebra duality identifies Eᵒᵖ with a full subcategory of ref Aᵒᵖ
containing its projectives, so the analogous finite copresentations
hold. Thus E satisfies the finite injective-support hypothesis.

Let e=e_{K(A)}. The natural reflexive equivalence ref A→ref eAe
is fully faithful on E. Duality gives full faithfulness on the
opposite side as well. The section argument now gives copresentations
of all representables on both sides using only labels in add eA.
Therefore Σ=Σ_r(E)∪Σ_l(E) is a subset of {e_iA:i∈K(A)}.

Put G=⊕Σ and B=End_A(G). The finite-support embedding proof of
claim 34 identifies E with a full subcategory between proj B and
ref B. Claim 24 then gives ref A≃ref B. Since B is a corner of
the basic minimum eAe, it has at most as many simples as eAe.
By claim 17 every algebra reflexively equivalent to A has at least
that many simples. Hence the subset Σ must contain every label of
eA, proving (4).

This argument uses only the embedding part of claim 34. It does not
assume that E is complete under ref_fp or ref_lf.

## Consequences for the assignments

For mod A and Sub A, right-side I⁰,I¹ alone recover A by Theorem 1.
For GP A and for the n-torsionfree categories TF_n(A), n≥2,
Theorem 2 shows that the union of the two degree-0,1 supports
recovers the reflexive minimum. GP⊆ref follows from the complete
resolution characterization; checked background is Ringel–Zhang,
*Gorenstein-projective and semi-Gorenstein-projective modules*,
[arXiv:1808.01809v4](https://arxiv.org/abs/1808.01809v4), local
`arxiv-source.tex` lines 367–371. The support equality (4) is the
agent proof above, not a result attributed to that source.

By claim 45, the reflexive minimum need not preserve GP. Thus the
same two-sided support recipe is available for GP, but its output
need not be a GP-equivalent algebra. It cannot serve unchanged as a
minimum theorem for that assignment. No uniform higher-degree
replacement has been established here. Ordinary higher syzygies
must not be silently identified with n-torsionfree modules; Theorem 2
applies to them only when they are known to lie in ref A.

## Canonical implications

The first two injective terms do recover A intrinsically for Sub A,
and the weaker radical-inclusion hypothesis suffices. All full
intermediate reflexive categories have exactly the same two-sided
degree-0,1 support, namely the reflexive minimum labels. This
explains both the applicability and the limitation of the recipe
for GP and higher torsionfree assignments.
