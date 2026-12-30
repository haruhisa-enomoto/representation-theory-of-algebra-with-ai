# Bimodule reflexivity and independent minima on the two sides

Date: 2026-09-14T09:52:17+09:00
Agent: /root
Status: proved/agent, with classical relative-reflexivity background identified below

## Scope

The owner authorizes changing the assignment as well as continuing the
T₃ question, seeking a natural theory with simple completion and minimum
properties. Here the input is a finite faithfully balanced bimodule,
rather than an algebra alone. The assigned category is defined by ordinary
evaluation into that bimodule, independently of any corner operations.
It contains ordinary reflexivity and the whole module category as special
cases. Independent degree-0,1 cuts give a canonical minimum in one step.

The construction changes the kinds of representatives. It does not settle
the T₃ minimum problem or give a new invariant of an algebra without
specifying a coefficient bimodule. Its completed additive categories are
exactly the ordinary algebra-realizable reflexive categories.

All algebras, bimodules and modules are finite-dimensional over a field k.
Modules are right modules unless stated otherwise. Endomorphism rings
multiply by composition. Equivalences are k-linear; no exact structure or
abelianness is assumed. In functor categories use P_X=E(−,X), P^X=E(X,−)
and module Hom, with mod₁ for finite presentation.

## The assignment and its two examples

Let _B U_A be faithfully balanced, meaning that the action maps

B→End_A(U),    Aᵒᵖ→End_{Bᵒᵖ}(U)

are isomorphisms. For a right A-module M and a left B-module N put

M^∨=Hom_A(M,U),    N^∨=Hom_{Bᵒᵖ}(N,U).

Define ref_U(A) by invertibility of the evaluation M→M^∨∨. The
analogous left category is denoted ref_U(Bᵒᵖ). Conjugacy restricts to
a duality between these categories: the adjunction identities show that
the conjugate of a reflexive object is reflexive. Faithful balancedness
puts the regular modules in the corresponding categories. It also puts
U on both sides in them.

The examples are

ref_{_A A_A}(A)=ref A,    ref_{_A DA_A}(A)=mod A.            (1)

The second uses ordinary finite-dimensional k-duality. Relative
reflexivity is classical: Ma–Sauter call this category cogen¹(U), and
their cogen-k lemma identifies it with invertible evaluation. No novelty
claim is made for the definition or the basic duality.

In E=ref_U(A), let P=A and I=U. Then

A=End_E(P),    B=End_E(I),    U=Hom_E(P,I).                 (2)

The functors E(P,−) and E(−,I) are fully faithful, respectively by the
module realization and by U-duality. Ordinary reflexivity is the
specialization P=I. Allowing P and I to be different is the extension.

## Independent corner theorem

Assume A and B basic. For right A-simples S_i and left B-simples L_j
define

K_A(U)={i : Hom_A(S_i,U)≠0 or Ext¹_A(S_i,U)≠0},
K_B(U)={j : Hom_{Bᵒᵖ}(L_j,U)≠0 or Ext¹_{Bᵒᵖ}(L_j,U)≠0}.

For idempotents e∈A and f∈B selecting vertex subsets, set

A'=eAe,    B'=fBf,    V=fUe.

**Theorem 1.** The two restriction functors M↦Me and N↦fN give
equivalences between the respective U-reflexive and V-reflexive categories
if and only if e retains K_A(U) and f retains K_B(U). Under these
conditions V is faithfully balanced and the equivalences commute with
the conjugate dualities through the natural maps.

**Proof.** Let R_A(N)=Hom_{A'}(Ae,N) be right coinduction, and let
R_B(L)=Hom_{B'ᵒᵖ}(fB,L) be left coinduction. The one-sided localization
lemma identifies the support conditions with the two unit isomorphisms

U≅R_A(Ue),    U≅R_B(fU).                                  (3)

These are bimodule isomorphisms, since the units are natural in U.
Composition series reduce the Hom/Ext¹ tests on all modules annihilated
by the idempotent to the displayed simple tests.

Full faithfulness of R_A, together with (3), gives
End_A(U)≅End_{A'}(Ue). Taking the f corner yields
End_{A'}(V)≅fBf. The symmetric calculation gives
End_{B'ᵒᵖ}(V)≅(eAe)ᵒᵖ. Thus V is faithfully balanced.

Every U-reflexive M is a kernel of a map between finite sums of U:
dualize a finite projective presentation of M^∨ over B. The image of
R_A is closed under kernels and contains U by (3). Hence M≅R_A(Me).
The analogous assertion holds on the left.

For arbitrary finite N over A' and L over B', adjunction and (3) give

(R_A N)^∨ ≅ R_B(Hom_{A'}(N,V)),
(R_B L)^∨ ≅ R_A(Hom_{B'ᵒᵖ}(L,V)).                         (4)

For the first formula, use full faithfulness to replace Hom_A(R_A N,U)
by Hom_{A'}(N,Ue), then use Ue≅R_B(V) and interchange the two Hom
functors. The second formula is symmetric. The resulting evaluation
maps agree with coinduction of the V-evaluation maps. Therefore R_A
and R_B take V-reflexives to U-reflexives and provide inverse equivalences
to restriction. Formula (4), or its restriction, proves compatibility
with duality.

Conversely, full faithfulness of restriction on the objects A and U
in ref_U(A) gives U≅Hom_{A'}(Ae,Ue), which is the first unit in
(3). Full faithfulness on B and U on the left gives the other unit.
The localization lemma proves the two necessary support conditions. ∎

The order here is a pair of independent corners, not a common diagonal
idempotent. No Ext² graph or family of Ext¹ supports of all reflexives
is needed.

## Every such category has an ordinary reflexive realization

**Theorem 2.** For E=ref_U(A) and G=A⊕U, put Γ=End_A(G). Then

Hom_A(G,−):E≃ref Γ.                                       (5)

**Proof.** Let e,f∈Γ be the projections onto A and U, so that
eΓe=A, fΓf=B and fΓe=U. Apply Theorem 1 to the regular Γ-bimodule.
Its right localization unit at e is the tautological isomorphism
Γ≅End_A(G). Its left unit at f is also an isomorphism: it is the
endomorphism identification induced by the U-duality on G∈E,

Γᵒᵖ≅End_{Bᵒᵖ}(Hom_A(G,U)).

Thus the regular Γ context restricts to the U context. The inverse
right equivalence is Hom_A(Γe,−)=Hom_A(G,−), proving (5). ∎

In particular E is Hom-finite and idempotent complete and satisfies
ref_fp E=proj E, as well as the stronger locally finite version, by
the established ordinary reflexive-completion results. This supplies
the same canonical largest category. It does not assert a new collection
of maximum categories: (5) identifies it with the existing collection.

## Intrinsic support and the one-step minimum

For a category E as above, define Σ_R(E) from the labels of the standard
injectives D P^X occurring in the first two minimal injective terms of
all P_Y in Mod E. Define Σ_L(E) similarly using D P_X and the
representables in Mod(Eᵒᵖ). These definitions use E alone, and retain
the two label sets separately.

**Support lemma.** In the U-realization, Σ_R(E) consists exactly of
the projective objects e_iA with i∈K_A(U). The set Σ_L(E) consists
exactly of the objects f_jU with j∈K_B(U).

**Proof.** Evaluation at A has right adjoint
R(M)=Hom_A(−,M)|E. It takes D(Ae_i) to the standard injective
D E(e_iA,−). It preserves the first two minimal injective terms.
Here is the minimality check, needed for equality of supports rather
than just containment.

If M⊆I⁰ is an injective envelope, R(M)⊆R(I⁰) is essential. Every
nonzero subfunctor H⊆R(I⁰) has H(A)≠0 by adjunction; essentiality
of M⊆I⁰ then gives H∩R(M)≠0. Next, coker(R(M)→R(I⁰)) embeds
in R(I⁰/M) and hence in R(I¹). Its evaluation is I⁰/M, essential
in I¹. The same argument makes R(I¹) its injective envelope.

Consequently the right support for each P_M, M∈E, is exactly the
simple Hom/Ext¹ support of M over A. If e retains K_A(U), then U
is e-closed, and every M∈E is e-closed because it is a kernel between
finite sums of U. Thus every such support is contained in K_A(U).
The object U itself gives equality for the union. Apply the same
argument to Eᵒᵖ≃ref_U(Bᵒᵖ); its regular B-object corresponds to U,
and its projectives Bf_j correspond to f_jU. This proves the left
assertion. ∎

Let P₀ and I₀ be basic direct sums of Σ_R(E) and Σ_L(E), respectively.
The two supports may overlap. Set

A₀=End_E(P₀),    B₀=End_E(I₀),    U₀=Hom_E(P₀,I₀).         (6)

**Theorem 3.** Up to Morita equivalence on both sides carrying the
bimodule, (6) is the unique least faithfully balanced bimodule whose
right reflexive category is equivalent to E. It is obtained from any
basic realization _B U_A by the single independent cut

e=Σ_{i∈K_A(U)}e_i,    f=Σ_{j∈K_B(U)}f_j,
(A₀,B₀,U₀)≅(eAe,fBf,fUe).                                (7)

Every other basic realization contains this corner on both sides.
Both numbers of simple modules are simultaneously minimized, and
there is no further proper passing cut of (7).

**Proof.** Theorem 1 makes (7) a realization of E. The support lemma
identifies its two selected objects with the intrinsic P₀ and I₀.
Every other realization contains those same objects, so (6) is a
corner there as well. In (7) the selected objects are already the
whole regular A₀-object and coefficient U₀-object; the support lemma
therefore detects all vertices on each side. No further cut is possible.
Equivalences of E preserve both functor-module support sets, proving
independence and uniqueness. Taking A and B basic translates equality
of the two minimum simple counts into isomorphism of the objects P₀,I₀
and hence of the two algebras and their Hom bimodule. ∎

**All representatives.** More explicitly, all realizations of E are

(End_E(P),End_E(I),Hom_E(P,I)),

where P,I are finite objects with P₀∈add P and I₀∈add I, up to
the indicated Morita equivalence. The functors E(P,−) and E(−,I)
are fully faithful. For example, full faithfulness at P₀ identifies
E(P,X) with Hom_{A₀}(E(P₀,P),E(P₀,X)); this is fully faithful
coinduction since P contains P₀. The other side is symmetric.
This proves faithful balancedness. The units for the cuts to
P₀,I₀ are precisely these full-faithfulness identifications, so Theorem 1
gives E back. Conversely Theorem 3 supplies the two summand conditions
for every realization. Thus arbitrary independent finite enlargements
of the two minimum objects preserve the category.

## How the ordinary minimum and module recovery fit

For the ordinary regular context (A,A,A), the two sets in (7) are the
separate right and left simple degree-0,1 supports of A. Hence

ref A≃ref_{fAe}(eAe),     with left coefficient ring fAf.   (8)

They need not be the same vertex set. Requiring a regular context again
means choosing a single object G=P=I. Such an object must contain both
P₀ and I₀. Its least choice is the basic generator of add(P₀⊕I₀).
The ordinary reflexive minimum is therefore

End_E(basic(P₀⊕I₀)).                                      (9)

This explains the union of the two supports in the original theorem.

For E=mod R, the context (R,R,DR) already has all vertices detected on
both sides in degree zero. Its minimum is therefore (R,R,DR). Here
P₀ is the projective generator and I₀ the injective cogenerator. Formula
(9) gives the basic algebra of End_R(R⊕DR) as the ordinary reflexive
minimum, while the separate objects recover R itself. The two recovery
procedures use the same intrinsic support data with different constraints
on the permitted representatives.

## A nonabelian example with two different minimum algebras

Let Γ=k(1 --a→ 2 --b→ 3 --c→ 4)/(ab), with paths multiplied from
left to right. Its projectives have composition series

P₁=[1/2],    P₂=[2/3/4],    P₃=[3/4],    P₄=[4].

The algebra has global dimension two, so E=ref Γ=proj Γ. This category
is not abelian: the inclusion P₄→P₃ is both monic and epic in proj Γ
but is not invertible. To check epicness, every map P₃→P_j annihilating
P₄ is zero: the only nonzero Hom spaces have targets P₂ and P₃, and
their basis maps do not annihilate P₄.

The right socle detects vertices 2,4; Ext¹(S₃,Γ)≠0 detects 3.
The dual of the resolution P₃→P₂→P₁→S₁→0 is exact in its first
two positions, so the separate right support is {2,3,4}. On the left,
the socle detects 1,2; Ext¹(L₄,Γ)≠0 detects 4, while the dual of
Γe₁→Γe₂→Γe₃→L₃→0 is exact in the first two positions. Thus the
left support is {1,2,4}. Both assertions follow directly from the path
bases; in particular the union is all four vertices.

Put e=e₂+e₃+e₄ and f=e₁+e₂+e₄. The minimum bimodule context is

A₀=eΓe=k(2→3→4),
B₀=fΓf=k(1 --a→2 --bc→4)/(a(bc)),
U₀=fΓe.

As a right A₀-module, U₀≅S₂⊕e₂A₀⊕e₄A₀; its basis in Γ is
a,e₂,b,bc,e₄. Here A₀ is hereditary of dimension six, B₀ is the
radical-square-zero three-vertex path algebra of dimension five, and
both have three simples. Their relative reflexive category is the
nonabelian four-object category proj Γ. The ordinary regular reflexive
minimum remains Γ, with four simples, because it must retain the union
of the two separate supports. All assertions are symbolic over any k.

## A different modification that collapses to Morita equivalence

Remembering the full ambient Ext¹ bifunctor on ref A is too rigid for
a nontrivial intermediate theory. Indeed

proj A={X∈ref A : Ext¹_A(X,Y)=0 for all Y∈ref A}.           (10)

For the nontrivial inclusion, the hypothesis gives Ext¹_A(X,A)=0.
Dualizing 0→ΩX→P→X→0 therefore gives a short exact dual sequence.
Dualizing again and using reflexivity of P and X shows ΩX reflexive.
Now Ext¹_A(X,ΩX)=0 splits the projective cover, so X is projective.
Thus an equivalence of reflexive categories preserving the entire ambient
Ext¹ bifunctor recovers proj A and forces Morita equivalence.

This is distinct from the intrinsic maximal exact structure, which is
already determined by the additive category and does not refine reflexive
equivalence.

## Literature and remaining scope

Biao Ma and Julia Sauter, *On faithfully balanced modules, F-cotilting
and F-Auslander algebras*, arXiv:1901.07855v2. Local source
`references/items/arxiv/1901.07855v2/source/Correspondences.tex`, lines
388–396 (faithful balancedness and the duality), 610–637 (cogenᵏ and
the biduality criterion, especially k=1). Their convention uses left
modules; the formulation here uses the corresponding B–A bimodule and
right A-modules. These locators identify the classical assignment, not
the full unpointed minimum theorem proved here.

The proofs also use the thread's one-sided localization lemma and its
ordinary reflexive-completion theorem. No computation is needed. The
T₃ support obstruction remains unresolved. A higher theory for bimodules
would require new work: higher relative Ext conditions need not even
contain the regular objects without extra hypotheses on U.

## Canonical implications

There is a natural extension of the representative theory to faithfully
balanced bimodules with a one-step canonical minimum, unrestricted
independent finite enlargements, and the same maximum categories. The
ordinary reflexive minimum is the diagonal specialization, obtained by
taking the union of the two intrinsic supports. The coefficient DA
specialization recovers mod A and separates its projective and injective
generators. The nonabelian example shows that the minimum's two algebras
can differ. Full ambient Ext¹ enrichment instead forces Morita equivalence.
