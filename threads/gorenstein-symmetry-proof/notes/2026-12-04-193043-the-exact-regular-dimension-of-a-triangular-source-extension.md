# Arbitrary finite-dimensional source algebras in a triangular extension

Date: 2026-12-04T19:30:43+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let B,C be finite-dimensional k-algebras. For an ordinary finite left C, right B bimodule M take H with corners eHe=B, fHf=C, fHe=M, eHf=0. In block order (f,e) this is H=[C M;0 B]. Write p_B(X)=sup{p: Hom_D(B)(X,S[p])≠0 for some finite right simple S}, with −∞ allowed, for bounded-above objects of D(Mod-B). The simples detect the terms of a minimal projective model when X has finite cohomology in each degree.

**Theorem.** Suppose C has finite global dimension. Then

    id(_H H) = max{ id(_B B), gl.dim C, 1 + p_B(DC⊗ᴸ_C M) }.

One may replace DC in the last term by the supremum over all finite right C-modules U. In particular id(_H H)≤n implies pd_B(fᵢM)≤n−1 for every primitive fᵢ. Even without a global dimension assumption this last implication holds for each fᵢ such that the individual right C-projective fᵢC has finite injective dimension. Thus at n=2 no ordinary triangular source algebra with a finite right regular injective coresolution can add a crossing row isomorphic to a first cosyzygy of right B-projective dimension two.

Write the two components of a right H-module X as U=Xf and W=Xe, with action U⊗_C M→W. The natural evaluation gives a triangle

    U⊗ᴸ_C fH → X → i_B cone(U⊗ᴸ_C M→W) → .

Here i_B is inflation with zero source component, also induction along eH since eH=B. At f the first map is the identity and at e it is the indicated derived action, as is seen using any projective resolution of U to form the evaluation triangle. For each old simple S and new simple T one obtains

    RHom_H(X,i_B S) ≅ RHom_B(cone(U⊗ᴸ_C M→W),S),
    RHom_H(X,i_C T) ≅ RHom_C(U,T).

The second equality follows from exact restriction at f and its exact right adjoint i_C, using eHf=0. The new injectives are i_C I for C-injectives I, while an old injective indexed by J injective over B has components (Hom_B(M,J),J) with evaluation. In particular testing a new injective against old simples gives p_B(I⊗ᴸ_C M)+1.

Suppose d=p_B(DC⊗ᴸ_C M) is finite. Every finite right C-module U has a finite injective coresolution. Since its terms are in cohomological degrees j≥0, the tensor U⊗ᴸ_C M is built by finitely many triangles from (Iʲ⊗ᴸ_C M)[−j]. Their B-projective dimensions are at most d−j by the defining Hom test. Thus p_B(U⊗ᴸ_C M)≤d. This proves the supremum assertion, including when d is infinite by taking U=DC. With just the indicated finite right self-injective dimension, apply the same argument to each fᵢC. Its derived tensor is the ordinary fᵢM.

Testing the new injectives against the new simples detects pd_C DC, equal to gl.dim C when that dimension is finite by the last nonzero term of a minimal projective resolution. The old simple tests on the remaining injective indexed by J give the projective dimension of its evaluation cone. If d and pd_B DB are finite, that cone has projective dimension at most max{pd_B DB,d+1}. Conversely, if id(_H H)≤n, then d≤n−1 from the new injectives and every old evaluation cone has projective dimension ≤n. Its triangle then gives pd_B J≤n. Together with the source-simple tests and the preceding inequalities this proves the equality with infinite values as well. If M=0, use the convention 1+(−∞)=−∞.

## Two-way extensions

A common two-way situation retains the same no-go. Let H be ordinary with eHe=B, and suppose HeH is stratifying in the derived sense, so He⊗ᴸ_B eH→HeH is an isomorphism. Suppose every ordinary new fᵢ(H/HeH) has finite injective dimension over H and id(_H H)≤2. Any finite right H-module of finite injective dimension has projective dimension at most two by the nonnegative injective coresolution argument. Hence fᵢHeH has projective dimension at most one from its sequence into fᵢH. Stratification identifies this module with (fᵢHe)⊗ᴸ_B eH. A minimal B-projective resolution induces an H-projective resolution since Tor is zero, and it remains minimal since rad B=e(rad H)e. Therefore pd_B(fᵢHe)≤1.

There is a different obstruction that only needs a full comparison of local categories. Suppose the right regular perpendicular of B is carried equivalently to the right regular perpendicular of H by RHom_B(He,−), and both left regular dimensions are at most two, with the old localization nonzero. In the compact localization write Gᵢ=L_B(eᵢB). The localized fᵤH then represents evaluation of RHom_B(fᵤHe,−), hence corresponds to L_B(fᵤHe), by enriched adjunction or Yoneda on the full local categories. Every localized old eⱼH corresponds to Gⱼ. If fᵤHe≅I(P)/P for a primitive right projective P, where I(P) is its injective envelope, its image is L_B(P)[1]. Consequently Hom(L_B(P),Gⱼ[1]) must vanish for every j: any such map would be of degree two from the new localized projective to an old one, above the bound one on the nonzero regular localization of H. In particular a single construction of this kind cannot impose the first-cosyzygy test for every label. This requires the equivalence on full local categories; a one-direction assertion for ordinary objects suffices neither for Yoneda nor for the claimed bound.

A small two-way algebra shows that the triangular obstruction can already fail as an ordinary projective-dimension statement. Let B be the radical-square-zero algebra on j→t and j→u→v. The old projective Pₜ=Sₜ has injective envelope the length-two module with top Sⱼ and socle Sₜ. Its first cosyzygy is Sⱼ of projective dimension two, using ΩSⱼ=Sₜ⊕Sᵤ and ΩSᵤ=Sᵥ. Form H₁ with arrows j→t, j→s→u→v and the single zero path s→u→v. The old corner at j,t,u,v is B. The kernel of the projective cover of Sⱼ over H₁ is Pₜ⊕Pₛ, so the inflated Sⱼ has projective dimension one. The simple at s has first syzygy Sᵤ of projective dimension one. The other simples have projective dimension at most one. Thus H₁ has global dimension two. This insertion is also End_B(B⊕Sᵤ), since the original map Pᵤ→Pⱼ through the arrow j→u factors as Pᵤ→Sᵤ→Pⱼ; the quiver calculation alone suffices.

Adjoin another source a to H₁ with crossing row the ordinary right H₁-module Sⱼ. The total H has global dimension two: the new simple has first syzygy Sⱼ of projective dimension one, and the old projective resolutions remain projective. At the original corner e the new row fₐHe is exactly Sⱼ=I(Pₜ)/Pₜ, of projective dimension two over B. The two-way crossing through s is essential. In fact the product from fₐHe⊗ᴸ_B eHfₛ to fₐHfₛ vanishes on the degree-zero tensor k, since the new length-two path a→j→s is zero while the original components are one-dimensional. Thus HeH is not stratifying. Both regular perpendiculars vanish in this finite-global-dimension example; it exhibits how to lower the projective dimension of a crossing row, without transferring asymmetry.

The corresponding general candidate is H₁=End_B(B⊕ΩN) for N=I(P)/P. With T=B⊕ΩN, the injection ΩN→P₀ in the projective presentation of N gives a monomorphism of represented H₁-projectives Hom_B(T,ΩN)→Hom_B(T,P₀). Its cokernel X has projective dimension at most one and restricts to N on B. A scalar source over H₁ using X therefore supplies the desired new row whenever H₁ has the required regular bounds. The general construction alone proves neither pd_(H₁) D H₁≤2 nor the comparison of perpendiculars with B. If that comparison is a full equivalence, the positive-arrow obstruction already excludes all positive-degree tails.
