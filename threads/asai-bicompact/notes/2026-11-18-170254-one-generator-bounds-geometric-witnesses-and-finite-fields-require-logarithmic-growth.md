# One generator bounds geometric witnesses and finite fields require logarithmic growth

Date: 2026-11-18T17:02:54+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A be a d-dimensional algebra over a field k. For finite left modules M,N with Hom_A(M,N)=0, a witness is a nonzero module W with Hom_A(M,W)=Hom_A(W,N)=0. Put m=dimₖ M and n=dimₖ N. Let σ:P₁→P₀ be a minimal projective presentation of M. Its index evaluates on X as

    g_M(X) = dimₖ Hom_A(P₀,X) − dimₖ Hom_A(P₁,X).

**Theorem.** Suppose m>0 and g_M(X)≥0 on every quotient X of M. Whenever a witness of any dimension exists, a finite witness exists. Put R=m²+1. Over an infinite k, or geometrically over the algebraic closure of any k, its dimension can be taken at most

    max(d+d³m², Rdm).

Over a finite field of size q, its dimension over k can be taken at most max(d+d³m², ℓRdm), where ℓ is the least positive integer satisfying q^ℓ>Rm(m+n). For fixed q,d,m the logarithmic order in n is necessary. There is a dual result using the minimal injective copresentation index of N on all its submodules. For M=0, a simple quotient of any witness suffices.

The qualitative assertion for a bicompact pair follows already from the [presentation-weight theorem](2026-11-11-112939-presentation-weights-and-ordered-controller-classes.md#results). The new bounds apply to arbitrary cross-orthogonal tests and use only the incoming dimension over infinite fields. The [separate ordered bound](2026-11-18-165559-opposing-projective-indices-and-generic-presentations-give-every-field-finite-detection.md#an-explicit-bound-for-separate-presentations) has the smaller bound d+d²mn when the two given indices satisfy the componentwise ordering.

## A projective map acting surjectively on the generator

The same quotient inequality holds over the algebraic closure for the scalar extensions of the given projective terms. Any geometric quotient is defined over some finite extension. After restriction to k it is a quotient of a finite power of M, which has a filtration by quotients of M. Projective evaluation is exact, and the weight after restriction is the extension degree times the weight over that extension.

Write a=dim Hom(P₀,M) and c=dim Hom(P₁,M). The quotient M itself gives c≤a. Also a≤m² because P₀ is a summand of Aᵐ. Work over the algebraic closure. For a finite projective P write P*=Hom_A(P,A), and put D=Homₖ(−,k) over the working field. Dualizing the evaluation of projective maps on M gives the operators

    Hom(P₁*,DM) → Hom(P₀*,DM),       φ ↦ φ t*,       t:P₁→P₀.

This uses the natural finite-projective identification Hom_A(P,M)*ₖ ≅ Hom_{Aᵒᵖ}(P*,DM), with the star on the left denoting ordinary field dual. For a subspace U of the domain let Y⊆DM be the sum of the images of its maps. The span of the operator images of U is exactly Hom(P₀*,Y). A finite sum of P₁* indexed by a basis of U surjects onto Y, and projectivity lifts each map from P₀* through this surjection. All the lifted component maps occur as t* by projective duality. Since U lies in Hom(P₁*,Y), the weight inequality for the quotient DY of M yields

    dim Hom(P₀*,Y) ≥ dim Hom(P₁*,Y) ≥ dim U.

Adjoin a−c unrestricted columns to the operator space. In the resulting square space of size a, a subspace projecting nontrivially onto the new columns has full image span. For all other subspaces the displayed inequality applies. Hence no subspace shrinks. The matrix blow-up theorem gives an invertible square block substitution at some size r≤a+1 whose restriction to the original columns is injective. Dualizing yields a map t:P₁ʳ→P₀ʳ for which Hom_A(t,M) is surjective. Only geometric existence enters at this step. For the full noncommutative rank criterion and the bound r≤a+1 see the locally checked source witness_accepted.tex, lines 147–161 and 528–540. [Ivanyos, Qiao and Subrahmanyam, version 6](https://arxiv.org/abs/1512.03531v6)

In the affine space of these amplified projective maps impose Hom_A(coker t,N)=0 as well. It is an open injectivity condition, nonempty at the sum of r copies of σ. The surjectivity condition just obtained is open and is equivalent to Hom_A(M,ker νt)=0, where νP=D Hom_A(P,A). The two opens intersect geometrically, with r≤R.

## A finite witness in the two cases

First some finite witness W exists over k whenever an arbitrary one does. Otherwise the two finite generated halves are a bicompact pair by the [common-orthogonal criterion](../CLAIMS.md#27-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes). Its incoming index is nonnegative on the torsion class by additivity on filtrations by quotients of M. It is nonpositive on the torsion-free class by injectivity of the presentation on that class. The presentation-weight theorem makes this pair functorially finite, excluding the arbitrary witness.

For any t put X_t=coker t and Y_t=ker νt. The identity D Hom_A(X_t,Y_t)=Hom_A(P₁ʳ,P₀ʳ)/(End(P₀ʳ)t+t End(P₁ʳ)) identifies vanishing of this Hom space with the two-term complex of t being presilting. Suppose first that the amplified space has no geometric presilting map. At every point of the intersection of the two opens a nonzero map X_t→Y_t exists. Its image is a witness by the two imposed vanishings, and its dimension is at most dim P₀ʳ≤rdm. Over an infinite k, a k-point exists by Zariski density. Over a finite k pick a nonzero injectivity minor and a nonzero surjectivity minor over k. Their degrees are at most rmn and rc≤rm² respectively. A nonzero polynomial of total degree less than the field size has a nonzero value there. The two conditions therefore hold over the extension of degree ℓ. Restriction of scalars gives an ordinary k-witness of dimension at most ℓrdm.

Now suppose a presilting map exists in the amplified space. It has an open orbit under changes of projective bases, by the displayed Hom formula. It is the unique open orbit because the ambient affine space is irreducible. Besides the two opens, the invariant condition that Hom_A(t,W) be injective is nonempty at σʳ. Every one of these opens contains that orbit.

There is also an open presilting orbit on the original terms P₁→P₀. To see this geometrically, split the amplified complex into its indecomposable noncontractible summands and identities. The distinct presilting summand indices extend to a silting basis of the projective Grothendieck group. The amplified index is r g_M, so each coefficient of a noncontractible summand in this basis is divisible by r. The original terms taken r times also have multiplicities divisible by r. Subtraction of the noncontractible terms now shows that the split-off identity projectives have this divisibility as well. Taking one r-th of each multiplicity gives a map on the original terms whose r-fold sum belongs to the amplified open orbit. It satisfies all three conditions, since evaluation on a direct sum of identical maps does not change injectivity or surjectivity. Its orbit is again the unique open presilting orbit. Over infinite k this orbit has a k-point by density. Over finite k the [finite-field descent of the open presilting orbit](2026-11-18-165559-opposing-projective-indices-and-generic-presentations-give-every-field-finite-detection.md#finite-base-fields) gives a k-point on these same original terms. All three invariant rank conditions hold there. Denote this map by t₀.

If W maps nontrivially to Y_{t₀}, its image is a quotient of W and a submodule of Y_{t₀}, hence a witness of dimension at most dim νP₁≤d²m. Here the first syzygy of M has dimension at most dm, so its cover P₁ is a summand of A^{dm}. If Hom_A(W,Y_{t₀})=0, then Hom_A(t₀,W) is surjective as well as injective. Its universal localization B has dimension at most d+dim Hom_A(A,P₀) dim Hom_A(P₁,A)≤d+d³m² by the [one-inverse bound](2026-11-11-111519-orthogonal-invertibility-controllers-have-bounded-witnesses.md#every-expression-needs-at-most-one-inverse). Take a simple B-quotient Z of W. Maps from Z to N vanish. On every finite B-module the P₀ and P₁ evaluations have equal dimensions, since t₀ acts invertibly. In particular σ acts invertibly on W by injectivity. Its surjectivity passes to Z by projectivity of the two terms, and equal dimensions give injectivity on Z. Thus Hom_A(M,Z)=0 and dim Z≤dim B. This proves all the bounds over the indicated fields. The entire proof applies to DN over the opposite algebra for the dual assertion.

## An exact minimum over each finite field

Use the two-arrow Kronecker quiver with arrows a,b from its source to its sink. Take M=(k,k;0,1). Its presentation index is (1,−1), which is nonnegative on its three possible quotient dimension vectors (0,0),(1,0),(1,1). A module Z=(V,W;a_Z,b_Z) has Hom(M,Z)=0 exactly when a_Z is injective.

Fix k with q elements and an integer L≥1. For each monic irreducible polynomial p of degree at most L put K_p=k[t]/(p), with α_p the class of t. Let N be the sum of the modules (K_p,K_p;1,α_p). We have Hom(M,N)=0. A map Z→(K_p,K_p;1,α_p) is specified by a functional W⊗ₖK_p→K_p annihilating the image of (b_Z−α_p a_Z) over K_p. The second Hom test therefore requires each of these matrices to be surjective.

For finite nonzero Z both dimension inequalities force a_Z to be an isomorphism. After identifying its two spaces, the endomorphism b_Z a_Z⁻¹ must have no characteristic-polynomial factor of degree at most L. Its dimension is at least L+1, and a companion matrix of an irreducible of degree L+1 attains equality. Thus the least witness over k has total dimension exactly 2(L+1). Over the algebraic closure a scalar avoiding the finitely many prohibited roots gives least dimension two. In this family d=4 and m=2 throughout. The number of elements whose minimal polynomial over k has degree i is at most qⁱ, and the polynomials of degrees dividing L already account for qᴸ roots. Consequently 2qᴸ≤n≤2Σ_{i=1}ᴸ qⁱ. This proves the necessary logarithmic growth in n at fixed finite k.

## Applying the bound at a single negative coordinate

Put κ=g_M+g*_N, with g*_N the minimal projective index of DN on the opposite algebra. For each quotient X of M the cross-Hom vanishing gives g*_N(X)≤0, so κ(X)≤g_M(X). For every submodule Y of N it gives κ(Y)≤g*_N(Y). Nonnegativity of κ on either list therefore suffices for finite detection with the corresponding one-generator bound. It suffices to test the individual summands because a quotient or submodule of a direct sum is filtered by their respective quotients or submodules.

In the [single-deficit test](2026-11-18-165920-one-negative-index-unit-at-a-simple-injective-source-tests-unrestricted-asai.md), write κ_s=−1 and κ_i≥b≥1 elsewhere, using one representative Pᵢ of each indecomposable projective. A failed bicompact pair has S_s in its torsion class. Its torsion-free cogenerator has no submodule supported only at s. The dual one-generator criterion thus forces an individual indecomposable summand of N with a submodule Y satisfying

    dimₖ Y_s > Σ_{i≠s} κᵢ dimₖ Hom_A(Pᵢ,Y) ≥ b.

Indeed some submodule of N has negative κ-weight. Its filtration provides a submodule of an individual summand with negative κ-weight and a nonzero old coordinate. In particular, if every indecomposable summand of N has source dimension at most b, the pair is functorially finite over k. For the four-brick universal model this bound concerns one of the two underlying bricks, regardless of its repetition in the cogenerator. The full conjecture still allows arbitrarily large source dimensions on such summands.
