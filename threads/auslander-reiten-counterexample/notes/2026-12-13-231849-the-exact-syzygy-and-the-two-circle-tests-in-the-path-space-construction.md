# The exact syzygy and the two circle tests in the path space construction

Date: 2026-12-13T23:18:49+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

All algebras and right modules are finite-dimensional over a characteristic-zero field k. Write E, I, S for ordinary, finite-support and singular endomorphism complexes, with triangle I→E→S. Write ℓ for the second arrow. We use cohomological indexing and take sup of the empty set to be −∞. For a right module V over R put

    V* = RHom_R(V,R),     h(V) = sup H•(V*),     I(V) = V ⊗ᴸ_R V*.

Here and below the sup of a graded object is its highest occupied degree. A *circle* in this note means only that V* is bounded and that the ordinary self-Ext has one copy of k in each of degrees 0,1 and no other terms. We impose no assumption on I in this definition.

## A test on each circle separately

Take circles Vᵢ over Rᵢ with at least one degree-one generator in the image of HH¹(Rᵢ). Let X be the join over T, and choose η in HH³(T) evaluating to the join generator. Use the universal path algebra L for η, with scalar auxiliary vertex and coefficient End_k(T). Write N for X inflated to L. Put hᵢ=h(Vᵢ).

**Theorem.** The exact minimum nonnegative syzygy index with no positive regular Ext is

    d = max{0, h₁+h₂, h₁+1, h₂+1}.

Every syzygy of N is nonprojective. The indices for which ΩʲN violates ARC are exactly j≥d if

    Hⁿ I(V₁) = Hⁿ I(V₂) = 0     for all n ≥ 1.                     (1)

If (1) fails, there is no such index. Equivalently each localization ℓᵢ must be an isomorphism on cohomology in degrees ≥0. If hᵢ≤1 for both inputs then (1) is simply the ordinary test

    Vᵢ ⊗_{Rᵢ} Ext¹_{Rᵢ}(Vᵢ,Rᵢ) = 0      (i=1,2).                (2)

**Proof.** By the [join calculations](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), Propositions 7.3–7.4, the generator exists and

    h(X)=max{h₁+h₂+1, h₁+2, h₂+2}.

Indeed the three components of the dual are (V₁*⊗V₂*)[−1], V₁*[−2] and V₂*[−2]. By the [ordinary two-step resolution](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md), N has infinite projective dimension, E(N)≃k and Extⁿ_L(N,L)≅Extⁿ⁺¹_T(X,T) for n≥1. This gives exactly d by dimension shifting, including d=0.

If j≥d then positive self-Ext of ΩʲN agrees with positive singular self-maps of N. Indeed the regular dual of the syzygy is concentrated in degree zero or acyclic, so its I has no positive cohomology. Use ℓ and the syzygy isomorphism in the singularity category. As E(N)≃k, the test is H^{≥2}I(N)=0. Formula (3) of the two-step calculation identifies this with H^{≥3}I(X)=0, or equivalently ℓ_X an isomorphism in all degrees ≥2 since H²E(X)=0.

By [localization on a join](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md), the last map in those degrees is the shifted tensor of the two reduced localizations, where reduction means the cone of the unit. Thus the tensor of the reduced maps must be an isomorphism in degrees ≥1. Its source has only one line in degree 2. Each circle generator must therefore survive, hence both inputs are nonperfect, and the unit injects on H⁰Sᵢ. A further reduced singular class in either factor in degree ≥0 would give an extra class in the tested range by tensoring with the other degree-one generator. Conversely when each reduced map is an isomorphism in degrees ≥0, all other tensors have degree ≤0. This proves the criterion on ℓᵢ. If (1) holds then ℓᵢ is an isomorphism in positive degrees and surjective in degree zero. The degree-one isomorphism implies nonperfectness, hence injectivity also in degree zero. The converse follows from the long exact sequence. Finally in top degree 1 the derived tensor in I reduces to the tensor in (2) by truncating the dual below degree one. ∎

For the [mapping torus](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md) of M over A with Ext^{>0}(M,A)=0, one has h≤1 and H¹I of the torus is the cokernel of θ−1 on M⊗_A Hom_A(M,A). Indeed I(M) has no positive cohomology. In the graded twist with parameter of infinite order, (1) asks only for the vanishing of the internal degree-zero part of this **ordinary** tensor. Thus neither the infinite list of negative Tor groups nor a calculation of the full singularity category is necessary for the ARC test. If Hom_A(M,A)≠0 the height is exactly 1. For the two-arrow torus the target projective sees the dual of the cone of (1,φ):M⊕ΦM→M, hence the dual of ΦM shifted by −1. For the three-block torus use the middle projective and the cartesian sequence.

### An elementary proof of the height-one case

Here is a proof of the test for Ω²N when both hᵢ≤1 that never uses singular morphisms or negative Tor. It also exhibits the only remaining self-extension as a cokernel. In this paragraph everything called a tensor is ordinary.

For any module N over L with Ext^{>0}(N,N)=0 and Ext^{>2}(N,L)=0, write P₁→P₀→N for a projective presentation and M=Ω²N. Then

    Ext^{>0}(M,L)=0,   Ext^{≥2}(M,M)=0,
    Ext¹(M,M) ≅ N⊗_L Ext²_L(N,L).                               (A)

The first equality is dimension shifting, as is Extⁱ(M,M)≅Extⁱ⁺²(N,M) for i>0. Now apply Hom(N,−) to the two short exact sequences. Extⁿ(N,ΩN) vanishes for n>2, and in degree 2 it equals Ext²(N,P₀) by both neighbouring vanishings. Thus Extⁿ(N,M)=0 for n>3, and in degree 3 it is the cokernel of Ext²(N,P₁)→Ext²(N,P₀). For finite projective P, Ext²(N,P)≅P⊗_L Ext²(N,L) by naturality and the free case. Right exactness gives (A).

For the universal path algebra the identification Ext²_L(N,L)≅Ext³_T(X,T) is left L-linear with the action through T. This follows from the bimodule identification with the dual into the two-term complex [Lq⊗qL→L] in the ordinary path proof. Thus (A) is X⊗_T Ext³_T(X,T). Put

    Uᵢ=Ext¹_{Rᵢ}(Vᵢ,Rᵢ),    Dᵢ=Vᵢ⊗_{Rᵢ}Uᵢ,    Hᵢ=Ext¹_{Rᵢ}(Vᵢ,Vᵢ),
    pᵢ:Dᵢ→Hᵢ,    v⊗α ↦ (Rᵢ→Vᵢ, 1↦v)_* α.

Then this last tensor is

    coker( D₁⊗D₂ ─(1⊗p₂, −p₁⊗1)→ (D₁⊗H₂) ⊕ (H₁⊗D₂) ).       (B)

To verify the map as well as the three spaces, use the [cartesian sequence](2026-12-12-210148-direct-cartesian-mayer-vietoris-proof-for-both-arc-gluing-steps.md)

    0→j(V₁⊗V₂)→i₁V₁⊕i₂V₂→X→0

over the join, with signs +,− on the first arrow. Here j and iᵢ are induction at the target and sources. Each middle summand has regular Ext zero above 1 by adjunction. Consequently Ext³_T(X,T)≅Ext²_T(j(V₁⊗V₂),T) as left modules, i.e. Ext²_{R₁⊗R₂}(V₁⊗V₂,T e₀). Its rows at 0,1,2 are U₁⊗U₂, U₁⊗H₂ and H₁⊗U₂ by Künneth. Multiplying a row 0 value on the left by 1⊗v₂ in W₁=R₁⊗V₂ applies the map R₂→V₂ given by v₂ on targets. The other arm does the same on the first factor. Tensoring the cartesian sequence with these rows therefore gives exactly (B).

If either pᵢ vanishes, the corresponding untouched summand forces the other D to vanish for surjectivity, and hence both D vanish. If both are nonzero then (p₁⊗1,1⊗p₂) maps the cokernel onto H₁⊗H₂≠0. This proves the equivalence with (2). In particular to prove the main example it suffices to show D₁=D₂=0, without even computing the arrow in (B).

There is a matching ordinary calculation on a two-arrow torus T when Φ is an automorphism twist. Suppose Ext^{>0}_A(M,A)=0. Use the presentation

    0→j(ΦM) ─(−φ,1)→ iM → Z→0,

since iM has target M⊕ΦM and the structure map onto Z there is (1,φ). The regular Ext in degree one is the cokernel on Hom into the regular module, by the regular vanishing of M. For the source induction i, tensoring Hom(iM,T) on the left by Z gives M⊗_A Hom_A(M,A). For j it gives M⊗_A Hom_A(ΦM,A) because the column Tf is finite right projective and Hom_A(ΦM,Tf)=Tf⊗_A Hom_A(ΦM,A). Restriction along (−φ,1) gives the difference of precomposition with φ and transport by the twist followed by φ on targets. After identifying ΦM with M this is θ−1. For an explicit verification take x⊗h, with x∈M, h:M→A. The first term is −x⊗hφ. In the second, factor Φ(h):ΦM→ΦA through the free rank-one module ΦA, apply Φ to the map A→M defined by x, and compose with φ on the target. These are precisely the two summands of the restriction map after tensoring. In particular the scalar computation for the dual numbers can be done entirely on ordinary modules.

## Prescribing the lower singular groups without any previous ARC witness

Let b₁,…,b_s be arbitrary nonnegative integers (extend by zero elsewhere). We construct two circles of height 1 such that, for all integers n, the singular endomorphisms of N and hence of Ω²N are

    k·1  ⊕  J,          dim Jⁿ = ∑_{1≤m≤2−n} b_m,          J² = 0.       (3)

The enhanced singular endomorphism algebra is formal. Thus Ω²N violates ARC exactly for b₁=0. Its stable endomorphism ring then has dimension 1+b₂. For b₁=b₂=0 the stable ring is k and the dimensions in negative degrees can increase arbitrarily as one goes left, subject only to eventual constancy in this family. The assertion about the stable ring concerns the quotient by maps through projectives. There is no assertion of scalar ordinary endomorphisms of the syzygy.

### Folding a bounded complex

We recall the differential-module construction (compare [Stai](https://arxiv.org/abs/1602.06795v2), source lines 130–139, 196–197, for compression and terminology, and [Wei](https://doi.org/10.1017/S0308210513000541) for the more general Gorenstein projectivity theorem). The elementary case needed here works over any finite-dimensional R. Set A=R[ε]/(ε²), with ε central of internal degree 1, R in degree zero. A bounded complex P of finite projective right R-modules gives the graded module M=M(P) with Mᶦ=Pⁱ, ε acting by d. A sequence split over R is exact over A if its maps are A-linear. We have

    0 → M(P[−1]) → M_R ⊗_R A → M(P) → 0,
        x ↦ x⊗ε − dx⊗1,         y⊗a ↦ ya.

The middle term is graded projective. Ungraded, Hom_A(−,A)≅Hom_R(−,R) by extracting the ε-coefficient (inverse h↦[x↦h(xε)+h(x)ε]). Iterating the sequence gives Ext^{>0}_A(M,A)=0 and Hom_A(M,A)≠0 for P nonzero. The sequence for all shifts identifies M(P[n]) with M[n] in the singularity category, in internal degree zero.

Write the subscript 0 for internal degree zero. Then

    Hⁿ S_A(M)₀  ≅  Hom_{Kᵇ(proj R)}(P,P[n]).

Indeed the finite-support triangle for any such source and module target identifies H⁰ of singular Hom with ordinary maps modulo maps through projectives. In internal degree zero these are graded maps modulo graded projectives. To see the latter equality split a factorization through free modules into homogeneous pieces of opposite degrees and shift the middle copies. Graded maps are cochain maps. The induced graded projectives are sums of two-term identity complexes on projectives, called disks. A map through disks is null-homotopic. Conversely a homotopy h:P→Q of degree −1 gives a factorization of dh+hd through the contractible cone of id_P by inclusion of P and the map (y,x)↦(dh+hd)y+h x on P⊕P[1]. This cone is a sum of disks by the change of variables (y,x)↦(y,x+dy). This proves the formula, using M(P[n]) as target. Positive ordinary Ext agrees with singular Hom, as above.

All uses of internal degrees here can be implemented on finitely generated graded projective resolutions. The full product Hom may contain maps with infinitely many distinct weights. Its subcomplex spanned by homogeneous maps is quasi-isomorphic to it by augmenting the target to a finite module, where there are only finitely many weights in each cohomological degree. In each weight the same comparison is a quasi-isomorphism by graded projectivity. The finite-support Hom is already a direct sum of weight spaces. The quotient comparison is therefore a quasi-isomorphism as well. These remarks hold for several internal gradings at once.

### A line with return arrows

Take R with vertices 0 through s, arrows i+1→i for 0≤i<s and b_m arrows 0→m for 1≤m≤s, all paths of length two zero. Multiply paths in traversal order. Put Pⁱ=eᵢR for 0≤i≤s with differentials given by the successive descending arrows by left multiplication. In End_R(P) the degree-zero part consists of the s+1 diagonal scalars, with differential the successive differences onto all s forward maps of degree 1. The b_m reverse maps have degree −m and zero differential because radical products vanish. There are no further terms. Use an auxiliary ℤˢ-grading by giving the arrows 0→m weight u_m (standard basis), the other arrows and ε weight zero. Then

    H• S_A(M)₀ = k·1 ⊕ ⨁_m k^{b_m}[m],       H• E_A(M)₀ = k·1.

The indicated extra terms have auxiliary weight u_m. For H⁰E we use the kernel of the difference map, before quotienting by homotopies.

Form the two-arrow mapping torus V₁ by scaling ε by 2, using the degree action on M. Its E and S cohomologies are the respective internal degree-zero groups above tensored with k⊕k[−1], compatibly with ℓ. The circle generator is the edge derivation class. Take V₂ from P=k over R=k by the same construction, so E₂→S₂ is an isomorphism with cohomology k⊕k[−1]. Both heights equal 1. This also proves that these are ordinary circles. The join generator has a Hochschild lift of auxiliary weight zero by using the edge derivation on V₂ and the ordinary degree-one class on V₁ in the join formula.

### From a single reverse arrow to the whole tail

Use a homogeneous representative of this lift. The coefficient End_k(T) has its usual degree-of-map grading, T embeds homogeneously, and the square-zero extension cocycle may be chosen in weight zero by taking the corresponding component of a preimage. Thus the path algebra and all identifications in the [ordinary bar proof](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) respect auxiliary degree. In particular the inserted coevaluation tensor has weight zero. So do the shifts on the right of (3) in that proof.

The reduced localization calculation on the join shows that ℓ_X is injective on cohomology. In addition to the image, H•S(X) has b_m classes in each of degrees 2−m and 3−m at weight u_m. Thus I(X) has b_m classes in each of degrees 3−m and 4−m at this weight, and none in other weights. By the ordinary path formula, truncate N⊗ᴸ_L T one even layer at a time, tensor over T with X* and shift by 1. The pieces for I(N) are

    I(X)[2r+1],       r=0,1,2,…

In a fixed weight u_m these occupy consecutive disjoint two-degree intervals, with the new subobject on the lower side. The connecting map from the previous quotient to this subobject raises cohomological degree, hence vanishes. The truncations compute each fixed degree once sufficiently long, since X* is bounded. We obtain b_m classes in every degree ≤3−m in I(N) at weight u_m. Now E(N)≃k of weight zero gives exactly (3). Products of two extra terms vanish by weight.

For formality take the homogeneous dg model of S described above. Keep k·id and all components whose total auxiliary weight (sum of coordinates) is positive. This is a unital dg subalgebra and the inclusion is a quasi-isomorphism. Quotient by total weight ≥2, an acyclic ideal. The remaining positive piece squares to zero, so choosing cycle representatives gives a unital quasi-isomorphism from the cohomology algebra with zero differential. The argument applies also to graded syzygies, using the homogeneous syzygy identifications in singular cohomology.

## Canonical implications

This gives the exact circle-by-circle and syzygy tests for the characteristic-zero universal construction and an elementary family with prescribed additional singular groups. It distinguishes failure at a positive degree from extra stable or negative classes compatible with ARC counterexamples.
