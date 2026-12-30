# Torsionfree equivalences and extension detection

Date: 2026-09-13T19:07:28+09:00
Agent: /root
Status: proved/agent, with separately identified literature background

## Scope and definitions

The owner asks for natural higher analogues of reflexive equivalence and
explicitly allows adjustment of the homological condition. The earlier
degree-truncated simple tests are therefore no longer imposed as the desired
answer. This note studies ordinary k-linear equivalences of naturally defined
module categories. It proves reconstruction at degree one, extension to ref
at every higher degree, and transport criteria under reflexive enlargement.
It does not prove unique minimal representatives for the higher categories.

All algebras and modules are finite-dimensional over a field k; modules are
right modules unless a side is displayed. Put

TF_n(A) = {X : Ext^i_{Aᵒᵖ}(Tr X,A)=0 for 1≤i≤n}.

Here Tr is the Auslander–Bridger transpose. TF_1 is the torsionless category
(submodules of finite projectives); TF_2=ref. For n≥2, dualizing a projective
presentation and dimension shifting gives

X∈TF_n(A) ⇔ X∈ref A and Ext^i_{Aᵒᵖ}(X*,A)=0 for 1≤i≤n−2.       (1)

We use (1) as a calculation, not as a structural solution by itself.
The term n-reflexive has a distinct Auslander–Bridger meaning; see below.

## Torsionless categories reconstruct the algebra

**Theorem 1.** TF_1(A)≃ₖTF_1(B) if and only if A and B are k-linearly
Morita equivalent. Moreover TF_1(A) has all kernels and cokernels, and its
ordinary module projectives are intrinsically the objects projective with
respect to all categorical cokernels.

For any module Z define

t(Z)=⋂_{f∈Hom_A(Z,A)} ker f,     L(Z)=Z/t(Z).

Choose a finite k-basis of Hom_A(Z,A). The associated map Z→A^m has kernel
t(Z), so L(Z) is torsionless. Every map Z→Y with Y torsionless kills t(Z):
compose with an embedding Y→A^r. Therefore L is left adjoint to the
inclusion TF_1(A)→mod A, and its unit is surjective.

For a map f:U→V of torsionless modules, its ordinary kernel is torsionless.
Its categorical cokernel in TF_1(A) is the composite

V → coker_mod(f) → L(coker_mod(f)).

In particular every categorical cokernel is an ordinary surjection. Conversely,
every ordinary surjection U→V between torsionless modules is the categorical
cokernel of its ordinary kernel, which is again torsionless. Consequently
categorical cokernels are exactly the ordinary surjections between objects
of TF_1(A).

An ordinary projective has the lifting property for all these maps. If P in
TF_1(A) has this lifting property, a finite projective surjection Q→P splits
inside TF_1(A); thus P is an ordinary projective. This recovers proj A from
TF_1(A) without specifying any exact structure. An equivalence therefore
restricts to proj A≃proj B and gives Morita equivalence. The converse follows
because a Morita equivalence preserves projectives and monomorphisms.

No extension-closure is assumed. “Projective with respect to cokernels” is
deliberate: arbitrary categorical epimorphisms need not be module surjections.

## Equivalences inside ref extend to ref

**Theorem 2.** Let C_A and C_B be full additive subcategories satisfying
proj A⊆C_A⊆ref A and proj B⊆C_B⊆ref B. Every k-linear equivalence
E:C_A→C_B extends, up to natural isomorphism on C_A, to an equivalence
ref A→ref B. In particular TF_n(A)≃TF_n(B), n≥2, implies ref A≃ref B.

Choose X∈C_A with E(X)≅B and put Y=E(A). Then E gives an isomorphism

Γ=End_A(A⊕X) ≅ End_B(Y⊕B).

Both A⊕X and Y⊕B are reflexive generators. The unrestricted enlargement
lemma gives equivalences

F_A:ref A→ref Γ,      F_B:ref B→ref Γ.

On C_A the isomorphisms of Hom spaces induced by E identify F_A with
F_B E, compatibly with the displayed endomorphism-algebra identification.
Thus a quasi-inverse of F_B composed with F_A is the required extension.

This uses the [unrestricted enlargement proof](2026-09-13-161838-reflexive-enlargements-and-common-endomorphism-algebras.md).
It does not assert that these common enlargement maps preserve TF_n.
It also does not assert TF_{n+1}-equivalence implies TF_n-equivalence for n≥3.

## Unrestricted transport at degree three

Fix a reflexive right A-module M containing A as a summand. Set

Γ=End_A(M),     F=Hom_A(M,−),     H=Hom_{Aᵒᵖ}(M*,−).

The earlier enlargement proof identifies H as a fully faithful functor on
left modules, H(M*) with the left regular Γ-module, and

(FX)*_Γ ≅ H(X*).

For a left A-module L define the k-linear map

δ_L: Ext¹_{Aᵒᵖ}(L,M*) →
      Hom_k(Hom_{Aᵒᵖ}(M*,L), Ext¹_{Aᵒᵖ}(M*,M*))

by δ_L(ξ)(u)=u^*(ξ), the pullback of the extension class ξ along u:M*→L.

**Theorem 3.** For every X∈ref A,

FX∈TF_3(Γ) ⇔ δ_{X*} is injective.                              (2)

Consequently F restricts to TF_3(A)≃TF_3(Γ) if and only if, for every
X∈ref A,

Ext¹_{Aᵒᵖ}(X*,A)=0 ⇔ δ_{X*} is injective.                     (3)

The test (2) uses only modules, Hom, Ext¹, and pullback over A. It does not
require computing a transpose or resolution over Γ. Self-orthogonality of M
or M* is not a hypothesis. Condition (3) is an exact criterion for this
specified enlargement, not a finite universal test or a characterization
of all higher equivalences by such enlargements.

**Proof.** Let e∈Γ project onto the summand A of M. On left modules the
exact corner functor K(W)=eW has right adjoint H; here eΓ≅M* as a left
A-module. The counit KH→Id is an isomorphism.

We identify Ext¹_{Γᵒᵖ}(HL,H(M*)) with the subspace of
Ext¹_{Aᵒᵖ}(L,M*) represented by sequences

0 → M* → V → L → 0                                           (4)

on which H is exact. Indeed, applying H to such a sequence gives an
extension of HL by H(M*). Conversely, apply K to an extension

0 → H(M*) → W → HL → 0.

Naturality of the adjunction unit gives a map of this extension to its
KH-image. The first and last unit maps are isomorphisms. The map
HK(W)→HL is surjective because its composite with W→HK(W) is the original
surjection W→HL. Left exactness of H now gives two short exact rows, and
the middle unit is an isomorphism. These constructions are inverse on
extension classes and respect addition. Full faithfulness of H also shows
that splitting after applying K is equivalent to splitting originally.

For (4), the obstruction to lifting u:M*→L through V is precisely u^*(ξ).
Thus (4) remains exact under H if and only if δ_L(ξ)=0. We have proved

Ext¹_{Γᵒᵖ}(HL,Γ) ≅ ker δ_L.                                 (5)

Apply (1) for Γ and use reflexivity of FX to obtain (2). The unrestricted
reflexive equivalence and (1) for A then give (3).

## Higher transport under explicit self-Ext vanishing

**Theorem 4.** Let n≥3 and d=n−2. Under the same hypotheses on M, assume

Ext^i_{Aᵒᵖ}(M*,M*)=0 for 1≤i≤d.                             (6)

Then F gives an equivalence

{X∈ref A : Ext^i_{Aᵒᵖ}(X*,M*)=0 for 1≤i≤d} ≃ TF_n(Γ).       (7)

The category on the left is contained in TF_n(A), since A is a summand
of M*. In this setting F gives TF_n(A)≃TF_n(Γ) precisely when

Ext^i_{Aᵒᵖ}(X*,M*)=0
for every X∈TF_n(A) and every 1≤i≤d.                          (8)

**Proof.** Take an injective resolution I• of the left module M*. Because
H is right adjoint to the exact functor K, H sends injectives to injectives.
The cohomology of H(I•) is Ext^i_{Aᵒᵖ}(M*,M*). Hypothesis (6) makes

0 → Γ → H(I⁰) → … → H(I^d) → H(I^{d+1})

exact at all displayed positions through H(I^d). It computes Ext into Γ
through degree d. More explicitly, the image in H(I^{d+1}) embeds into
this injective, so one can extend this initial segment to an injective
resolution with the same terms and differentials needed in these degrees.
Adjunction gives an isomorphism of complexes

Hom_{Γᵒᵖ}(HL,H(I•)) ≅ Hom_{Aᵒᵖ}(L,I•).

Consequently Ext^i_{Γᵒᵖ}(HL,Γ)≅Ext^i_{Aᵒᵖ}(L,M*) for 0≤i≤d.
Use L=X*, (1), and essential surjectivity of F on ref to get (7).
The summand A gives the asserted inclusion and then (8).

For n=3 this agrees with (5): when self-Ext¹ of M* vanishes, δ_L has zero
target, and its injectivity means Ext¹(L,M*)=0. Assumption (6) is sufficient
for this simplification; it is not necessary for higher torsionfree
equivalence.

## A construction valid at every degree

There is also a resolution criterion without (6). For n≥2 and X∈ref A,
FX∈TF_n(Γ) if and only if there exists a sequence

0 → X → M₀ → M₁ → … → M_{n−1},     M_i∈add M,                (9)

which is exact and remains exact after both Hom_A(M,−) and Hom_A(−,M),
the latter giving a sequence ending Hom_A(X,M)→0. No surjectivity onto
the last term M_{n−1} is intended.

To check this, the standard projective coresolution description of TF_n
is an exact sequence with n projective terms which stays exact on applying
the algebra dual. It follows by dualizing a projective resolution of Z*,
using (1); conversely its dual gives a partial projective resolution of Z*
and evaluation and dimension shifting give (1). For Γ, lift its projective
terms and maps through add M≃proj Γ and full faithfulness of F. Restriction
to e reflects the required ordinary exactness. The dualized sequence is
identified with Hom_A(−,M). This proves (9).

This gives a concrete construction, but simply equating its resulting
subcategory with TF_n(A) is not claimed to resolve classification.

## Checks against the earlier examples

For R=k[ε]/(ε²) and M=R⊕k, all modules over R are reflexive and lie in
add M. The algebra Γ=End_R(M) is the five-dimensional Auslander algebra.
For every left R-module L, any extension class ξ∈Ext¹_R(L,M*) that pulls
back to zero along all M*→L is zero: take a split epimorphism (M*)^r→L.
Thus δ_L is injective, although Ext¹_R(M*,M*) is nonzero. Theorem 3
therefore includes this example, unlike the sufficient hypothesis (6).
In fact FX is projective for every X, and TF_n(Γ)=proj Γ≃mod R=TF_n(R)
for every n≥2, as recorded previously.

For the self-injective radical-square-zero two-cycle algebra B and
M=B⊕S₁, both M and M* have zero self-Ext¹. Algebra duality is an exact
duality on mod B, so (7) at n=3 becomes

F^{-1}(TF_3(End_B(M))) = {X : Ext¹_B(M,X)=0}.

The nonsplit projective sequence from S₁ to S₂ makes Ext¹_B(M,S₂) nonzero;
the other three indecomposables lie in add M. Hence the right side is
add M, recovering the earlier discrepancy of three versus four
indecomposables. This check uses the symbolic calculation in the
[degree-truncation note](2026-09-13-181451-degree-truncations-and-cover-minima.md),
not a new computational census.

## Literature and terminology

Biao Ma and Julia Sauter, *On faithfully balanced modules, F-cotilting and
F-Auslander algebras*, arXiv:1901.07855v2, source
`references/items/arxiv/1901.07855v2/source/Correspondences.tex`, lines
610–637, define cogen^k(M) by Hom(−,M)-exact coresolutions and characterize
it by double centralizers and Ext vanishing. For the regular module,
cogen^{n−1}(A)=TF_n(A) for n≥2. This is relevant established background
for the coresolution description; the additional Hom(M,−)-exactness in
(9) records transport to the endomorphism algebra. The present note does
not open a separate relative-homological correspondence investigation.

René Marczinzik, *On a question of Auslander and Bridger on 2-reflexive
modules*, arXiv:2511.21785v1 (2025), source
`references/items/arxiv/2511.21785v1/source/main.tex`, lines 160–165,
recalls the Auslander–Bridger definition: D_n=Ω^n Tr, and n-reflexivity
asks that M→D_n²M induce an isomorphism on Ext¹(−,−) in the first
variable. Lines 181–202 state a finite-dimensional-algebra example of a
2-reflexive module which is not reflexive. Thus this terminology must not
be identified with TF_n. The transpose is naturally a stable-category
construction, and studying its corresponding equivalences is a distinct
question. No equivalence classification for those categories is asserted.

Public source pages checked on 13 September 2026:

- https://arxiv.org/abs/1901.07855
- https://arxiv.org/abs/2511.21785

The proofs of Theorems 1–4 above are agent proofs. An exact literature
attribution for their stated equivalence and transport conclusions has
not been established; no novelty claim follows from this.

## Canonical implications

The natural torsionfree direction has positive structure once the earlier
simple-degree criterion is allowed to change. Degree one is exactly Morita
equivalence. Every higher torsionfree equivalence extends to a reflexive
equivalence, so the existing minimal reflexive algebra still organizes the
possible ambient algebras. At degree three, pullback detection of ordinary
extensions gives an unrestricted test for a specified reflexive enlargement;
under self-Ext vanishing the higher categories transport as explicit Ext
orthogonality subcategories. A higher-degree minimum theorem, a complete
operation characterization, and the implications between successive higher
equivalence relations remain open here.
