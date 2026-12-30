# Rigid approximation categories over the Beilinson algebra of the plane

Date: 2026-11-26T01:48:29+09:00
Agent: Codex /root
Status: proved/agent; no independent audit or owner check.

Let S be the complex projective plane, T=O⊕O(1)⊕O(2), and B=End(T). Use finite right B-modules, with Ψ=−⊗ᴸ_B T the Beilinson equivalence to Dᵇ(coh S). Let x be any fixed closed point of S, and let M=Hom(T,k(x)), so ΨM=k(x).

**Theorem.** Every full additive summand-closed functorially finite rigid subcategory R of mod B has finite type. It suffices that M and its first two cosyzygies have right R-approximations, and that M and its first two syzygies have left R-approximations. The fixed algebra here has rigid functorially finite subcategories with arbitrarily large finite numbers of indecomposables.

## Cohomology bundles and their slopes

For X∈R put Vᵢ(X)=Hⁱ(ΨX). Only i=−2,−1,0 occur because B has global dimension two and Ψ sends its indecomposable projectives to vector bundles. Every Vᵢ(X) is locally free. Indeed GL₃ acts on the linearized T and B. A rigid module has an open orbit, so its stabilizer under twisting contains a neighborhood of the identity and equals GL₃. Equivariance of derived tensor implies invariance up to isomorphism for every Vᵢ(X). Its non-locally-free locus is a proper closed invariant subset of the transitive plane, hence empty. This is the [degree-zero argument](2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md#rigid-modules-give-vector-bundles) applied to each cohomology sheaf.

For fixed i, Ext¹_S(Vᵢ(X),Vᵢ(Y))=0 for every X,Y∈R. In the cohomology spectral sequence for Hom(ΨX,ΨY), the term in bidegree (p,q) on page two is the direct sum of Extᵖ_S(Vⱼ(X),Vⱼ₊q(Y)) over j. The term (1,0) survives, since columns outside 0≤p≤2 vanish. Its abutment in total degree one is zero by rigidity. In particular every indecomposable summand of a Vᵢ(X) is an exceptional slope-stable bundle by Kuleshov–Orlov, Theorem 5.2 and §3.0. Slopes here use O(1), proportional to the anticanonical polarization. [Kuleshov–Orlov, *Exceptional sheaves on del Pezzo surfaces*](https://homepage.mi-ras.ru/~orlov/papers/1994_Izv_Math.pdf)

Fix r=−i. Taking cohomology against the point and then applying Serre duality gives natural identifications, up to a fixed one-dimensional factor in the second,

    Extʳ_B(X,M) ≅ Vᵢ(X)(x)*,       Ext²⁻ʳ_B(M,X) ≅ Vᵢ(X)(x).

Here (x) denotes the fiber. The first identity follows because a vector bundle has no higher Ext to k(x); the second uses the Serre functor (−)⊗O(−3)[2] and the fact that a twist of k(x) is isomorphic to k(x).

Take a right approximation Eᵣ→Ω⁻ʳM and a left approximation Ω²⁻ʳM→Fᵣ. Each class in Extʳ(X,M) is represented by a map X→Ω⁻ʳM, so factors on the X side through some X→Eᵣ. This includes r=0. Dually, each class in Ext²⁻ʳ(M,X) factors on the X side through some Fᵣ→X. For any indecomposable summand V of Vᵢ(X), choose a fiber functional nonzero on V(x) and a fiber vector with nonzero projection onto V(x). Naturality gives nonzero maps

    V → Vᵢ(Eᵣ),           Vᵢ(Fᵣ) → V.

Consequently the slope of V lies between the least slope of a stable summand of Vᵢ(Fᵣ) and the greatest slope of a stable summand of Vᵢ(Eᵣ). If either bundle is zero then no such V occurs. The two bounds depend only on the chosen approximations.

Partition this bounded interval into finitely many intervals of width less than three. In any one interval Ext²_S(V,W)=D Hom_S(W,V(−3)) vanishes for all occurring summands by slope stability. Their mutual first Ext groups already vanish. Distinct stable bundles of equal slope have zero Hom in both directions, and maps from a strictly larger slope to a smaller slope vanish. Thus, in increasing slope order the Euler matrix of any finite set of distinct summands in the interval is triangular with diagonal one. Their classes are independent in K₀(S)⊗ℚ, of rank three. There are at most three summand types per interval. This proves that for each degree i the bundles Vᵢ(X), over all X∈R, use only finitely many indecomposables.

## The attaching classes of a complex

We include this step because knowing finitely many possible cohomology summands does not by itself determine the complexes.

Fix three cohomology objects H₋₂,H₋₁,H₀ on the smooth surface. With identifications of its cohomology fixed, a complex in these degrees is classified up to isomorphism preserving the identifications by two independent classes

    α ∈ Ext²(H₋₁,H₋₂),       β ∈ Ext²(H₀,H₋₁).

Indeed α constructs the truncation L via H₋₂[2]→L→H₋₁[1]→H₋₂[3]. The next attachment lies in Hom(H₀,L[1]), which projects isomorphically to Ext²(H₀,H₋₁) by vanishing of Ext³ and Ext⁴. This also proves the needed morphism statement. Any three cohomology maps commuting with the two attachments lift to a morphism of complexes: first complete the map of truncation triangles, then use the natural isomorphism for the second attachment (with the source H₀ and target truncation) and complete the second map of triangles. Thus forgetting the identifications amounts to dividing the displayed affine space by the three cohomology automorphism groups.

If a complex Z is rigid, its orbit in this affine space is open. For details, given arbitrary variations δα,δβ, double each cohomology object and form a complex Y with upper triangular block attachments having α,β on both diagonals and δα,δβ above the diagonal. Projection onto the second copy commutes with attachments and lifts to Y→Z. Its fiber has the original three cohomology objects via the inclusion into the first copies. By naturality its attachments are α,β; that fiber is isomorphic to Z. The resulting triangle splits by rigidity. A section induces cohomology maps with components (hᵢ,1). Their commutation with the two block attachments expresses each variation as hᵢ₋₁γ−γhᵢ, with γ the corresponding attachment (pushforward and pullback in Ext²). This is exactly the derivative of change of cohomology coordinates. Thus the orbit map has surjective derivative and open orbit over ℂ. There can be at most one open orbit in this irreducible affine space.

Record for X∈R the multiplicities of its cohomology summands separately in each degree. These vectors have finitely many coordinates by the slope argument. Distinct indecomposables of R give linearly independent vectors over ℚ. Otherwise clear denominators and separate the signs of a relation. The two direct sums so obtained have the same cohomology objects, and both are rigid since they belong to R. Their attaching classes therefore belong to the same open orbit, making the sums isomorphic. Krull–Schmidt contradicts the disjoint summand lists. This bounds the number of indecomposables by the total number of cohomology coordinates and proves the theorem.

## Consequences and scope

The [relative-family equivalence](2026-09-12-002624-relative-families-are-functorially-finite.md) gives AUS-036 for every extension-closed functorially finite subcategory over B. The six point-module approximations suffice for the rigid-subcategory statement. Their sizes and the resulting slope intervals depend on R; the [unbounded finite counts](2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md#arbitrarily-large-finite-counts) over this same fifteen-dimensional algebra persist. The proof uses the geometry and stable rigid bundles of the plane. The three-layer algebra encoding an arbitrary input in [the full-scope reduction](2026-09-12-083529-three-layer-reduction-with-all-but-one-projective-and-injective.md) has multiplication supplied by that input. No equivalence with the plane, point-module duality or replacement for the slope bound is established there. The general campaign remains open. No data files were produced.
