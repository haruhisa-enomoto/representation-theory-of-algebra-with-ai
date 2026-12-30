# Two finite arguments for the graph on the three layers

Date: 2026-12-12T18:59:53+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

In the [window proof](2026-12-12-182911-two-localizations-of-the-same-three-layers.md) one can get the roofs and the required filtration directly by triangles. This supplies the two facts used to correct the bimodule. Use cohomological shifts and work in derived categories of dg modules.

## Getting roofs from tests

Let ℓ ⊣ r have fully faithful right adjoint with image 𝔈^⊥, where 𝔈 is a set of compact objects. Orthogonality includes all shifts. Then the compact kernel of ℓ is thick(𝔈). Moreover every map ℓX→ℓY with X compact is represented by a roof

    X ← X′ → Y

with X′ compact and cone of the back arrow in thick(𝔈).

Start with Y₀=Y and form triangles

    Aₙ → Yₙ → Yₙ₊₁ → Aₙ[1]

where the first arrow evaluates one copy of each shifted test per map into Yₙ. Let Y∞ be the sequential homotopy colimit. Mapping out of a compact into Y∞ gives the colimit of maps, by the direct-sum triangle for that homotopy colimit. Thus Y∞ lies in 𝔈^⊥. Each test is killed by ℓ by adjunction, so Y→Y∞ becomes invertible under ℓ. Hence the given map comes from X→Y∞, which factors through some Yₙ.

To step back from a map X→Yₙ₊₁, factor its composite to Aₙ[1] through a finite subsum. Replace X by the fibre of that map to the finite subsum. The resulting composite to Aₙ[1] vanishes, giving the lift to Yₙ. The new source is compact and the back arrow has cone in thick(𝔈). Repeat. The composite back arrow has the same cone property by the octahedral axiom.

If X is compact and ℓX=0, run the construction at Y=X. The map X→Y∞ is zero, so X→Yₙ is zero for some n. Then X→Yₙ₋₁ factors through Aₙ₋₁, hence through a finite subsum. Precompose by the fibre of this factorization to make the composite zero already at stage n−1. Repeat to obtain a zero map to X with cone in thick(𝔈). Thus X belongs to that thick subcategory. For arbitrary X killed by ℓ the same tower exhibits X in the localizing closure of 𝔈, by taking the homotopy colimit of the fibres of X→Yₙ.

## Removing retracts

Let Q have finite-dimensional endomorphism algebra and no positive self-maps in an idempotent-complete triangulated k-category. Every object of thick(Q) is a finite successive extension of shifts of indecomposable summands of Q.

Indeed let 𝒯[a,b] consist of successive extensions with factors in add(Q)[a], …, add(Q)[b] in that order, the earlier factor mapping into the extension. Here add denotes finite sums and summands. Any finite extension can be put in that order since an inverted adjacent pair splits by the positive vanishing. One uses associativity of extension by the octahedral axiom.

These classes are closed under summands by induction on b−a, the case a=b being clear. For X in the class take its triangle A→X→X′ with A in add(Q)[a] and X′ in 𝒯[a+1,b]. Since Hom(Q[a],X′)=0, the first map is a right approximation. The induced surjection from Hom(Q[a],A) onto Hom(Q[a],X) splits as the projective cover plus a zero map on an extra projective. This description lifts back to the approximating objects by Yoneda on add(Q)[a]. For X=Y⊕Z the projective cover is the sum of the two covers. Thus the cone of the minimal approximation to Y is a summand of X′, so belongs to 𝒯[a+1,b] by induction. This gives Y∈𝒯[a,b]. The union therefore is thick, and splitting each factor into its indecomposables proves the assertion.

## Application

Apply the first argument to π and gπ of the window proof, with the link tests and then the added three-term tests. Dualizing perfect modules gives the roof assertion for Φ on right modules. Apply it also to π on the first side of B–L bimodules, with test P⊠L_L. The unit and locality are detected on the underlying B-module. It follows that the error N belongs to thick(P⊠L_L).

Use the second argument with Q=P⊠L_L. Its positive maps vanish and its endomorphism algebra is End(P)⊗H⁰L because P is tilting and L connective. The indecomposable summands are P_a⊠e_i L for indecomposable summands P_a of P and the vertices i. Indeed their endomorphism algebras are local, since quotienting by the nilpotent radical of the second factor leaves End(P_a), and the listed objects sum to Q with multiplicities. This gives the finite tower used in the [correction by cones](2026-12-12-182911-two-localizations-of-the-same-three-layers.md#a-graph-on-the-window) without a further localization theorem or a change of categories for the filtration.
