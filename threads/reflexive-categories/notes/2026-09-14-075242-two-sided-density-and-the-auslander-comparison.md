# Two-sided density and the Auslander comparison

Date: 2026-09-14T07:52:42+09:00
Agent: /root
Status: proved/agent for the proposition; checked literature and interpretation
distinguished below.

The owner redirects attention from GP categories themselves to the mechanism
behind reflexive completion, its extrema, the comparison with mod, and natural
higher extensions retaining this package.

## Intrinsic maximality

All categories are essentially small, Hom-finite, additive, idempotent-complete
k-categories. Put Ψ(C)=ref_fp C, requiring both F and F* finitely presented.
Write P_X=C(−,X), F*(X)=Hom_C(F,P_X), and mod₁ for finitely presented
modules. No exact structure is chosen.

Let i:C→D be fully faithful. For X∈D put

    N_X=D(i−,X),       Q_X=D(X,i−).

Suppose both functors N:D→Mod C and Q:Dᵒᵖ→Mod(Cᵒᵖ) are fully
faithful and all N_X,Q_X are finitely presented. These are k-linear density
and codensity, together with finite-presentation conditions.

**Proposition.** There is a fully faithful functor D→Ψ(C), X↦N_X,
extending Yoneda on C, unique up to natural isomorphism among fully faithful
extensions with this restriction. Yoneda C→Ψ(C) itself satisfies the
hypotheses. Thus Ψ(C) is the largest such extension in this specified sense.

**Proof.** Full faithfulness of N and Q gives respectively

    N_X*(c)=Hom_C(N_X,P_c)
           =Hom_C(N_X,N_{ic})≅D(X,ic)=Q_X(c),
    Q_X*(c)=Hom_{Cᵒᵖ}(Q_X,P^c)
           =Hom_{Cᵒᵖ}(Q_X,Q_{ic})≅D(ic,X)=N_X(c).

These maps come from composition and identify canonical evaluation
N_X→N_X** with an isomorphism. Both presentations are assumed, so N_X∈Ψ(C).
The resulting functor is fully faithful by hypothesis. If T:D→Ψ(C) is
another fully faithful extension, Yoneda gives naturally

    (TX)(c)≅Hom_{Ψ(C)}(P_c,TX)≅D(ic,X)=N_X(c),

proving uniqueness. For C→Ψ(C), the two restricted Yoneda functors are
the inclusion F↦F and the duality F↦F*. These are fully faithful and
their values are finitely presented by definition. ∎

This is a universal property for specified embeddings, not a reflector or
functoriality assertion for arbitrary k-linear functors. It does not say
arbitrary intermediate categories preserve Ψ; claim 40's presentation
criterion remains necessary.

## Checked literature and algebraic content

Avery–Leinster, *Isbell conjugacy and the reflexive completion*,
arXiv:2102.08290v2, source `icrc6_bis.tex`, lines 290–375 defines enriched
conjugacy and lines 955–1027 its reflexive invariant part. Over vector spaces
this conjugacy is exactly F*=Hom_C(F,C). Lines 1431–1437 and 1584–1586
define density, codensity and adequacy; lines 1880–2028 characterize their
reflexive completion by a largest-extension property. Lines 1423–1428
explicitly restrict that later discussion to unenriched categories.
The proposition above therefore supplies the k-linear, finitely presented
version directly rather than attributing that precise scope to the paper.

The finite algebra minimum requires the additional two-sided degree-0,1
support theorem (claims 16–17). It does not follow formally from conjugacy.
Claim 41 excludes minima in general Hom-finite equivalence classes.

## Module categories and higher Auslander correspondence

For a finite-dimensional algebra A and generator-cogenerator M, put
Γ=End_A(M). The equivalence

    Hom_A(M,−):mod A ≃ ref Γ

is checked in Hanihara, *Reflexive modules and Auslander-type conditions*,
arXiv:2412.19625v1, `source/reflexive.tex`, lines 702–728 (the
Morita–Tachikawa statement and proposition labelled `mt`). Taking M=A⊕DA
gives a finite algebra representative for mod A. Claim 38 then shows that
mod A is Ψ-complete. For representation-finite A and an additive generator
M of mod A, the classical Auslander algebra satisfies

    proj Γ ≃ mod A ≃ ref Γ.

This does not make A↦mod A an idempotent functor-category operation or
give nontrivial Morita classes with equivalent module categories: the
nontrivial reflexive class here consists of the endomorphism algebras Γ.

Hanihara's ensuing example, lines 731–740, states the same equivalence for
an n-Auslander algebra associated to an n-cluster-tilting module M.
Under it proj Γ corresponds to add M. Higher Auslander correspondence
therefore refines the distinguished subcategory within the same completion
mod A, without replacing ref by a higher torsionfree category.

## Higher scope and canonical implications

The mechanism suggests studying two-sided reconstruction and its embeddings
before choosing another module-class assignment. Extra ambient Ext vanishing
is not automatically preserved by reflexive enlargement (claims 20, 25–26).
Merely requiring more finite stages of a projective resolution cannot produce
a new equivalence of finite-dimensional algebras: all their finite-dimensional
modules have such finite stages.

No higher hierarchy with the same unpointed equivalences, idempotence and
minimum properties is established here. Derived or higher conjugacy is a
possible direction, with finiteness and extrema still to be formulated.
GP-specific minimum questions are not the current owner target. The new
proposition supplies the embedding universal property and the comparison
explains how classical and higher Auslander correspondence fit within Ψ.
