# Every one-step vanishing of the pointed receiver forces infinite right regular dimension

Date: 2026-11-18T16:10:58+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Use the characteristic-zero five-vertex construction over P₀=Γe₀, with B e₀=k, ordinary receiver U≠0 and arbitrary intermediate row, structural maps and first product. If the signed left tensor Q kills Vα=(U,k,α) in one step, the associated ordinary algebra has infinite right regular injective dimension. The proof also determines why the pointing has to split in the case where the original ideal reaches U.

## An extension by the bottom projective

If a finite left module F has J⊗^L F=0, then Ext¹(F,P₀)=0. Extend scalars to an algebraic closure. The module F is generated at four. Indeed the quotient F′ by its submodule generated at four still has zero ordinary J tensor, by right exactness. In the original row presentations all relations occur at four. As F′₄=0, the generators at indices zero through three give two copies of each F′ᵢ among the components of J⊗F′, forcing F′=0.

Write t=dim F₄, let P₄=Γe₄ and put Ω=ker(P₄ᵗ→F). On the projective quadric of rank-one exterior letters consider the complex with terms Xᵢ⊗O(−i,−i) and maps given by the universal exterior letter x, ending at X₀⊗O. Its fibres compute Y_x⊗^L X for Y_x=G₀/xG₁. For X=F it is exact at every point by the [returning exterior tests](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md#the-exterior-and-lie-tests). Its sheaf complex is exact since these are vector bundles and the complex is fibrewise exact.

For X=P₄ the only homology sheaf is in degree zero and is O(1,1), up to the constant determinant line of the four-dimensional exterior space W. Indeed in the word algebra modulo left multiples of the line kx only the normal forms Λ³(W/kx)s remain in degree four. For the tautological line O(−1,−1)⊂W⊗O, the determinant of the quotient is det(W)⊗O(1,1). For P₀ the homology sheaf is O in degree zero. The exact sequence for the cover of F therefore gives O(1,1)ᵗ as the degree-zero homology sheaf of Ω, up to a constant line. A nonzero map Ω→P₀ would split since P₀ is simple projective. Applying the sheaf complex would make O a direct summand of O(1,1)ᵗ, impossible since Hom(O(1,1),O)=0 on the quadric. Thus Hom(Ω,P₀)=0, giving the assertion. Finite projective resolutions give descent to the original field.

## The first product on a vanishing pointed module

The intermediate field of QVα is C⊗^L U. Its old component is the cone of

    M → (J⊗^L U) ⊕ U⊗ₖ(B⊗^L U),

where the arrow factors through the first product f:M→I⊕U, I=Je₀, followed by J⊗α and the map B⊗α:k→B⊗^L U. One-step vanishing makes C⊗^L U=0 and this arrow an isomorphism. Both old target factors are ordinary since M is ordinary and U≠0. Moreover J⊗α surjects onto J⊗U, and B⊗α surjects onto B⊗U.

The vector of J⊗^L U is D₀ dim U for D₀=J_cG⁻¹, and wᵀD₀=0 with w=(1,−1,1,−1,1)ᵀ. As a quotient of I supported at zero and one, J⊗U has equal dimensions at these vertices. In the kernel of I→J⊗U the two spaces consequently have equal dimension. The arrow z on I is the identity, so these kernel spaces agree. They are preserved by all the exterior arrows Dₓ, which span the two-by-two matrix algebra. Therefore J⊗U is either zero or I.

If J⊗U=0, the isomorphism identifies M with zero or U, according to the rank of B⊗α. All the right lowering modules Hⱼ annihilate U by the unshifted predecessor identity Hⱼ₊₁J≅Hⱼ⊕Hⱼ[1], hence they annihilate M as well. Their old inductions give finite projective dimensions 4+2j for arbitrarily large j in the ordinary right algebra, since the added ideal is zero on this family. This is the [ordinary lowering resolution](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md#the-ordinary-right-projective-dimensions). Thus the right regular injective dimension is infinite.

In the other case α is a monomorphism and J⊗α is an isomorphism in the derived category. The module F=U/α(P₀) has J⊗^L F=0. Its extension by P₀ splits by the first section. Consequently U=P₀⊕F, C e₀=0 and C⊗^L F=0. Since B e₀=k and B⊗α surjects, B⊗^L F=0 as well. Both factors after f are now isomorphisms, so f:M→I⊕U is an isomorphism. The vector of F is t(1,4,6,4,1) by the [original tensor dimension identity](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md). All assumptions of the [graded kernel calculation](2026-11-18-160807-a-pointed-receiver-dies-while-its-old-restriction-persists-and-the-reciprocal-kernels-disagree.md#the-obstruction-for-arbitrary-rows) hold with s=0. In this case both ordinary regular injective dimensions are infinite.

## A second step with an arbitrary first product

Continue with U=P₀⊕F pointed into the first summand, C e₀=0 and J⊗^L F=B⊗^L F=C⊗^L F=0. Allow any f and let E=cone(M→I⊕U) over Γ. Then QVα=iE, since Q(iF)=0 and the first tensor of the intermediate projective is iE. If Q²Vα=0 one gets J⊗^L E=B⊗^L E=C⊗^L E=0 from the direct old factors and the field of Q(iE). The equation D₀[E]=0 forces [E] to be an integer multiple of v=(1,4,6,4,1), since ker D₀ is this line. Thus dim M=dim I+dim U+s v for some integer s, of either sign. When s≠0 the Euler pairings with B and C give bᵀw=cᵀw=0. When F≠0 the same conclusion follows by pairing with F.

The [graded determinant and reciprocal kernel](2026-11-18-160807-a-pointed-receiver-dies-while-its-old-restriction-persists-and-the-reciprocal-kernels-disagree.md#the-obstruction-for-arbitrary-rows) apply verbatim with signed s. Their only use of t+s>0 was to set bᵀw=cᵀw=0 whenever either multiple of v occurs. At the simple root −1 the old rows evaluated on the left null vector give (1−s)v−e for e=(1,0,0,0,0)ᵀ, which is nonzero for every integer s. When t=s=0 the coordinates above zero remain those of v. This proves both regular dimensions infinite even for a proper first product with Q²Vα=0 in this split-pointing family.

## Canonical implications

Allowing arbitrary receiver modules and nonsplit pointings cannot yield a finite right side by killing the whole pointed module in one step. In the split projective case with the stated complementary vanishings a second step also fails for every first product.
