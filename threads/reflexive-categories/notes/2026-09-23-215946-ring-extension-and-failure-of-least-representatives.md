# Reflexive completion for rings and additive categories

Date: 2026-09-23T21:59:46+09:00
Agent: /root
Status: proved/agent, with the normal-domain equivalence derived from checked literature

## Scope and conventions

The owner asks how much of the finite-dimensional theory extends to rings
and idempotent-complete additive categories. This is a bounded extension
audit in the existing thread, not a separate campaign. Rings are associative
and unital, modules are right modules, and endomorphisms multiply by
composition. Categories are essentially small, additive and idempotent
complete. No field, Hom-finiteness, Krull–Schmidt, coherence or Noetherian
hypothesis is imposed unless explicitly stated.

For C, let Mod C be the category of additive functors Cᵒᵖ→Ab and put

    F*(c)=Hom_Mod C(F,C(−,c)),
    Ψ(C)=ref_fp C={F : F and F* are finitely presented and δ_F is invertible}.

For a ring A, write ref_fp A for the analogous category of right A-modules,
with M*=Hom_A(M,A). Then Ψ(proj A)≃ref_fp A for every ring A. Over a
two-sided coherent ring this is the category of finitely presented reflexive
modules; over a two-sided Noetherian ring it is the usual category of
finitely generated reflexive modules. The distinction between finite
generation and finite presentation is retained for general rings.

## Completion and restriction do not require Hom-finiteness

The proofs underlying claims 38 and 40 extend to this additive domain.
Here are the load-bearing arguments with their general hypotheses.

**Completion theorem.** Ψ(C) is essentially small, additive and idempotent
complete, and Yoneda induces Ψ(C)≃Ψ²(C). Conjugacy gives
Ψ(C)ᵒᵖ≃Ψ(Cᵒᵖ). Each reflexive-equivalence class consequently has its
canonical greatest representative, with respect to compatible Yoneda
embeddings into the common completion.

Essential smallness follows by listing finite presentations over a small
skeleton. Both finite-presentation conditions and reflexivity are closed
under finite sums and summands. Set E=Ψ(C). For any full intermediate
C⊂U⊂E, restriction j* has right adjoints on the two module sides

    R(F)(X)=Hom_C(X,F),
    L(G)(X)=Hom_Cᵒᵖ(X*,G).

For a right U-module H and F=j*H, enriched conjugacy gives

    H*(X)≅Hom_C(F,X),
    j*(H*)≅F*,
    H**(X)≅Hom_C(X,F**).

The identifications preserve evaluation. If H∈Ψ(U), its two finite
presentations restrict to cokernels of maps between finitely presented
C-modules on the respective sides. Thus F,F* are finitely presented,
δ_F is invertible, and H≅R(F). When U=E this makes H representable,
which proves idempotence. Only closure of finitely presented modules under
cokernels is used; weak kernels are unnecessary.

More generally restriction embeds Ψ(U) fully faithfully into E, with image
exactly the Y∈E for which both

    H_Y=E(−,Y)|U,       K_Y=E(Y,−)|U

are finitely presented. The conjugacy formulas identify H_Y*=K_Y and
H_Y**=H_Y. This is an exact criterion for an enlargement to preserve Ψ.

The higher statement in claim 38 extends as well. For Ψ_{p,q}, impose the
same finite Ext-vanishing ranges into representables in Mod C and Mod Cᵒᵖ.
In its Ext-comparison proof, a projective resolution over U restricts to
a resolution by modules acyclic into each representable through the required
degree. Direct sums of projective resolutions remain resolutions, and
products of abelian groups are exact, just as products of vector spaces
were. The same first-quadrant double-complex argument proves the finite
Ext comparison. Hence Ψ_{p',q'}(Ψ_{p,q}(C))≃Ψ_{p,q}(C) for p'≥p,q'≥q.
No functoriality on arbitrary additive functors is asserted.

The relevant enriched conjugacy is in Avery–Leinster, *Isbell conjugacy and
the reflexive completion*, arXiv:2102.08290v2, local
`references/items/arxiv/2102.08290v2/source/icrc6_bis.tex`, lines 290–375,
with enrichment in Ab. The two-sided finite-presentation theorem here is
the audited agent argument, not an unqualified attribution to the paper's
Set-valued completion theorem.

## Common enlargements and coherent intermediates

**Common-enlargement theorem.** If Ψ(C)≃Ψ(D), embed C,D in their common
completion E and put U=add(C∪D). Both restriction functors give
Ψ(U)≃E. No Hom-finiteness is needed.

For Y∈E, H_Y restricts to finitely presented modules on both C and D.
Finite generating sets on the two subcategories together generate H_Y on
U. The kernel of the resulting epimorphism U(−,U₀)→H_Y restricts to
finitely generated modules on C and D: the kernel of an epimorphism
between finitely presented modules is finitely generated. Combining these
two generating sets presents H_Y. Apply the opposite argument to K_Y.

**Coherent-intermediate theorem.** If C⊂U⊂Ψ(C) and U has weak kernels
and weak cokernels, restriction Ψ(U)→Ψ(C) is an equivalence.

Indeed a presentation of Y* gives a copresentation
0→Y→P₀→P₁ by C-representables. Applying Hom_C(X,−) for X∈U realizes
H_Y as the kernel of a map of U-representables. Weak kernels in U make
H_Y finitely presented. Dually, weak cokernels make K_Y finitely presented.
The restriction criterion applies.

Coherence also descends from U to C without any Hom-finiteness: a weak
kernel Z→X in U can be preceded by T→Z, T∈C, that induces an
epimorphism C(−,T)→U(−,Z)|C. The latter functor is finitely presented
because Z∈Ψ(C). The composite is a weak kernel in C. Dualize for weak
cokernels. Thus the completion is coherent exactly when every
representative is coherent, on the whole additive domain.

If C and D are coherent representatives, their common enlargement is
coherent too: for each map in U, generate the kernel of its representable
map separately on C and D, then combine the finite generating sets.
This works separately for either weak property. The earlier failure of
coherence invariance remains a counterexample in this larger domain.

## A broad replacement for finite-dimensional Hom spaces

Let k₀ be a commutative coherent ring. Suppose C is k₀-linear and every
C(X,Y) is finitely presented as a k₀-module. Then Ψ(C) has the same
property. Indeed F(c) is finitely presented over k₀ for F∈mod₁ C, and a
finite presentation of F identifies Hom_C(F,G) with a kernel of a map
G(c₀)→G(c₁). Coherence of k₀ makes this kernel finitely presented.

In this domain finite adjoining still preserves completion:

    U=add(C∪{X₁,...,X_r}), X_i∈Ψ(C)  ⇒  Ψ(U)≃Ψ(C).

Use the original two-stage generation proof, replacing bases by finite
k₀-generating sets. For H_Y, generate its restriction to C and its values
at the finitely many X_i. The kernel L of the resulting representable
epimorphism has finitely generated restriction to C. Each L(X_i) is
finitely presented over k₀, being a kernel between finitely presented
k₀-modules. Generate these values as well to obtain a finite presentation.
Do the same for K_Y.

Finite adjoining also preserves weak kernels and weak cokernels separately
in this domain. For a kernel functor of a representable map, its restriction
to C is finitely presented when C has weak kernels; its finitely many
added values are finitely presented over k₀. The same generation argument
produces a weak kernel. The opposite argument supplies weak cokernels.

Consequently, within this domain, the coherent representatives have a
maximal member exactly when the canonical completion is coherent, just
as in claim 83's Hom-finite specialization.

**Ring consequences.** Let A be a k₀-algebra finitely presented as a
k₀-module and M∈ref_fp A with A∈add M. Then Γ=End_A(M) is finitely
presented over k₀, and

    Hom_A(M,−): ref_fp A ≃ ref_fp Γ.

Both A and Γ are two-sided coherent. For example, the kernel of a map
between finite free A-modules is finitely presented over k₀, hence
finitely generated over A. The same proof works on the other side.
Taking k₀ Noetherian includes every algebra finite over a central
commutative Noetherian ring, and both endomorphism rings are then
two-sided Noetherian.

For two such k₀-algebras A,B, the original common-endomorphism-ring
criterion extends verbatim, with ref_fp replacing ref: they are k₀-linearly
reflexively equivalent exactly when
End_A(A⊕X)≅End_B(B⊕Y) as k₀-algebras for some X∈ref_fp A and
Y∈ref_fp B. Finite adjoining proves the converse, and an equivalence
applied to the sum of the two regular objects proves the forward direction.

For arbitrary rings A, the enlargement equivalence also holds whenever
M∈ref_fp A, A∈add M, and Γ=End_A(M) is two-sided coherent: apply the
coherent-intermediate theorem to U=add M. Descent then forces A to be
two-sided coherent as well.

Without these sufficient hypotheses use the exact restriction criterion.
This audit does not prove that arbitrary finite adjoining always works,
or exhibit a counterexample to that assertion. The step that needs repair
is finite generation of the added Hom groups and their relations.

## The unique minimum genuinely fails for Noetherian rings

Here is an explicit obstruction, even over a commutative complete regular
local base. Fix any field k, and set

    R=k[[x,y,z]],     m=(x,y,z),
    M=coker(R --v→ R³),     v=(x,y,z)ᵗ,
    Γ=End_R(M).

By the Koszul resolution M≅Ω²_R(k). It is reflexive, nonfree and has
rank two. It is free away from m: once a coordinate of v is a unit the
displayed presentation splits. At m its projective dimension is one and
depth is two. Thus it satisfies S₂ and is torsionfree over the normal
domain R, proving reflexivity. Its three minimal generators show it is
not free of rank two.

### Reflexive equivalence and the duality convention

The normal-domain theorem of Iyama–Reiten, Proposition 2.4(2)(i), applied
to R and the height-one progenerator M, gives an equivalence from ref R
to the category of finite Γ-modules reflexive over R. Their notation
ref Γ uses R-duality, not Γ-duality. This distinction must be checked.

Proposition 2.4(3) says Γ is a symmetric R-algebra, because R is symmetric
over itself and M is projective at height one. Therefore

    Γ≅Hom_R(Γ,R) as Γ-bimodules,
    Hom_Γ(N,Γ)≅Hom_R(N,R).

The latter isomorphism is the standard coinduction adjunction, and the
corresponding two-sided identifications respect double-dual evaluation.
Thus the R-reflexive and Γ-reflexive categories coincide. We obtain the
equivalence in our convention

    Hom_R(M,−): ref R ≃ ref Γ.

All involved rings are two-sided Noetherian, so these are exactly their
ref_fp categories. Γ is finite over R because M is finitely presented.

Checked original source: Osamu Iyama and Idun Reiten, *Fomin-Zelevinsky
mutation and tilting modules over Calabi-Yau algebras*, arXiv:math/0605136v3,
American Journal of Mathematics 130 (2008), 1087–1149. Local source:
`references/items/arxiv/math-0605136v3/source/arxiv-source.tex`.
Lines 624–629 specify R-duality; lines 632–643 state Proposition 2.4,
and lines 648–663 prove the needed equivalence and symmetric-algebra
assertion. Public version: https://arxiv.org/abs/math/0605136v3.
Hanihara, arXiv:2412.19625v1, `source/reflexive.tex`, lines 987–1000,
also states this symmetric-algebra case in intrinsic reflexive notation.

### The endomorphism ring is local and is not Morita equivalent to R

Any f∈End_R(M) lifts to A:R³→R³. Since A preserves the relation Rv,
we have Av=vb for some b∈R. Reducing modulo m² and using the linear
independence of x,y,z in m/m² gives

    A mod m = (b mod m) I₃.

Consequently every endomorphism of M acts by a scalar on M/mM≅k³.
The resulting ring homomorphism Γ→k is onto. Its kernel is the Jacobson
radical: an endomorphism inducing a nonzero scalar is surjective by
Nakayama and hence invertible, since a finite module over a Noetherian
ring is Hopfian. An endomorphism inducing zero cannot be invertible.
Thus Γ is local with residue field k; in particular M is indecomposable.

Let K=Frac(R). Localization of Hom gives

    K⊗_R Γ ≅ End_K(K⊗_R M) ≅ M₂(K).

Hence Γ is noncommutative. If Γ were Morita equivalent to the commutative
local R, it would be End_R(P) for a finite projective generator P.
Such a P is free, so Γ≅M_n(R). Locality forces n=1, contradicting
noncommutativity. Thus R and Γ are not Morita equivalent.

Both are local, so neither has a nonzero proper idempotent corner. They
therefore give distinct Morita classes with one simple module and no
proper corner reduction, in the same reflexive-equivalence class.

### No least categorical representative, even with a ring in the class

Inside E=ref R, the two compatible representatives are add R and add M.
The equivalence just proved identifies proj Γ with add M, and the
induced completion embedding is the displayed restricted Yoneda functor.
They are minimal among nonzero additive summand-closed representatives:
over either local endomorphism ring every finitely generated projective
is free, so every nonzero such full subcategory contains its generator.

Moreover add R∩add M=0. Any nonzero common object would make a positive
power M^a free; then M would be a summand of a finite free R-module,
hence projective and free over the local ring R, a contradiction.
Any least representative under the compatible embeddings would lie in
this intersection, which is impossible for a nonzero completion.

Thus an algebraic generator for some representative does not ensure a
least representative in the general-ring setting. The finite-dimensional
leastness theorem remains valid in its stated domain; replacing its
finite-dimensional algebra by an arbitrary ring is false. Even restricting
to two-sided coherent representatives does not repair this counterexample,
since proj R and proj Γ are both coherent. In fact every representative
in this class is coherent: over the normal Noetherian R, ref R is closed
under module kernels and has cokernels obtained by taking the R-double
dual of the module cokernel. This follows from the S₂ description and the
double-dual reflection stated at lines 624–625 of the Iyama–Reiten source.
Thus the canonical maximum has kernels and cokernels, and descent applies.

## Why the old simple-support test cannot be transplanted

The localization test before reduction to simples is general. For an
idempotent e in any ring A and T_e={T∈Mod A:Te=0}, the unit

    N → Hom_eAe(Ae,Ne)

is an isomorphism exactly when Hom_A(T,N)=Ext¹_A(T,N)=0 for every
T∈T_e. The original adjunction proof works in large module categories.
Replacing all T by simple modules used the finite-length situation.

For R=k[[x,y,z]], its sole simple k satisfies

    Hom_R(k,R)=Ext¹_R(k,R)=0.

The opposite side is the same. The old simple-support recipe would thus
select no vertices and produce the zero corner, despite R≠0. Taking
T=R in the all-module criterion immediately detects the failure.
This is a concrete obstruction to the simple-test extension, not merely
an absence of Krull–Schmidt decompositions.

The canonical finite injective-support recipe likewise used k-duality,
standard injectives labelled by indecomposables, and finite-length
detection. These are not supplied by coherence alone. A general ring
recognition theorem of that strength is not claimed here.

What does remain elementary is that an idempotent-complete additive C
with an additive generator G is equivalent to proj End_C(G). Finitely
many indecomposable isomorphism classes are unnecessary for this statement.
If the completion E itself has an additive generator, it is consequently
represented by proj Γ with ref_fp Γ=proj Γ. This is distinct from asking
whether the class merely contains some ring representative.

## Canonical implications

Claims 1 and 2 acquire the coherent central-base ring scope; claim 38's
completion and higher absorption hold on all essentially small additive
idempotent-complete categories; claim 40's restriction and common
enlargement statements have that same general scope, with explicit
sufficient conditions for finite adjoining. Claim 83's descent and
coherent common enlargements need no Hom-finiteness. Claim 84 records the
local-ring obstruction to unique minima and to the simple-support recipe.
No assertion of literature novelty is made for the assembled example.
