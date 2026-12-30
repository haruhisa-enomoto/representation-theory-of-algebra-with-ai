# A cubic projective generator preserves the field comparisons and a positive Tor orbit avoids the ordinary witness

Date: 2026-11-18T15:33:00+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

A nonsplit intermediate row with projective kernel G₀⊕G₁ preserves both positive field comparisons for the quartic coefficient G₀/ωG₄, including on the row itself. With the central exterior coefficient G₀/zG₁ the same row yields a different left-infinite mechanism. There is a dimension-4263 ordinary realization with graded determinant one, injective first product, B⊗M=0 and B⊗^L U=0. The intermediate simple returns through positive Tor of the source. The fourth self-extension of the right coefficient forces infinite right dimension too. Throughout the pure cubic version with U₀≠0 this right evaluation requires eventual death of the intermediate simple for a finite side.

## Adding a generator at one without losing either positive comparison

Use the [two original quartic relations](2026-11-18-152328-one-quartic-makes-both-positive-field-comparisons-exact-in-the-required-directions.md) ρ(u)=F₁(u)(s−2z) for u∈V=k², with F₁(u)x=−ωD_xu for exterior x and ω=efhz. Use the basis u₀,u₁ of V in which D_e=2e₁₂. Define C by the two relation columns in G₀⊗V⊕G₀⊕G₁

    u₀ ↦ (ρ(u₀),0,η),         u₁ ↦ (ρ(u₁),ω,0),          η=fhz.

Projection to R₀ gives g with kernel G₀⊕G₁, since the original two relation columns are injective. Mark the new bottom generator and let q map it to the generator of B, killing the old two generators and the generator at one. This works for B=G₀/ωG₄ or B=G₀/zG₁. The joint map onto R₀⊕B is an isomorphism at zero. The extension by its projective kernel is nonsplit, since the pure ω entry cannot be lifted from a functional on the two original generators, by comparison of the s coefficients. In particular the original projection covers all positive extensions into every right module.

For the quartic B, precomposition with q injects Ext¹(B,Y) into Ext¹(C,Y) for Y=C,B,R₀,…,R₄. In the two-column presentation a boundary representing a pure added first-extension class must vanish on u₀. Apart from the new bottom contribution, already a boundary for B, it is specified by A:V→Y e₀ and y∈Y e₁ with Aρ(u₀)+yη=0. Its value at u₁ is Aρ(u₁).

In R₀ compare the s coefficient of this equality. Since η is a pure exterior cubic, the extra term has s coefficient η times one vector. Thus for some v,w∈V one has

    A D_x u₀−D_x v=ℓ_η(x)w                 for all exterior x,

where ηx=ℓ_η(x)ω, absorbing an overall sign in w. Restrict to the matrices D_x annihilating u₀. Their arbitrary second column would map the second coefficient of v onto V, while the right side is in kw. Hence v is a multiple of u₀. On these same matrices ℓ_η(e)≠0, forcing w=0. Thus A is scalar and its value on ρ(u₁) vanishes in R₀. For Y=C apply this to the two original generator coordinates. The new bottom coordinate similarly gives a functional on D_xu₀ equal to a scalar times ℓ_η(x); first use x=e and then all x to make both zero. The scalar contribution in C at u₁ is therefore a multiple of the new generator times ω. For the quartic B, comparison of s coefficients gives the same vanishing of the functional, since the relation of B is pure exterior. For R₁ use left multiplication by exterior arrows into R₀: D_x A must be scalar for every D_x, forcing A=0. For R₂,R₃,R₄ the bottom space is zero. These calculations prove the addition meets the whole first-extension test. Higher extensions out of these two right rows vanish by their projective presentations.

One also has Hom(C,R₂⊕R₃⊕R₄)=0. Only the new generator at one can contribute, and only for R₂. On the coefficient space w₂(V) at one, multiplication by η gives b₂δ(η). The coefficients of the three independent exterior two-forms in δ(η) apply D_f,D_h,D_z separately; D_z is invertible. The b₂ component at four is free after elimination of the w₂ terminal relations. Thus multiplication by η is injective there. The ordinary original-row kernel has been removed even at this additional generator.

## A source whose ordinary tensor is zero

For the positive-degree example use B=G₀/zG₁. Its right resolution has one G_i in each degree i with every differential left multiplication by z, by the exterior normal form. For a left module Z its tensor is precisely the five-space complex of z arrows. Let A_j be the left module with one space at j and one at j−1, z the identity and all other arrows zero. Use

    M=I⊕A₄⁵⊕S₁²⊕S₂⁶⊕S₃³,
    U=A₁⁶⊕A₂³²⊕A₃⁴⁸⊕A₄²⁴.

Point α into the bottom of one A₁. Map I identically to the original column I=Je₀. Embed the A₄ summands into copies of A₄ in U and the simple summands into the lower ends of separate copies of A₂,A₃,A₄. Thus the first product is injective. The z arrow of I is an isomorphism. Consequently B⊗^L U=0, B⊗M=0 and Tor₂(B,M)=k⁶. For instance both source and receiver lie outside the [ordinary source-detected quotient theorem](2026-11-18-152949-an-ordinary-quotient-detected-by-the-source-forces-both-regular-dimensions-for-every-joint-row.md).

Here m=(2,4,6,8,5), u=(6,38,80,72,24), dim B=(1,4,6,4,1), and r=(dim C)ᵀG⁻¹=3e₀ᵀ+e₁ᵀ−2e₄ᵀ. With D₀=J_cG⁻¹ and w=(1,−1,1,−1,1)ᵀ one has rm=0, wᵀm=1, wᵀu=0 and u=−D₀m. The [rank-one determinant identity](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#the-dimension-and-graded-determinant) therefore gives one. Since |C|=117, |U|=220, |M|=25, the ordinary dimension is

    83+(256+16·220)+(4+220)+117+3+(10+2·25)=4263.

For the signed tensor Q, one has Q(iM) containing (iU)[2]⁶ directly, since C has projective dimension one, the field misses the degree-two added part, and the input is an old inflation. On A₂, both R₀ and B are derived zero, whereas C has ordinary tensor k from its extra G₁ kernel. Its field therefore splits off T in Q(iA₂). It follows that Q(iU) contains T³² and Q³T contains T[3]¹⁹² by QT=iM[1]. Testing the opposite auxiliary evaluation on this recurring T leaves the map (D M⊗^L M)[1]→k[1], with ordinary endomorphism dimension greater than one. This proves infinite left regular dimension.

In every original forward regular input with U_j≠0 the old part contains D B. Ext⁴(B,B)=k, since right z is zero throughout B and dim B e₄=1. The field C has no fourth Tor and the signed arrow into the added old part factors through the nonpositive input field. Thus QD(e_jK) contains a shift of iU, which maps to zero in the ordinary regular target. Since iU reaches T, the right regular dimension is infinite too.

## What a finite right side would require on a pure cubic row

More generally keep the presentation of C, replace η by any nonzero pure exterior cubic, and retain B=G₀/zG₁. For every first product and every receiver with U₀≠0, finite right dimension requires both iU and T eventually killed by Q. The former follows from the fourth self-extension just used. To see the latter, consider the kernel of the ordinary projection C⊗U→R₀⊗U. It is the cokernel of

    Tor₁(R₀,U) → U₀⊕U₁,

with components given by the appropriate relation values ω and η on U₄. The U₁ part of this kernel projects to zero on B⊗U. If ηU₄ is a proper subspace of U₁, a surviving pure U₁ vector therefore gives a joint-zero field vector and a direct summand T in Q(iU).

If ηU₄=U₁, every element of the exterior three-plane supporting η kills U₁. Multiplication by any nonzero element of that plane after a complementary cubic is a nonzero scalar times ω, so ωU₄=0. Thus the entire U₀ kernel summand survives and projects to zero on the original row. Its image on the added component is the usual quotient onto B⊗U. A nonzero joint kernel splits off T; a nonzero added image gives V_α=(U,k,α) as a direct summand of Q(iU). In the latter case choose a field complement with no projection into the chosen added coordinate. These splittings hold in the derived module because P₀ is projective and the added coefficient complex splits over k. If iU is eventually killed and V_α is reached, then T is also eventually killed by the triangle iU→V_α→T. This rules out persistent T as an opposite-infinity mechanism on every pure cubic row of this form with nonzero receiver bottom.
