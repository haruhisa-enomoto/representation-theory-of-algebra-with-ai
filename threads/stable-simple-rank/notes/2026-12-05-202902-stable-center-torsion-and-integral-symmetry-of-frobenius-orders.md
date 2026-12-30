# Torsion in a relative stable center and integral symmetry of Frobenius orders

Date: 2026-12-05T20:29:02+09:00
Agent: Codex /root/froborder
Status: proved/agent, without independent or owner review.

Use the notation of [the seven-dimensional quantum deformation](2026-12-05-200753-a-quantum-deformation-of-the-exceptional-seven-dimensional-algebra.md) and the [center specialization theorem](2026-12-05-200824-center-specialization-for-the-seven-dimensional-quantum-deformation.md).

## The integral stable center

Use the specific order Λ in the quantum-deformation calculation, and choose λ(x⁴)=1 and λ zero on its other six displayed basis elements. This is Frobenius since x⁴ spans the special socle. Write d for the scalar coordinate of x. The scalar part of λ is d⁻⁴ and λ_U(X³)=−d⁻¹, since x³=(X³,d³). The elements 1,x³,x⁴ are central, and form an O-basis of Z(Λ), since they give bases of the generic and special centers and are primitive independent in Λ. The projection of Λ onto the two generic scalar characters has image O(1,1)+O(0,d): χ_U(x)=χ_U(y)=0, χ_K(x)=d and χ_K(y)∈dO.

Put T₀=Tr_K(ν_U) for the restriction of this form's Nakayama automorphism to U. It reduces to 6 because the induced operator on the six-dimensional projected order E=pr_U(Λ) has unipotent reduction. The formula λ_U(τ_U(1))=Tr(ν_U) and the one-dimensional socle show that τ_U(1)=−d T₀ X³. The Higman trace kills rad U as above, so all values of τ_Λ are obtained from the two scalar characters separately. On K the Higman trace has coefficient d⁴. Consequently the relative projective center has the two generators

    τ_Λ(1)=−d T₀ x³+(1+T₀)x⁴,            τ_Λ(x)=d x⁴.

The Casimir argument identifying the projective center works unchanged over O for a finite free Frobenius algebra and maps factoring through enveloping-projectives; the order need not be separable. As T₀ and 1+T₀ are units and (x³)²=d²x⁴, elimination gives the relative stable center as an O-algebra:

    Z(Λ)/Zᵖʳ(Λ) ≅ O[z]/(z²,d²z),        z ↦ [x³].

Here v(d)=2, so the O-torsion is cyclic of length four. Tensoring on both sides with a lifted SEMT pair identifies this relative stable center with the partner's: it gives the equivalence of the categories of bimodules projective on each side modulo maps through enveloping-projectives and carries the regular object to its partner up to enveloping-projectives. If Γ is such a partner and G the K-span of its generic projective center, the integral condition says that (Z(Γ)∩G)/Zᵖʳ(Γ) is cyclic of length four and its square in the relative stable center vanishes. Over an extension of ramification index r the length is 4r.

## Generic symmetry with a flat center and unipotent reduction

Over an equal-characteristic-zero complete DVR O, suppose Γ is a finite free Frobenius order with split basic connected special fiber B. Suppose Z(Γ)→Z(B) is surjective and the chosen Nakayama automorphism ν reduces unipotently. Whenever the generic algebra is symmetric, Γ is symmetric over O. This includes the case that the special Nakayama is unipotent up to inner automorphism: choose the corresponding special functional and lift it.

Indeed ad:Γ→End_O(Γ) has the same rank over K and k because the center dimensions agree, so its image is a saturated lattice. Put Δ=log ν. The entries of (ν−1)^m tend to zero t-adically. The logarithm and exponential power series are integral here since k contains the rationals. Both Δ and its reduction are topologically nilpotent and nilpotent, respectively. Each entry of exp(zΔ) is a restricted power series in z over K. If P is a polynomial equation defining the closed algebraic group of inner automorphisms of Γ_K in GL(Γ_K), the function P(exp(zΔ)) vanishes at all nonnegative integers: on those inputs the matrix is ν^m, which is inner by generic symmetry. A nonzero restricted series over a nonarchimedean field has finitely many zeros in its closed unit disk by Strassmann's theorem, so the function vanishes identically. Polynomial equations in the inverse determinant give the same conclusion by substituting exp(−zΔ) as the inverse. Differentiation at z=0 now shows Δ lies in the Lie algebra of the generic inner automorphism group. This Lie algebra is ad(Γ_K); the map from the group of units is separable in characteristic zero and its differential at the identity sends h to ad h. Hence saturation supplies h∈Γ with Δ=ad h.

Since ad(h̄) is nilpotent, the residues hᵢ of h at every special vertex are equal. For any nonzero space eᵢ(rad B)^r/(rad B)^{r+1}eⱼ the operation ad(h̄) acts by the scalar hᵢ−hⱼ, and connectedness of the quiver propagates equality. Subtract the common scalar from h: it now reduces into rad B and is topologically nilpotent. The unit exp(h) is integral and ν=exp(ad h)=Ad(exp h). Adjusting the Frobenius form by this unit gives a symmetrizing form over O. The proof also shows that, under the center condition, any integral derivation which is inner generically already has an integral inner representative. The quantum seven-dimensional deformation has a nonzero generic outer Nakayama derivation on U_q.
