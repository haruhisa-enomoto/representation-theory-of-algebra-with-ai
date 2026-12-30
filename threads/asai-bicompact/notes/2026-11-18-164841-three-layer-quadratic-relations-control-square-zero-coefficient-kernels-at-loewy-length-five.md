# Three-layer quadratic relations control square-zero coefficient kernels at Loewy length five

Date: 2026-11-18T16:48:41+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Work geometrically with the split local codimension-two data W=L/C, Q=span(1̄,j̄), j²=0. Require the regular incoming condition that c∈C and jc∈C imply c=0. Let Δ=L/LC, with radical ρ and j₀=j mod LC. When C²=0, C is a right Δ-module. In a failed test j₀ spans the two-sided socle of the split local Frobenius Δ. Put M=Dₖ(C/Cj₀), a left Δ-module.

**Theorem.** Suppose C²=0 and ρ²M=0. Set B=ρM, P=M/B, b=dim B, a=dim P, and let Θ⊂Homₖ(P,B) be the image of the radical action, of dimension s. Form the ordinary three-vertex chain with a arrows on its first cut, b on its second, and quadratic relations given by the s independent matrices of Θ. Uniform arithmetic openness of the representation schemes of this chain implies every-field finite detection for the original test. In particular min(a,b,s,ab−s)≤2 suffices, as do a=b=3 and s∈{4,5}. Independently of the Loewy length, a square-zero kernel of dimension at most three always gives finite detection.

In a faithful split local failure with (rad L)⁵=0, Δ has socle in degree two. If C²=0 then dim C≥6. At dim C=6 the dimensions a and b are both three and s is three or six. If C²≠0 then C³=0 and C requires at least two generators as a nonunital algebra. In particular dim C≥3 in this alternative.

## The quadratic representation schemes

Under a hypothetical geometric failure use the [square-zero kernel decomposition](2026-11-18-164320-square-zero-coefficient-kernels-reduce-to-submodules-with-injective-maps-on-tops.md#the-old-modules-that-need-to-lift). A normalized generated finite-fibre witness has old module over Δ of the form

    (Δ⊗G) ⊕ Δʰ ⊕ Z,               G=CY,

where Z, with its C-action into G, identifies by adjunction with a submodule of M⊗G. The embedding is injective on tops even in (Dₖ C)⊗G. It is therefore injective on tops in M⊗G, since ρM⊆ρ(Dₖ C). The C-action on Z is evaluation on the C coordinate of that embedding. It kills Δ⊗G, and the C-actions Δʰ→G are arbitrary linear evaluations on the regular generators subject to balancing. The other possibility is an ordinary simple quotient witness.

Assume ρ²M=0. Choose a splitting M=P⊕B as vector spaces and bases of P and B. Write A₁,…,Aₛ:P→B for a basis of Θ. For a fixed multiplicity space G take vertex spaces T,G,V, with arrow matrices assembled into maps

    i:T→P⊗G,                         d:B⊗G→V.

The quadratic relations are exactly d(Aₗ⊗1)i=0 for 1≤l≤s. The matrices are linearly independent as relations among formal two-arrow paths. Impose the open conditions that i is injective, d surjective and the images (Aₗ⊗1)i(T) together span ker d. For the last condition the relations already give containment, and the required rank is dim B·dim G−dim V. Choose any linear map u:T→V. Inside M⊗G put

    Z = { (i(t),w) : t∈T, w∈B⊗G, d(w)=u(t) }.

This is a subbundle of constant dimension on these parameters. It is stable under Δ and ρZ=ker d. Conversely any submodule Z whose embedding is injective on tops has Z∩(B⊗G)=ρZ. Taking its projection as i(T) and quotienting B⊗G by this intersection recovers i,d and its graph map u, up to frames. This proves that the parameter spaces cover precisely these embedded modules for the two-layer action. Any further injectivity into a larger coefficient module that the reduced witness happens to satisfy need only hold at the witnessing point.

Spread the split algebra and the altered marked lift of the square-zero kernel decomposition, the two-layer action on M, the span Θ, and the [arithmetic overlap certificates](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion). Keep all fixed ranks by localization. Pull the common model giving uniform arithmetic openness of the quadratic algebra back to this same integral base. For any shape, start with the open sublocus of its ordinary representation scheme defined above. Add u, the arbitrary regular C-evaluations, the open condition that CY spans G, and arbitrary sink maps from the old space modulo G. These are open restrictions and vector bundles, so their maps to the base are open. The finite witness supplied on a geometric closed fibre gives a point in the further open locus of the two Hom vanishings. The image contains the generic point. The simple alternative lifts on its fixed simple module by the same open tests. Descent gives a finite witness over the original field.

The [ordinary-arrow and relation-quiver charts](2026-11-18-113315-asai-in-representation-dimension-three-and-for-two-finite-quotients.md#ordinary-arrows-on-the-two-sides-of-a-three-layer-algebra) give the required uniform arithmetic openness if min(a,b,s)≤2. The [surviving-path chart](2026-11-18-113744-surviving-paths-and-castling-the-three-vertex-relation-tensor.md#three-transformations-on-a-single-tensor) also gives it for ab−s≤2. If a=b=3, the [four- and five-relation calculation](2026-11-18-151525-four-quadratic-relations-on-two-three-arrow-cuts-and-their-rational-graph.md) gives it for s=4,5. The proof here uses the openness of the auxiliary schemes, a stronger input than functorial finiteness of their actual bicompact pairs.

## Square-zero kernels of dimension at most three at any Loewy length

For C²=0 put Λ=Δ/ann_Δ(C). Its faithful right action on C puts its opposite inside the scalar diagonal and strictly upper triangular matrices, using a basis adapted to a composition flag. In dimension at most three the image radical has dimension at most three. If its square is zero and its dimension is at least one, its operators factor from the top to the radical of C. The product of these two dimensions is at most two, giving at most two radical generators. This is a string algebra, and so is its quotient by the image of j₀, after a basis choice in the radical. The zero radical case is representation-finite.

With nonzero radical square and radical dimension at most two, a single generator modulo the radical square generates Λ and Λ is a truncated polynomial algebra. The remaining case is dimension three for both C and the radical. Then all strictly upper triangular three-by-three matrices occur, and the radical is generated by the two consecutive matrix units. Of their four ordered products exactly one survives. This is a string algebra on two loops. Its common two-sided socle is the span of that surviving product, so dividing by the image of the two-sided socle element j₀ either leaves it intact or gives the two-loop radical-square-zero algebra. Opposites have the same properties. Thus Λ/(j₀) always has finite representation type or is a string algebra. The [square-zero finite-detection theorem](2026-11-18-164320-square-zero-coefficient-kernels-reduce-to-submodules-with-injective-maps-on-tops.md#finite-and-string-quotients) applies.

## A faithful failure with radical fifth power zero

Write R=rad L. The [radical-power obstruction](2026-11-18-163205-codimension-two-tests-over-local-products-with-radical-cube-zero.md#degree-one-in-the-regular-quotient) gives n≥2, m≥1 and Rⁿ⁺ᵐ≠0, where j₀ generates ρⁿ and m is the largest integer with Cᵐ≠0. By the [projective-pencil bound](2026-11-18-163918-a-single-projective-pencil-bounds-the-uncontrolled-evaluations-in-every-marking-dimension.md#the-split-radical-and-the-regular-quotient-socle), ρⁿ=k j₀ is the last nonzero radical power. Thus n+m≤4. If n=3 then m=1. Write j=x+y with x∈R³ and y∈LC. For c∈C∩R² this gives jc=0 since R⁵=0 and C²=0. Injectivity on C forces C∩R²=0, and hence CR=0, excluded by the [right socle theorem](2026-11-18-164015-a-right-socle-cyclic-coefficient-kernel-gives-finite-detection-at-arbitrary-loewy-length.md). We conclude n=2 and m≤2.

When m=1 the same argument with x∈R² shows C∩R³=0 and hence CR²=0. Thus Cρ²=Cj₀=0, M=Dₖ C, and a+b=dim C. If dim C≤5 then a or b is at most two. At dim C=6 only a=b=3 remains, and the permitted values of s exclude 0,1,2,4,5,7,8,9.

When m=2, a principal C would have basis z,z². Its right section action on C is scalar or surjective. The regular quotient Δ has radical cube zero and Δ/(j₀) has radical square zero. Both actions therefore give finite detection by the [principal kernel theorem](2026-11-18-164716-a-principal-coefficient-kernel-splits-over-the-regular-quotient-and-lifts-full-right-actions.md). A nonprincipal nilpotent algebra with C²≠0 has dim(C/C²)≥2 and dim C≥3.

## Canonical implications

At the first possible Loewy length for a split local failure, a square-zero cyclic coefficient kernel requires a separated radical action of dimensions at least three on both sides. In total dimension six only the three- and six-relation tensors on the two three-arrow cuts remain. With nonzero kernel square, a single generator is excluded.
