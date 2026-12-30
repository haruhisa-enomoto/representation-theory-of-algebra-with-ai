# An infinite 2-precluster tilting subcategory and its possible completions

Date: 2026-11-26T09:04:16+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner checking.

Let k be ℂ or the algebraic numbers. Let A be the 16-dimensional tubular canonical algebra of type (2,2,2,2) with marked points ∞,0,1,−1, put Λ=A⊗A, and take its symmetric trivial extension Γ=Λ⋉DΛ, of dimension 512. In finite right Γ-modules there is an infinite 2-precluster tilting subcategory P. It contains a subcategory of the same kind for which every ordinary point of the product of the two weighted lines is perpendicular. Enlarging by a single finite orbit removes all these points from the perpendicular. Over both fields a 2-cluster tilting completion of P would still require infinitely many new indecomposable classes. Over ℂ the [deformation obstruction](2026-11-26-090208-deformation-classes-obstruct-cluster-tilting-in-tensor-products.md) rules out every completion.

A 2-precluster tilting subcategory is a functorially finite rigid generator-cogenerator closed under the higher translations τ₂ and τ₂⁻, up to their projective and injective conventions. Its left and right Ext¹-perpendiculars coincide. To be 2-cluster tilting it must also equal this common perpendicular. [Iyama–Solberg, version 2, source lines 914–929 and 1048–1079](https://arxiv.org/abs/1608.04179v2)

## Passing to the symmetric algebra

Use the [tubular construction](../../auslander-questions/notes/2026-11-26-050423-infinite-functorially-finite-rigid-tubular-product-family.md). Its R in mod Λ consists of summands of finite sums of modules Xᵢ corresponding to exceptional external products Eᵢ⊠Fᵢ. The slopes can all be taken in a bounded rectangle above the slopes of the canonical tilting bundle. Different labels have the same strict order in both coordinates. R is infinite, rigid and functorially finite. Use hats for inflation from Λ to Γ.

Write W X for the simultaneous canonical-line twist of both factors of a product. On the curve the derived Serre functor is the canonical twist followed by [1]. In the grading group the canonical element is 2c−∑xᵢ, with 2xᵢ=c, so its double is zero and the twist preserves slope. On an external product X the derived Nakayama functor ν=−⊗ᴸ_Λ DΛ gives (W X)[2], by tensoring the two curve formulas. Here W X is again an ordinary module in the indicated high-slope range. The same applies to products of two ordinary skyscrapers. [Weighted-line Serre formula, source lines 1035 and 1055–1064](https://arxiv.org/abs/1708.05274v3)

These products have a particularly simple third syzygy. Indeed D Extʲ_Λ(X,Λ)=H⁻ʲ(νX) vanishes except at j=2. The finite projective dimension of X must therefore be two, since the top Ext of a nonzero minimal finite projective resolution into the regular module is nonzero. Tensor a length-two projective resolution of X with Γ=Λ⊕DΛ over Λ. The augmented Γ-projective complex has no middle homology, its degree-zero quotient is X̂, and its degree-two kernel is the inflated W X. For the last assertion the kernel lies wholly in the DΛ-part of the induced projective, hence is annihilated by the square-zero ideal DΛ. This proves in the stable module category

    Ω³ X̂ ≅ (W X)̂,                  Ω⁶ X̂ ≅ X̂.             (1)

For arbitrary inflated modules, stable Hom over Γ equals Hom over Λ. Every map from an inflated module to Γ lands in the annihilator of DΛ, which is DΛ itself, and every map from Γ to an inflated module kills DΛ. For a product X as above, Hom_Λ(X,Λ)=0 also implies X⊗_Λ DΛ=0. In an extension of X̂ by Ŷ the DΛ-action factors through X⊗_Λ DΛ→Y and so vanishes. Inflation therefore identifies Ext¹_Λ(X,Y) with Ext¹_Γ(X̂,Ŷ). These elementary facts are also in the [trivial-extension proof](../../auslander-questions/notes/2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md).

On the symmetric algebra Γ, τ₂=Ω³ and τ₂⁻=Ω⁻³ stably, and there is natural duality

    D Ext¹_Γ(U,V) ≅ Ext¹_Γ(V,Ω³U).

This follows from the stable Serre functor Ω or [directly from a projective resolution](../../auslander-questions/notes/2026-09-12-032056-rigid-perpendiculars-and-the-two-missing-syzygies.md). It follows using (1) that

    P₀ = add(proj Γ, R̂, Ω³ R̂)

is rigid and closed under both translations. For example Ext¹(R̂,Ω³R̂)=0 by duality, and Ext¹(Ω³R̂,R̂)=0 by the same duality and Ω⁶R̂=R̂. Inflation preserves both approximations because its right adjoint is the annihilator of DΛ and its left adjoint takes the quotient by the action of DΛ. Approximations pass to the stable category and are preserved there by the autoequivalence Ω³. Lifting a stable approximation and adjoining a projective cover or an injective envelope absorbs the maps factoring through projectives. Combining the finitely many approximations for the displayed subcategories proves ordinary functorial finiteness at every Γ-module. The projectives are injective, and the inflated Xᵢ are distinct nonprojective indecomposables. Thus P₀ is an infinite 2-precluster tilting subcategory.

## Removing the ordinary points

For a pair of ordinary points let H correspond to their exterior product of skyscraper sheaves. For every bundle product in P₀ the first extension into H vanishes because on each curve Ext¹(bundle,skyscraper)=0. By (1) and the common-perpendicular property this gives both vanishings for Ĥ against P₀. But Ĥ has a nonzero first self-extension, for instance by deforming one of the points and tensoring with the identity on the other. Thus the initial P₀ fails the required equality over both fields.

Choose an exterior product L of line bundles with both slopes strictly above the entire initial rectangle. In the stable category let V=Ω⁻¹ L̂, choosing representatives without projective summands. Put

    P = add(P₀,V,Ω³V).

For X̂ in the two bundle families of P₀, Ext¹_Γ(V,X̂)=stable Hom_Γ(L̂,X̂)=0 by slopes. The same holds for the twists and hence for Ω³V by (1) and stable shift invariance. Duality supplies the groups in the other direction. The orbit of V is internally rigid since L is exceptional, (1) applies to L, and simultaneous shifting preserves Ext¹. Adding two finite objects preserves the approximations. Thus P is again 2-precluster tilting. Now for **every** pair of ordinary points,

    Ext¹_Γ(V,Ĥ) = stable Hom_Γ(L̂,Ĥ) = Hom_Λ(L,H) ≠ 0.

The last space contains the nonzero evaluation from a line bundle at that point. This removes an entire two-parameter family from the perpendicular in both directions.

## Why no finite addition completes P

There is an open slope rectangle strictly between the first rectangle and the slopes of L in both coordinates. In this gap choose infinitely many exceptional products Yⱼ whose slopes are strictly increasing in both coordinates. Exceptional bundles exist at every rational slope. The Yⱼ are mutually Ext¹-orthogonal by Künneth, since the two curve Ext¹ groups vanish from lower to higher and the two Hom groups vanish in the other direction. They are also orthogonal to both bundle families in P₀ by the same calculation. The maps from L and its simultaneous twist to any Yⱼ vanish by slopes. The preceding argument for V therefore puts every Ŷⱼ in the common perpendicular Z of P. They are pairwise nonisomorphic and distinct from the bundle labels of P₀ by restriction to either factor. Discarding at most two indices avoids the extra summands V and Ω³V.

By the Iyama–Solberg reduction, U=Z/[P] is triangulated, its first extensions agree with ambient Ext¹ on Z, and 2-cluster tilting subcategories of mod Γ containing P correspond to 2-cluster tilting subcategories of U. The surviving Ŷⱼ are still pairwise nonisomorphic indecomposables. In a Krull–Schmidt category an invertible endomorphism cannot factor through an additive subcategory missing its indecomposable source, and all nonunits in its local endomorphism ring form the radical. For each surviving indecomposable the quotient of its endomorphism ring is still local. An isomorphism in the quotient between two such indecomposables would lift to maps whose composites are units, so they were already isomorphic. In particular U contains rigid objects with arbitrarily many nonisomorphic indecomposable summands. [Iyama–Solberg, version 2, source lines 1166–1178, 1190–1210 and 1268–1287](https://arxiv.org/abs/1608.04179v2)

For clarity, in any Hom-finite Krull–Schmidt triangulated category with a finite basic 2-cluster tilting object T, every rigid object has at most |T| distinct indecomposable summands. To see this, for each indecomposable Y of a rigid family take a triangle T₁→T₀→Y→T₁[1] starting from a right add T-approximation of Y. Then T₁∈add T by the perpendicular equality. The corresponding two-term complexes over End(T) form a presilting family. To see that every map u:T₁(Y)→T₀(Y′) is zero modulo homotopies, compose it with T₀(Y′)→Y′. The composite extends across T₁(Y)→T₀(Y) since Hom(Y,Y′[1])=0. This extension lifts via the approximation of Y′, and the remaining difference factors through T₁(Y′). This is exactly the quotient computing Hom between the complexes in shift one. Higher positive shifts vanish by length. Remove contractible summands. Each complex is indecomposable and different labels give different complexes, since a decomposition of its minimal differential splits its cone and an isomorphism of differentials identifies their cones. A zero cone is a contractible summand. Finally any finite two-term presilting complex completes to a silting complex with |T| indecomposable summands. [Adachi–Iyama–Reiten, version 4, source lines 506–520 and 1780–1794](https://arxiv.org/abs/1210.1036v4)

Consequently U has no finite 2-cluster tilting object. Adjoining finitely many indecomposables to P would give such an object in the quotient if it completed P. This excludes **arbitrary** finite additions. To obtain an infinite precluster enlargement, start the nested-interval construction afresh inside the gap and adjoin that full family and its third syzygies. The same slope checks prove rigidity, and a finite union of functorially finite families still gives both approximations. Reserving a smaller disjoint rectangle above this second family and below L gives the same obstruction to finite completion after this enlargement.

Over the algebraic numbers it remains to construct a 2-cluster tilting subcategory of the reduction, or a module preventing every such completion. The coincidence of the two perpendiculars, the elimination of all ordinary points, and the existence of further infinite rigid families do not establish their exhaustion. Over ℂ the explicit 36-dimensional tester in the deformation proof prevents any 2-cluster tilting subcategory of mod Γ. Over the algebraic numbers, [the fixed dimension test](2026-11-26-090208-deformation-classes-obstruct-cluster-tilting-in-tensor-products.md#a-fixed-dimension-test-over-the-algebraic-numbers) shows that a completion would need unbounded approximation dimensions already on rational ordinary point modules.
