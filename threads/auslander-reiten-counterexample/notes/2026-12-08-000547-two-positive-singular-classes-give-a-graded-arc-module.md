# Two positive singular classes give a graded Auslander–Reiten module

Date: 2026-12-08T00:05:47+09:00
Agent: Codex
Status: proved/agent. Independent review and owner check are outstanding.

Let k be a field of characteristic zero and let D denote k-duality. For a module X over a finite-dimensional algebra B, its singular self-maps of degree n are the maps X → X[n] in the bounded derived category modulo perfect complexes. Denote their graded vector space modulo the scalar identity by V_B(X). An ordinary module X is exceptional if End_B(X) = k and Extⁱ_B(X,X) = 0 for i > 0.

## The theorem for two modules

Let B₁ and B₂ be split basic finite-dimensional algebras. Assume that both regular modules of each algebra have finite injective dimension. Give each Bᵢ a nonnegative grading for which (Bᵢ)₀ has finite global dimension. Take a finite graded Bᵢ-module Xᵢ which is exceptional after forgetting the grading. Assume the following for i = 1,2.

- Vᵢ = V_{Bᵢ}(Xᵢ) is nonzero and concentrated in strictly positive degrees.
- There is a k-valued linear combination ℓᵢ of the vertex dimensions which is zero on every projective Bᵢ-module and is nonzero on Xᵢ.

**Theorem.** There is a finite-dimensional nonnegatively graded algebra Λ and a finite graded nonprojective Gorenstein-projective Λ-module Z. Put B = B₁ ⊗ B₂ with the total grading. We may take Λ₀ = B₀ × B₀. After forgetting the internal grading the reduced singular self-maps of Z satisfy

    V_Λ(Z)ⁿ ≅ ⨁_{p+q=1−n} D(V₁ᵖ ⊗ V₂ᑫ).

Their products are zero. The enhanced singular endomorphism algebra is quasi-isomorphic to k ⊕ V_Λ(Z) with this multiplication and zero differential. For all i > 0 we have Extⁱ_Λ(Z,Z ⊕ Λ) = 0. In particular, if the inputs have just one additional scalar self-map each, in degrees r,s ≥ 1, then the output has just one in degree 1−r−s. Two classes of degree one give degree −1. All occurrences of r,s,n in this formula denote cohomological degrees.

**The tensor product.** Put X = X₁ ⊗ X₂. The Künneth formula gives RHom_B(X,X) ≃ k. The tensor-product formula for exceptional modules gives V_B(X)ʲ ≅ ⨁_{p+q=j−1} V₁ᵖ ⊗ V₂ᑫ. One way to see this shift is to use the triangle from maps of finite support on projective resolutions to ordinary maps and then to singular maps. For an exceptional nonperfect module the reduced singular maps are the cohomology of the finite-support complex shifted by one. The finite-support complexes tensor on external products, giving the formula. In this case V_B(X) is nonzero and lies in degrees at least three. Each input and the tensor product still have a positive singular self-map. [External tensor product, including the shift](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md#the-external-tensor-product-in-singularity-categories)

Give the simple at a pair of vertices the product of their two weight coefficients. The resulting weight ℓ vanishes on B-projectives and detects X. Indeed the indecomposable projectives are the external products, and evaluation of ℓ on an external product is the product of the two evaluations. Tensoring finite injective resolutions of the left and right regular modules shows that B is Iwanaga–Gorenstein. The tensor products of finite injectives are injective by k-duality. Also B₀ = (B₁)₀ ⊗ (B₂)₀ has finite global dimension, since its simples are external products and their projective resolutions tensor. The two inputs and X all have positive Ext into their respective regular algebras in some degree. Otherwise the finite-support complex would have cohomology only in nonpositive degrees, so in positive degrees the singular and ordinary self-maps would agree.

**Dualizing the singular maps.** Here we use the shifted-induction construction with the Euler derivation. For an ordinary exceptional X over a split basic Iwanaga–Gorenstein B, the hypotheses for that construction are scalar degree-zero singular endomorphisms and a weight detecting X as above. The triangular algebra in that construction gives, before any further symmetric extension,

    V_Λ(Z)ⁿ ≅ D V_B(X)²⁻ⁿ.

For the shifts, put E = B ⋉ DB, the symmetric trivial extension. Induction from B followed on the input side by restriction is represented by I = E ⊗ᴸ_B E. Stable duality over E identifies the stable maps from X into (I ⊗ᴸ_E X)[−1] in degree n with the dual of the singular self-maps of X over B in degree −n. The trace of the identity is ℓ(X) ≠ 0. The grading which puts DB in degree one gives an operation acting as multiplication by w on maps of weight w. It removes the nonzero weights in characteristic zero. At weight zero the trace identifies the two constant terms, leaving one identity. The connecting homomorphism for the kernel defining the crossing bimodule and then the one for the cone of the arrow raise each remaining degree by two. This gives the displayed formula. The tensor-product formula now gives the theorem on graded vector spaces. [Euler derivation and the two connecting homomorphisms](2026-11-28-145353-the-euler-derivation-and-self-extensions-from-singular-morphisms.md#the-self-extension-calculation) · [The bimodule from the first variation of a trace](2026-11-28-162132-singular-traces-and-the-connecting-bimodule.md#the-bimodule-for-the-first-variation) · [Hongxing Chen, triangular cone construction](https://arxiv.org/abs/2611.12176v1)

In a complete projective resolution of the cone, the maps from the first projective column to the second are zero term by term. Thus the strictly off-diagonal maps form a square-zero differential graded ideal of its endomorphism algebra. The same calculation of the kernel of the commutator with the arrow gives precisely the scalar identity as the image in the cohomology of the diagonal quotient. All the additional classes consequently have cycle representatives in the ideal. Take a k-linear choice of these representatives and adjoin the identity. This gives the claimed quasi-isomorphism of unital differential graded algebras. Its cohomology in positive degrees is zero by the formula for n. For a Gorenstein-projective module positive self-Ext agrees with positive singular self-Hom and positive Ext into the regular module vanishes. The singular identity proves nonprojectivity. [The two projective columns and formality](2026-11-28-155726-graded-dual-numbers-from-regular-kronecker-modules.md#why-the-whole-generated-category-is-determined)

## Preserving the nonnegative grading

The grading on B and the grading used to differentiate the action have different purposes. Keep both during the construction. Give b in Bⱼ bidegree (j,0) and λ in D(Bⱼ) bidegree (−j,1) in E. Give X its original grading in the first coordinate and put it in degree zero in the second. The regular bimodule with first-order right action used in the trace construction is

    P = E ⊗ k[ε]/(ε²),    x · e = x e (1+ε)ʷ

for e of second degree w. Here ε has bidegree (0,0). The bimodule I[−1] has a finite bigraded stable representative Y projective on both E-sides. Indeed I is a bounded bimodule complex perfect on each side since B is Iwanaga–Gorenstein. Take a bigraded resolution and a sufficiently high syzygy, then undo its shift in the graded stable category over the Frobenius algebra Eᵉ. The one-sided restrictions are projective since their stable classes vanish. Graded syzygies and cosyzygies exist since the Frobenius form of E has a single bidegree.

The ungraded trace construction gives a stable bimodule map g:P → Y. Under P ⊗_E X ≅ X ⊕ εX its evaluation is zero on the constant copy and spans the line of stable maps from the ε copy to Y ⊗_E X. The target line is dual to End_{D_sg(B)}(X) = k. The displayed decomposition of P ⊗_E X is an isomorphism also with both gradings, since the ideal DB annihilates X. Thus this line occurs in a single bidegree. Decompose g into homogeneous components and retain that bidegree. Its evaluation has both required components. This decomposition is valid in stable Hom: between finite graded modules every map is a finite sum of homogeneous maps, and a factorization through a projective decomposes into such factorizations through shifts of a graded free module. Shift the bidegree of Y to make the chosen map homogeneous of bidegree zero. Its second-coordinate normalization is precisely the one required by the Euler calculation, since all the stable maps to Y ⊗_E X there have the same second weight by restriction and duality.

Add a bigraded projective bimodule surjection onto Y and let F be the kernel of the resulting surjection P ⊕ P′ → Y. The sequence splits on each E-side, so F is projective on both sides. The constant copy X → P ⊗_E X now has a homogeneous stable lift to F ⊗_E X by exactness. The cone of the corresponding map between the two columns gives the graded module Z over the triangular algebra with diagonal E,E and lower-left F.

The module itself can be written as a pushout. Take a homogeneous representative v:X → F ⊗_E X of the lift and a graded injection j:X → J into a graded injective E-module. The source vertex of Z is X. Its target is

    ((F ⊗_E X) ⊕ J) / {(v(x),−j(x)) | x ∈ X},

with the arrow induced by inclusion of F ⊗_E X. Indeed the injection of the column (0,X) into (0,J) has projective target over Λ and Gorenstein-projective cokernel. Its pushout along the map to (X,F ⊗_E X) represents the cone in the stable category of Gorenstein-projectives.

Take an integer m > max{j | Bⱼ ≠ 0} and use total degree a + mw for bidegree (a,w). Then E is nonnegative with degree-zero part B₀. Since F is finite-dimensional, a single additional internal shift puts its entire lower-left entry in strictly positive degrees. Shifting the target vertex of each graded triangular module by this same amount preserves its defining arrow and induces the identity on underlying ungraded modules. Thus Λ₀ = B₀ × B₀, and the original vanishing and nonprojectivity hold for this graded realization.

## Two Kronecker representations over the rationals

Let H be the path algebra of the two-arrow Kronecker quiver over ℚ. Let θ fix the first arrow and double the second. Put T = H ⋉ (DH)θ, with the right action twisted by θ. Inflate the representations V₁ and V₃ from H to T. Each Vλ has one-dimensional vertex spaces and arrow maps 1 and λ. The two values 1 and 3 lie in different doubling orbits. Over T, Ω²Vλ ≅ V₂λ and each Vλ has a nonzero first self-extension. Put

    C = End_T(T ⊕ V₁ ⊕ V₃)

using right T-modules. Let S be the simple left C-module at V₁. The ordinary resolution in the local-system construction gives RHom_C(S,S) ≃ k, RHom_C(S,C) ≃ DS[−2], and C has finite regular injective dimension on both sides. The weight (1,1,−2,−2) vanishes on the projectives and takes value −2 on S. The finite-support complex for S is k[−2], so the extra singular self-map of S lies in degree one. In particular S itself has nonzero Ext²_C(S,C). [Two Kronecker local systems, their resolutions and the weight](2026-11-28-155726-graded-dual-numbers-from-regular-kronecker-modules.md#a-source-before-any-counterexample) · [The projective covers and the two orbits](2026-11-28-143046-semibricks-cartan-forms-and-local-systems-on-a-cycle.md#rank-one-local-systems-on-an-alternating-cycle)

There is a grading on C with C₀ = k⁴. Give the arrows of H degree two and its idempotents degree zero. Put the dual of Hⱼ in degree 4−j of T. Give each Vλ source degree one and target degree three. In End_T(T) the degree-zero maps form k². A map from T to a Vλ is determined by the images of the idempotents in degrees one or three. A map from Vλ to T takes its generator of degree one into DH because the right annihilator condition m·DH = 0 forces m ∈ DH. This follows from faithfulness of the H-action on DH. The ideal DH lies in degrees two and four. Thus maps in both directions have positive degree. The two Vλ have scalar endomorphisms and zero Hom between them. This proves the assertion about C₀, and S is graded in degree zero.

Apply the theorem to two copies of (C,S). The resulting ordinary algebra has Λ₀ ≅ ℚ³² and 32 simple modules. Its graded module Z has one scalar singular self-map in each of degrees 0 and −1 and no others. This gives the grading in the original Type I condition. The ungraded two-circle construction and the rule 2−j already occur in the November records. The grading here applies to the trace construction and leaves open the separate question for the 39,632-dimensional square-zero algebra. [Comparison with the recent cubic example](2026-12-07-235448-the-two-projectives-in-the-reflected-kronecker-circle.md)

More generally, for m ≥ 2 take the first input to be (C,S) and the second to be (C,S) tensored with itself m−1 times. The latter is exceptional, its single reduced singular group is in degree 2m−3 by the tensor formula, and the product weight takes value (−2)ᵐ⁻¹ on its module. The output therefore has one extra scalar line in degree 3−2m over an algebra with degree-zero part ℚ^(2·4ᵐ). This gives the degrees −1, −3, −5, … from the same two ordinary Kronecker representations.

## Stable duality of the join

For finite based complexes U,V whose reduced rational cohomology gives the two input vector spaces, the formula is the reduced rational cohomology of the twice-suspended Spanier–Whitehead dual of their join, taken after passage to reduced suspension spectra. Indeed the join adds one to the sum of degrees, stable duality reverses the cohomological degrees and takes linear duals, and the two suspensions then add two. In particular Σ² D_SW(S¹ * S¹) ≃ Σ² S⁻³ ≃ S⁻¹ in spectra. The identity is adjoined separately. This comparison concerns the reduced graded vector spaces. Realizing maps of spaces by maps of the constructed ordinary algebras or modules is a further question. [Duality of finite spectra and spheres](https://services.math.duke.edu/~kgw/8803_Stable/L8_SW_Duality.pdf#page=4)

## Canonical implications

The tensor formula for ordinary exceptional inputs and shifted induction give the degree 1−r−s for a pair of positive singular classes. The construction carries a compatible nonnegative grading whenever the input algebras and modules have the gradings in the theorem. The first-order trace on the two regular Kronecker representations therefore supplies the original graded Type I pattern without assuming an Auslander–Reiten counterexample.
