# Coherent intermediate completion rules and maximality of ref

Date: 2026-09-14T15:03:15+09:00
Agent: /root
Status: proved/agent; classical categorical background identified separately

## Scope

The owner asks whether naturally homological idempotent assignments between
proj and ref admit a general theory, and whether ref is their largest member.
This note proves a structural framework and a uniform obstruction to isolated
Ext-degree tests. It does not enumerate all natural homological conditions or
claim that idempotence alone implies the coherence axiom below.

All categories are essentially small, Hom-finite, additive and idempotent
complete over k. Module categories and conjugates use the thread's conventions.
Selections are full, replete, additive and summand-closed, invariant under
k-linear equivalence and its induced equivalence of module categories.

## A substantive maximality property

For a full embedding j:C→E define

    h_X=E(j−,X),    h^X=E(X,j−).

Assume both are finitely presented C-modules on their respective sides for
every X∈E. Say j is dense and codense when both restricted Hom functors

    E→Mod C,       X↦h_X,
    Eᵒᵖ→Mod(Cᵒᵖ), X↦h^X

are fully faithful. These are categorical conditions on the embedding, with
no reflexivity assumption.

**Proposition 1 (claim 49, recalled).** Such an embedding factors, by X↦h_X, as a full embedding
E→ref_fp C extending Yoneda. Conversely every full additive summand-closed
subcategory C⊆E⊆ref_fp C has these properties. Consequently ref_fp C is
the largest enlargement with these two-sided recovery and finiteness
properties, under compatible full embeddings over C.

**Proof.** Density and fullness of j give

    Hom_C(h_X,P_c)≅E(X,jc)=h^X(c).

Thus h_X*≅h^X. Codensity gives

    Hom_{Cᵒᵖ}(h^X,P^c)≅E(jc,X)=h_X(c).

These are the evaluation maps, so h_X≅h_X**. Both finiteness conditions
hold by hypothesis. Density proves full faithfulness of the factorization.
For the converse, the first restricted Hom functor is the inclusion into
Mod C and the second is algebra duality followed by the opposite-side
inclusion. Both are fully faithful on reflexives. Their values have the
required finite presentations by definition of ref_fp.

The factorization is unique up to natural isomorphism among full embeddings
over C: evaluation of any such image against each P_c recovers E(jc,X).
∎

This explains the upper endpoint without imposing the condition E⊆ref in
advance. It is not a statement that ref is largest among arbitrary
idempotent assignments with unrelated embeddings or finiteness conventions.
The primary record of this maximality theorem remains the
[two-sided density note](2026-09-14-075242-two-sided-density-and-the-auslander-comparison.md).

The categorical mechanism is classical Isbell adequacy. Avery–Leinster,
*Isbell conjugacy and the reflexive completion*, arXiv:2102.08290v2,
`references/items/arxiv/2102.08290v2/source/icrc6_bis.tex`, lines
1883–2049, proves the ordinary Set-valued small-adequate universal property.
Their lines 229–236 explicitly restrict the later sections to Set. Proposition
1 above supplies the k-linear, two-sided-finitely-presented adaptation
directly; the exact fp statement is not attributed to their printed theorem.

## The restriction axiom

Let T be an equivalence-invariant selection with

    proj C⊆T(C)⊆ref_fp C.

Identify C with its representables. Impose the following additional condition:

    If C⊆U⊆T(C), then restriction sends T(U) into T(C).       (R)

Here U is full, additive and summand-closed, and restriction is along C→U.
For reflexive modules it is already fully faithful: the conjugacy calculation
in the
[higher-completion note](2026-09-14-081316-higher-reflexive-completions-and-finite-maxima.md#restriction-and-a-finite-degree-ext-comparison)
identifies a reflexive U-module H with

    Hom_C(−,F)|U,    F=H|C∈ref_fp C,    H*|C≅F*.            (1)

Condition (R) asks that the extra homological conditions survive this
restriction. It applies to all intermediate U, not just U=T(C).

**Theorem 2.** Every selection satisfying (R) is idempotent through Yoneda.
These selections are closed under arbitrary pointwise intersections, with
smallest member proj and largest member ref_fp. Each has canonical maximum
representatives; finite additive type gives a maximum algebra and the usual
finite corner reduction. If T≤S pointwise for two such selections, then

    T(S(C))≃S(C).                                          (2)

**Proof.** Take U=T(C). For H∈T(U), (R) gives F=H|C∈U, and (1) makes
H the representable U(−,F). All representables belong to T(U), proving
idempotence and the Yoneda assertion.

For T=⋂_α T_α, an intermediate U⊆T(C) lies in every T_α(C). An object
of T(U) lies in every T_α(U), so its restriction lies in every T_α(C).
Thus (R) holds. The empty intersection is ref_fp C. This top selection
satisfies (R) by (1); the bottom proj satisfies it because U=proj C.
These are pointwise statements about selections; no universe-sized lattice
of all assignments is needed.

For (2), use T(S(C))⊆S(S(C))=proj S(C), where equality denotes the
Yoneda identification furnished by idempotence. The reverse inclusion of
representables is automatic. Finally every representative embeds into its
completion via Yoneda. In finite type, the image of its regular object is a
summand of a finite sum of a generator G, so its basic algebra is a corner
of End(G). ∎

Equation (2) is absorption in the stated order. It neither gives the
opposite-order identity nor implies that pointwise containment orders all
the equivalence relations obtained from the values.

## Composition of allowed enlargements

There is an equivalent interpretation of (R). A two-sided finitely presented
dense and codense full embedding j:C→U is T-allowed if every restricted
module U(j−,X) belongs to T(C). Then

    (R) ⇔ composites of T-allowed embeddings are T-allowed. (3)

For the forward implication, identify U with a subcategory of T(C) by
Proposition 1. For a second allowed embedding U→V, the modules V(−,X)|U
belong to T(U). Their restrictions to C belong to T(C) by (R), proving
that the composite is allowed. For the converse, C→U and U→T(U) are
allowed whenever C⊆U⊆T(C). Closure under composition says exactly that
each object of T(U) restricts into T(C).

Equivalently, one can specify classes of such embeddings which contain
equivalences, are invariant under equivalence of embeddings, are closed under
composition, and have the following property for every fixed C: their allowed
full subcategories of ref_fp C are closed under passing to intermediate
subcategories and under taking the additive summand-closure of unions.
Taking the union of all allowed subcategories gives T(C). It is again allowed
and recovers the class of embeddings; (3) gives (R). Conversely any selection
satisfying (R) gives precisely such a class. The union is taken inside the
essentially small ref_fp C, so it has the stipulated size. This is a structural
description of coherent rules, not a list of homological formulas for them.

## Why the existing homological examples satisfy (R)

For Ψ_{p,q}, objects of U have vanishing right Ext in degrees 1,...,p
and left Ext in degrees 1,...,q. Restrict a projective U-resolution of H.
The restricted terms have those same vanishings. The finite-degree comparison
then identifies Ext_U^i(H,P_c^U) with Ext_C^i(H|C,P_c) through degree p,
and similarly on the left through q. This proves (R).

For Θ, a finite projective U-resolution restricts to a finite resolution by
perfect C-modules. Its end module is perfect over C. The opposite-side
argument applies to H*, since left U-projectives restrict to duals of
objects of U. This proves (R), including the separate versions imposing
perfection only on the right or only on the dual. No uniform projective
dimension bound is required.

The intersection theorem now proves (R) and idempotence for arbitrary
combinations of these rules. This separates two verifiable mechanisms:
comparison of initial Ext ranges, and substitution of finite resolutions.
The individual comparison and restriction proofs are contained in claims 38
and 61's evidence. They do not claim that fixed projective-dimension bounds,
arbitrary degree patterns, or arbitrary homological predicates satisfy (R).

## Isolated higher Ext degrees fail idempotence

For every d≥2 define the algebra-only assignment

    Z_d(A)={X∈ref A : Ext_A^d(X,A)=Ext_{Aᵒᵖ}^d(X*,A)=0}.

There is an analogous category assignment testing Ext into all representables.
These are natural additive summand-closed subcategories containing projectives,
but none is idempotent on the full domain.

**Proposition 3.** For each d≥2 there is a finite-dimensional A such that
Z_d(A) has 4d indecomposables and Z_d(Z_d(A)) has 4d+1.

**Proof.** Put r=2d+1 and R=k(1→⋯→r)/J². Write S_j for its simples
and Q_j=[S_j/S_{j+1}] for its projective-injectives. Let

    M=R⊕S_1,    A=End_R(M),    H=Hom_R(M,−).

The generator-cogenerator equivalence identifies ref A with mod R. The
[exact distance formula](2026-09-14-133944-no-least-symmetric-higher-representatives.md#a-distance-formula-for-all-higher-conditions)
shows that, for 1<j<r, the only nonzero positive right and dual Ext degrees
of H(S_j) into the regular modules are r−j and j−1, respectively. These
equal d precisely when j=d+1. Thus H identifies Z_d(A) with

    E=add({Q_1,...,Q_{r−1}} ∪ {S_j:1≤j≤r, j≠d+1}).

Let G be the sum of these indecomposables and Γ=End_R(G), so E≃proj Γ.
Now every indecomposable R-module except S_{d+1} belongs to add G. Its
nearest selected simple labels are d and d+2. The same formula says that
H_G(S_{d+1}) has right and dual positive Ext only in degree one. Therefore
it belongs to Z_d(Γ) for d≥2. All other indecomposable reflexives are
projective over Γ, so Z_d(Γ)=ref Γ≃mod R. Since mod R has 2r−1=4d+1
indecomposables, the two values have the asserted different sizes. ∎

The proof works over every field and is symbolic, using the earlier proved
formula rather than a new computation. It refutes the idea that any chosen
Ext-vanishing condition on reflexives automatically defines a completion.
It does not prove that initial intervals are the only possible Ext patterns.

## What is classified and what is not

Proposition 1 identifies the largest category compatible with two-sided
finitely presented recovery. Theorem 2 and (3) organize a broad class of
idempotent intermediate rules by composition of allowed enlargements and
give closure under intersections. They include all homological operations
proved so far. No theorem here identifies all idempotent selections with
this stronger class.

A precise remaining classification problem is to fix the permitted tests:
right and dual Ext-vanishing degree sets, together with optional perfection
conditions on either side. Determine which such formulas satisfy (R), and
which merely give idempotent assignments. Initial intervals pass, isolated
degrees d≥2 fail, and perfection can be combined with passing rules. A
classification of the remaining degree patterns has not been established.
Existence of least representatives is an additional property: the symmetric
counterexamples satisfy (R) and still have no least algebra representative.

## Canonical implications

The completion theory has a common composition/restriction mechanism, with
proj and ref_fp as its endpoints and arbitrary intersections remaining inside
the theory. The maximality of ref_fp has an intrinsic two-sided density
formulation and an identified Isbell background. Isolated higher Ext tests
give uniform counterexamples to unrestricted idempotence. This is a proved
framework and an obstruction, not a completed classification of all natural
homological operations or a new authorized standalone program.
