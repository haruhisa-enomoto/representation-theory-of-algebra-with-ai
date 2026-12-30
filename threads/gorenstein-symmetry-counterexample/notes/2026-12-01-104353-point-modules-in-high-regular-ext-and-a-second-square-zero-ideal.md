# Point modules in high regular Ext and a second square-zero ideal

Date: 2026-12-01T10:43:53+09:00
Agent: Codex /root
Status: proved/agent.

Let R=Γ⋉J be the 336-dimensional rational algebra. One way to change its multiplication is to form A=R⋉Y, allowing JY and YJ to be nonzero. We determine the regular dimensions for two choices of the new ideal. If Y is any finite direct sum of exterior products Uᵢ⊗ₖBᵢ of ordinary left and right R-modules, both dimensions are infinite. If Y=D(R/I) for any two-sided ideal I, both are infinite for I≠0 and both are zero for I=0. No bound on the dimensions of the factors or quotient is assumed. Here D denotes field duality.

## What finite right regular dimension requires of the old Ext groups

For this paragraph R is any finite-dimensional algebra. Give R⋉Y the grading with R in degree zero and Y in degree one. Give its left dual regular module degree zero on DY and degree one on DR. If id(A_A) is finite, both the left R-module DY and the following complex of left R-modules are perfect:

    C = cone(Y⊗ᴸ_R DY → DR),        (y⊗φ)(r) = φ(ry).

Indeed R⊗ᴸ_A DA is perfect over R, by extension of scalars. Its internal degree zero is DY and its internal degree one is C. For the latter, apply the bar resolution with the given grading. In weight one the terms with no Y contribute DR and the terms with one Y contribute (Y⊗ᴸ_R DY)[1]. The only differential between them is the action of Y on DA. The factors of R in the bar resolution give the derived tensors over R. Minimal graded projective resolutions remain minimal after forgetting the grading, since the graded radical is rad R⊕Y. Thus a finite ungraded dimension suffices. This is also the first part of the [two-degree projective-dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md#an-exact-test-for-the-raw-square-zero-algebra).

Consequently for all sufficiently large n, uniformly for every finite right R-module X, tensoring the displayed evaluation by X gives

    Extⁿ_R(X,R) ≅ D H⁻ⁿ(X⊗ᴸ_R Y⊗ᴸ_R DY)

as left R-modules. Here and below Ext with a right first argument is over right modules. Uniformity follows from a bounded left projective representative for C. The right R-action comes from the bimodule evaluation. In particular Ann_left(Y) annihilates all these Ext groups. The assertion follows directly by using a projective resolution of the first argument of the final tensor with DY, on which that ideal acts trivially on the right.

If Y=⊕ᵢ Uᵢ⊗ₖBᵢ, the group on the right is a direct sum of copies of the modules Uᵢ. Before dualizing, each term indexed by i,j is the tensor over k of X⊗ᴸ_R Uᵢ, Bᵢ⊗ᴸ_R DBⱼ and the right module DUⱼ. In any fixed degree its cohomology is a finite sum of copies of DUⱼ. Thus even after restriction to a subalgebra, only finitely many isomorphism classes of indecomposable direct summands can occur in all the high regular Ext groups.

## The returning quadric gives infinitely many summands in each high even degree

Return to R=Γ⋉J and grade it by its old ideal J. For a rational exterior direction x=a e+b f+c h+d z on the quadric d²−c²−4ab=0, let Yₓ=e₀Γ/x e₁Γ be the right point and Pₓ=Γe₄/Γx the left point. The right point is inflated to R. For every p≥0 we have

    Ext²ᵖ⁺⁶_R(Yₓ,R) in internal degree −p  ≅  Pₓ

as left Γ-modules, so Pₓ is a direct summand after restriction to Γ. In particular degree six already gives the entire family.

To prove this, put QZ=Z⊗ᴸ_Γ J. The [bar calculation for inflation](2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md#11-inflation-and-the-relative-bar-construction) gives the component of Yₓ⊗ᴸ_R Γ with p ideal factors as (QᵖYₓ)[p] in internal degree p. The old ideal has left flat dimension at most one. The lowest cohomology of QᵖYₓ is Yₓ in degree −p, by induction from Tor₁(Yₓ,J)=Yₓ. There is no cohomology outside [−p,0]. [The two point tensors and their resolutions](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md#returning-points-on-the-entire-projective-quadric)

Apply Ext from Yₓ to 0→J→R→Γ→0 in internal degree −p. The term for Γ uses p ideal factors and vanishes in cohomological degrees above 2p+4, since Γ has global dimension four. The term for J uses p+1 ideal factors because J is in internal degree one. At total degree 2p+6 it is Ext⁴_Γ(Yₓ,J). Indeed the lowest cohomology in the bar component is in degree −2(p+1), and the truncation above that degree has no Ext in this top degree or the next. The long exact sequence identifies this term with the term for R. Finally, the projective resolution of Yₓ has one right projective at each vertex and its maps are multiplication by x. Thus its fourth Ext into J is J⊗_Γ Pₓ, isomorphic to Pₓ on the quadric. The internal components are left Γ-submodules since Γ has degree zero.

Each Pₓ is cyclic with a one-dimensional generating space at four, so its endomorphisms are scalars. The linear arrows killing that generator recover the line kx. The rational directions x=e+t h−(t²/4)f for t∈ℚ therefore give infinitely many pairwise nonisomorphic indecomposable summands. This contradicts the finite list forced by an exterior-product ideal in the first section. The [anti-involution of R](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md#reflection-of-the-presentation) takes the opposite of an exterior-product extension to another of the same form, proving left infinity as well.

## A nonzero action of the old ideal in high Ext

Write Lₘ=N(Vₘ,m+2) for the left Lie module of highest weight m with central scalar m+2, and Hₘ=D Lₘ for the old right lowering module. These are inflated from Γ. As a left R-module the top regular Ext is

    Ext⁴⁺²ᵐ_R(Hₘ,R) ≅ T,        T = R⊗_Γ L₀,       for every m≥0.

In fact QH₀=0, and for m>0 the cohomology of QHₘ in degrees zero and −1 is Hₘ₋₁ in both cases. Ext²_Γ(Hₘ₋₁,Hₘ₋₁)=0 splits the complex. Write i for inflation from Γ to R. There is a triangle iQHₘ → Hₘ⊗ᴸ_Γ R → iHₘ → (iQHₘ)[1]. The middle term has a projective representative of length four. In degree n=4+2m for m>0, the long exact Hom sequence thus gives Extⁿ⁻¹_R(Hₘ₋₁,R)⊕Extⁿ⁻²_R(Hₘ₋₁,R). The first group vanishes since pd(Hₘ₋₁)=4+2(m−1). The remaining group reduces the assertion to m=0. There iH₀ is the induced complex and RHom_Γ(H₀,Γ)=L₀[−4]. Tensoring this projective dual on the left with R gives T as its fourth cohomology. All identifications respect the left R-action. [The lowering and the derived splitting](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md#application-to-the-reflected-chain) · [Projective dual of the Lie resolution](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md#a-dual-of-the-resolution-over-the-five-vertex-base)

The underlying left Γ-module of T is L₀⊕L₁ since J⊗_Γ L₀=L₁. The joint Γ-action on these two modules is faithful. To see this, first consider the corner e₀Γe₄. With ω=e f h z, its elements have unique form λω+βs for an exterior three-form β. Acting on the generating space of N(V,c), such an element gives λI+ρ(g) for a fixed g in sl₂⊕k t. The assignment β↦g is the perfect exterior pairing with one-forms, up to a common choice of volume. On L₀ the equation for zero action gives λ+2gₜ=0. On L₁ its trace gives λ+3gₜ=0, and the representation of sl₂ on the two-dimensional standard module is faithful. Thus g=0 and λ=0. Every nonzero corner element has a nonzero multiple in e₀Γe₄. Indeed the top pairing in the length-five word algebra is nondegenerate on both sides. A nonzero word combination in eᵢΓeⱼ first admits a nonzero right continuation of length 4−j, and that product admits a nonzero left continuation of length i. This proves faithfulness. [The normal forms and top pairing](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md#returning-points-on-the-entire-projective-quadric)

It follows that Ann_left,R(T) lies in J. Indeed the Γ part of an annihilator kills both summands of T, by projecting onto L₀ and restricting to L₁. Also e₄ Ann_left,R(T) e₄=0. The generator of L₀ at vertex four induces a surjection e₄Je₄→e₄(J⊗_Γ L₀). Both spaces have dimension two, so its kernel is zero. In particular a new ideal Y with JY=0 cannot give finite right regular dimension. The top regular Ext groups require the actual left action of J on the new ideal.

## The dual of a quotient

Suppose Y=D(R/I) and the right regular dimension of R⋉Y is finite. By the first and third sections the ideal I annihilates T and hence I⊂J and e₄Ie₄=0. Right multiplication by z from e₄Je₃ to e₄Je₄ is invertible by the two-column presentation of e₄J. Since I is an ideal this gives e₄Ie₃=0. All earlier columns of e₄J are zero, so e₄I=0. [The final row of J](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md#the-relation-and-an-embedded-row)

The degree-zero test also gives finite left projective dimension of DY=R/I and therefore of I, by the sequence with middle term R. Since I⊂J and J²=0, every left summand I eⱼ is inflated from Γ. Every such module of finite R-projective dimension has dimension vector a multiple of (1,4,6,4,1). The last coordinate is zero, so each column vanishes. We conclude I=0. Applying the anti-involution proves the same conclusion from finite left regular dimension for an arbitrary ideal I. For I=0 the ordinary trivial extension R⋉DR is symmetric, with Frobenius functional (r,f)↦f(1). This proves the stated classification. [The dimension vector of every perfect inflated module](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md)

## Canonical implications

A second ideal with independent left and right factors cannot account for the point modules occurring in high regular Ext of R, even when both factors have nontrivial J-actions. Taking the dual of an algebra quotient couples the actions. The top regular Ext of the lowering modules and the required finite projective dimension of the quotient together force that quotient to be R. The resulting full trivial extension is self-injective on both sides.
