# Localization preserving representables

Date: 2026-09-14T00:03:57+09:00
Agent: /root
Status: proved/agent, with the classical Auslander formula checked in literature

## The general mechanism

Let E be an essentially small additive k-linear category and M=Mod E.
A localizing subcategory means a Serre subcategory closed under arbitrary
coproducts. Its Gabriel quotient q:M→M/T has a fully faithful right
adjoint s. An object F lies in the image of s exactly when

    Hom_E(T,F)=Ext¹_E(T,F)=0 for every T∈T.             (1)

These are called T-local objects. For completeness, the unit F→sqF
has kernel and cokernel in T. The Hom vanishing kills the kernel;
the Ext vanishing splits the resulting short exact sequence. Since
sqF admits no nonzero map from T, the cokernel must then vanish.
Conversely a local object has the stated Hom vanishing by adjunction;
any extension of T by it splits by applying q and the adjunction.

There is a largest localizing subcategory T_E such that q restricted
to the representables is fully faithful. This construction needs no
Hom-finiteness, finite injective support, or chosen exact structure on E.

Here is an intrinsic construction and proof. Take minimal injective
copresentations

    0 → P_X → J_X⁰ → J_X¹

in Mod E: J_X⁰ is the injective envelope of P_X and J_X¹ is the
injective envelope of J_X⁰/P_X. Define

    T_E = {T : Hom_E(T,J_X⁰)=Hom_E(T,J_X¹)=0 for all X}. (2)

Because the J's are injective, this class is closed under subobjects,
quotients, extensions and coproducts. Thus it is localizing. The
copresentations show that every P_X satisfies (1).

Conversely, suppose U is localizing and every P_X is U-local.
The injective envelope J_X⁰ admits no nonzero map from U: the image
of such a map would belong to U and meet P_X nontrivially, contradicting
Hom(U,P_X)=0 and the Serre property. The exact sequence
0→P_X→J_X⁰→J_X⁰/P_X→0 and Ext¹(U,P_X)=0 show that its cokernel
also admits no nonzero map from U. Passing to its injective envelope
gives the same conclusion for J_X¹. Therefore U⊆T_E.

Finally, q is fully faithful on representables if and only if each
unit P_X→sqP_X is invertible: by adjunction the full-faithfulness maps
are exactly the values of these units on all Y∈E. This establishes
the asserted maximal property, without making a choice of generator.

Thus E embeds fully faithfully into the Grothendieck abelian category

    A_r(E) = Mod E / T_E.                              (3)

The universal property asserted here is maximality of the killed
localizing subcategory. No universal property among arbitrary additive
embeddings into abelian categories is asserted.

## Finite support turns the quotient into modules over an algebra

Now suppose E is Hom-finite and idempotent complete, and the J_X⁰,J_X¹
are finite sums of standard injectives D P^U using a common finite set
Σ_r of indecomposable labels. Put G_r=⊕Σ_r and B_r=End_E(G_r).
Dual Yoneda gives

    T_E = {F : F(G_r)=0}.

Evaluation q(F)=F(G_r) is exact, with fully faithful right adjoint

    R(N)(X)=Hom_{B_r}(E(G_r,X),N).

Consequently

    A_r(E) ≃ Mod B_r.

Let I=D P^{G_r}. The finite-dimensional B_r-modules are carried by R
precisely to copres(I), by claim 43. Equivalently copres(I) is the
image under the section functor of the finite-length objects in the
quotient. Thus the earlier copresentation reconstruction is the finite
part of a Gabriel localization.

More generally these evaluation, quotient and section formulas hold
for every G∈E with B=End_E(G) and T_G={F:F(G)=0}. What needs the
support condition is that representables are local, or equivalently
that X↦E(G,X) embeds E fully faithfully into mod B.

Formula (1) explains why degrees zero and one occur. Formula (2)
explains why the first two minimal injective terms detect the largest
allowable kernel of a localization preserving representables.

## Classical Auslander recovery

For E=mod A, the right support is ind(proj A), so G_r can be taken
as A up to additive equivalence. Thus T_E={F:F(A)=0} and (3) is
equivalent to Mod A. On finitely presented functors the kernel is
eff E: a presentation P_X→P_Y→F→0 evaluates at A to
X→Y→F(A)→0, so F(A)=0 exactly when X→Y is epic. Therefore

    mod₁(mod A) / eff(mod A) ≃ mod A.                  (4)

This is Auslander's formula. The section sends N to Hom_A(−,N);
for finite N this is P_N. Moreover I=D P^A=P_{DA}, giving exactly
the projective-injective and copresentation description in claim 43.

Henning Krause, *Deriving Auslander's formula*,
[arXiv:1409.7051v3](https://arxiv.org/abs/1409.7051v3), local source
`references/items/arxiv/1409.7051v3/source/auslander.tex`, lines
421–485, defines effaceability and states the small and large
localization formulas. Lines 344–384 give the localization convention.
Krause's mod means our mod₁. Formula (4), with this translation, is
proved/literature; the maximality argument above is proved/agent.

## Reflexive recovery and the role of the other side

For E=ref A with the object A specified, the same quotient gives

    Mod E / {F:F(A)=0} ≃ Mod A,
    R(N)=Hom_A(−,N)|E.

Representables correspond to the finite reflexive A-modules. Neither
E nor mod₁ E needs to be abelian for this statement.

For intrinsic minimum recovery, apply the support construction both
to E and to Eᵒᵖ, obtaining Σ_r and Σ_l. Their union determines
G=⊕(Σ_r∪Σ_l). Restriction to add G on both sides has section units
invertible on all representables. Full faithfulness on both sides
then gives the evaluation-compatible identifications

    E(G,X)* ≅ E(X,G),       E(X,G)* ≅ E(G,X).

These are the reflexivity and double-centralizer mechanism from
claim 34. When E is a realizable maximum, End_E(G) is its minimum
algebra and the finite section image is copres(D P^G).

The right maximal quotient alone must not be identified with this
two-sided construction. Enlarging G from G_r to G shrinks the
localizing kernel. The additional requirement is preservation of
representables on the opposite side with the same full subcategory
add G. Under finite support, this is exactly what forces the union
Σ_r∪Σ_l; the opposite-side support argument applies independently.

## Canonical implications

Claim 43's reconstruction is a finite section of a Gabriel localization.
The first-two-injective-term construction has the intrinsic maximality
property (2)–(3), even without finite support. In the classical case
this is Auslander's formula. In the reflexive case one coordinates
the two sides before taking the finite algebra quotient. This does
not identify the one-sided and two-sided minima, or replace the
realization criterion of claim 34.
