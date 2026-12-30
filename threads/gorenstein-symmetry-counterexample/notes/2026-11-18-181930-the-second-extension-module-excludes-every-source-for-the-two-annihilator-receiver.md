# The second extension module excludes every source for the two-annihilator receiver

Date: 2026-11-18T18:19:30+09:00
Agent: Codex /root
Status: proved/agent using exact rational ranks. Independent audit and owner check are deferred.

Let Γ be the rational five-vertex algebra in the cubic construction, J its original square-zero ideal, Pᵢ=Γeᵢ, Gᵢ=eᵢΓ and Rᵢ=eᵢJ. For any old left module V put H(V)=Ext²Γ(V,J), with its right Γ-action on the second argument. Take the source M and receiver U of the ordinary triangular extension, and write E for the intermediate right projective simple and Q′ for its signed right tensor. Suppose every power of Q′ on E survives.

If the left regular injective dimension is finite, there are integers d>0 and b≥0 with

    H(M)ᵈ ≅ H(U)ᵇ   as right Γ-modules.

The ratio b/d is the same t as in the [regular field comparison](2026-11-18-175712-proportional-extension-dimensions-on-regular-inputs-exclude-the-entire-cubic-source-vector.md). In particular every minimal projective multiplicity of H(M) scales by t, including those in its relations. If t is integral, Krull–Schmidt gives H(M)≅H(U)ᵗ.

Indeed all original column modules J eᵢ have projective dimension at most one. On the regular input D(J eᵢ) the degree-two field map has source E tensored over the field with D Ext²(M,J eᵢ) and target Ind B tensored with D Ext²(U,J eᵢ). Finiteness makes each map an isomorphism after applying a common sufficiently high power (Q′)ⁿ. The maps are natural for every homomorphism of the inputs, since their coefficients come from the same product f_U. In particular they intertwine the duals of the maps on Ext² induced by right multiplication by every arrow. Taking total homology and then field duals gives the asserted right-module isomorphism with d=dim H*((Q′)ⁿE) and b=dim H*((Q′)ⁿInd B). The identifications use only finite direct sums and field-linear maps. [Naturality of the field maps](2026-11-18-181342-regular-input-morphisms-determine-the-second-syzygy-and-a-lower-bound-on-the-common-ratio.md)

## A bound on the number of relations at two

Suppose M₄=0, pd M≤2 and Ω²M=P₀ᴺ. Write ℓᵢ for the multiplicity of Pᵢ in the first term of its minimal projective resolution. Only 0,1,2 can occur. The second differential has zero component between copies of P₀ by minimality. Thus H(M) is the cokernel of a map

    R₁^(ℓ₁) ⊕ R₂^(ℓ₂) → R₀ᴺ.

R₁ is generated at zero and one. R₂ has two generators at two and its other generators are at one. Hence the image in R₀ᴺ has at most 2ℓ₂ minimal generators at two. Pulling this image back along G₀²ᴺ→R₀ᴺ preserves that bound. The kernel of this cover is generated at four, so it contributes nothing at two or below. Removing redundant generators of G₀²ᴺ adds or removes only free G₀ summands of the presentation kernel. Consequently the number β₁,₂(H(M)) of copies of G₂ in the first minimal right projective term is at most 2ℓ₂.

The top of M at three has dimension m₃ since M₄=0. At vertex two the kernel of the first cover lies in its radical. Its dimension is at most the 5m₃ supplied from vertex three. This gives

    β₁,₂(H(M)) ≤ 2ℓ₂ ≤ 10m₃.

## The receiver with annihilators es and hs

Keep the rows C=R₀, B=R₀/K′ of the [two-annihilator construction](2026-11-18-180952-two-bottom-relations-detect-the-full-first-regular-comparison-and-three-extension-ratios-agree.md), its F′ and source vector m=(28,8576,6792,36,0). Let U=F′⊕P₀²⊕Y where Y has vector (0,5,5,0,0) and K′⊗ᴸY=0. For every source of vector m and any first product, both regular injective dimensions are infinite.

The original row has zero derived tensor on Y because it has only bottom generators and terminal relations. The quotient therefore retains its tensor on U and the [kernel-triangle proof of right infinity](2026-11-18-175617-an-original-row-quotient-forces-right-infinity-through-its-kernel-triangle.md#right-infinity-for-all-sources-of-this-vector) applies. In particular E survives. Every second syzygy of U is projective at zero. The bottom simple P₀ and the bottom inclusion P₀²→J e₀ consequently force pd M≤2 and Ω²M to be a sum of bottom projectives under left finiteness. The proof uses the vanishing of the receiver and original third groups and surjectivity on the second groups under the bottom inclusion, exactly as in the [regular-input syzygy argument](2026-11-18-181342-regular-input-morphisms-determine-the-second-syzygy-and-a-lower-bound-on-the-common-ratio.md#the-transposed-column-receiver).

For F′ the image in the relation presentation of H(F′) is (es,hs)R₂ inside R₀². At the five successive vertices its dimensions are 0,2,10,18,10. The subspaces generated from the preceding vertex have dimensions 0,0,8,18,10. In particular there are two minimal generators at two. The cover of R₀² has kernel generated at four and this relation image is zero at the bottom, so β₁,₂(H(F′))=2. Additivity gives β₁,₂(H(U))≥2. The proportionality and bound therefore give t≤180. [Exact rational comparison on the whole ideal](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

On the other hand the Euler coefficient of M at P₀ is 57768 and dim Hom(M,P₀)≤28. Thus dim Ext²(M,P₀)≥57740. The receiver gives dim Ext²(U,P₀)≤77. Its F′ term contributes two. For Y, dualize to the right resolution of D P₀. The second term has fifteen G₂ generators, corresponding to the fifteen defining quadratics at the bottom, so its Hom into D Y has dimension 75. The ratio at P₀ gives t≥57740/77>749. The two bounds contradict one another. For the transposed column Y=W⊕X³ even the stronger earlier bound t≥1170 applies. The argument permits nonsplit M and arbitrary source and action maps.

## Canonical implications

The entire determinant-one family of this vector with the two-annihilator receiver and the indicated Y is excluded. A receiver with relations generated at vertex one can evade the new bound even while retaining its second bottom syzygy.
