# The quartic row relation and the two boundary coefficients

Date: 2026-11-18T13:02:58+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let Γ and J be the characteristic-zero five-vertex algebra and bimodule given by equations (E5)–(E9) of the [elementary construction](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Several boundary calculations used an incorrect expression for the relation in the right row R₀=e₀J. This correction supplies the missing pure exterior term, repairs the endpoint detection argument and replaces the coefficient in the 597-dimensional construction.

## The relation and an embedded row

Put W=span(e,f,h,z), V=span(e,f,h), U=k², ω=efhz and F(u)=δ(ω)u. For an exterior generator x, equation (E5) applied to ωx=0 gives F(u)x=−ωD_xu. On the top word ωs the same formula gives

    δ(ωs)u = δ(ω)Φ(s)u = F(u)s − ω(Σ D_x C_x)u
            = F(u)s + 2ωu = F(u)(s−2z).

Here the sum uses the four exterior generators and equals −2I. Put τ=s−2z. The right normal form of E is also ΛW ⊕ (ΛW)τ, with τ²=0 and τx+xτ=sx+xs=d₀x. Thus the direct sum in the extreme corner is

    e₀J e₄ = (Λ⁴W⊗U) ⊕ ((Λ³W⊗U)/F(U))τ.

In particular F(u)s=−2ωu in this corner. The pure volume lies in the image of right multiplication by s. The components F(U) at three and ωU at four form a copy of R₄ in R₀. Indeed the generators w₄(u), b₄(u) map respectively to F(u), −ωu. The exterior arrows give the matrices D_x and the s arrow gives 2I, exactly as in the presentation of R₄. Both component maps are injective by the identity for z.

## Fourth extensions at the endpoint

For the [outer regular evaluation](2026-11-18-121433-the-fourth-self-extension-test-for-every-nonzero-paired-source.md) the assertion that the common image of the rank-one exterior directions and s in the *whole* row is zero is false. The common image is the two-dimensional volume. For any nonzero right submodule N of R₀ there is nevertheless a nonempty open set of rank-one directions x with N₄/N₃x≠0. We give the argument including the socle assertion used to select N₄.

Row zero has no relations before vertex four. At vertex three write a vector as α+γτ. If all exterior products have pure class, then γx∈F(U) for every exterior x. Since γz is divisible by z and F(u)z=−ωu, one gets γz=0. Thus γ is divisible by z, so each γx is divisible by z and must again vanish. The exterior pairing in degree two gives γ=0. If the vector belongs to the socle, multiplication by τ further gives α∈F(U), and its product by z then gives α=0. At the earlier vertices the next space is free and a degree at most two vector cannot be annihilated by every exterior generator. The presentations of the other four rows in the earlier socle argument are unaffected, as each has a w component on all its relations. Thus every nonzero N has N₄≠0, and reflection gives the corresponding assertion for columns.

If some y∈N₄ has nonzero τ coefficient modulo F(U), write η for a representative. Membership of y in (R₀)₃x at an exterior direction implies ηx∈ω im D_x. The linear map D_x↦ηx/ω cannot have this property for all rank-one D_x. Indeed for fixed nonzero covector q the map p↦ηx/ω for D_x=pq would always be scalar on p, hence scalar as a linear operator. This scalar depends linearly on q, so a single u would give ηx/ω=D_xu for all rank-one matrices, then for every matrix. The exterior pairing would put η in F(U). The polynomial failure condition gives a nonempty open set of rank-one directions with y outside (R₀)₃x.

If N₄ consists entirely of pure volume, the calculation with γ above puts every element of N₃ in Λ³W⊗U. Multiplying it by τ now requires that it belong to F(U). Consequently N₃x⊂ω im D_x. For any nonzero y=ωv∈N₄, the directions whose image line misses v give the required open set. In this case the separating functional is taken on N₄, so the fact that the whole row reaches y causes no difficulty.

For a nonzero map Y→Je₄ apply this conclusion to its image after reflection. Reflection preserves exterior directions up to fixed basis identifications. Pull back the functional from the image at the bottom to Y₀. It gives a nonzero ℓ with ℓx=0 for the chosen rank-one arrow. In T′=D(e₄J) there is a nonzero top vector a in the kernel of this arrow. If there is also a nonzero map T′→Y, one may require its value at a to be nonzero. The allowed kernel lines form a nonempty open set, since T′ is generated at four and the rank-one matrices have all kernel lines. Over a characteristic-zero field the rank-one locus has dense rational points by its parametrization pq. The bar cycle with endpoints ℓ,a and four copies of x now gives Ext⁴(T′,Y)≠0, and with the image of a gives Ext⁴(Y,Y)≠0 as asserted.

For the [two-sided corner calculation](2026-11-18-121526-every-paired-source-over-the-five-vertex-core-has-two-infinite-regular-dimensions.md), the preceding nonpure test applies simultaneously to both neighboring corners. For x≠0 both whole-corner images contain the volume and have τ coefficient (Λ²W)x⊗U modulo F(U). If the subbimodule ends in pure volume, the γ argument works at both neighbors. At the left neighbor Φ(τ)=τI+ΣxC_x, so the τ coefficient of Φ(τ)α is −α. This again requires α∈F(U). Both exterior images then lie in ω im D_x. A functional missing that line gives the two-sided bar cycle of the paired source.

## Boundary modules in the triangular constructions

In the [401- and 465-dimensional constructions](2026-11-18-124845-a-proper-triangular-action-delays-the-field-return-to-the-fifth-tensor.md), keep B₃=(Λ³V⊗U)⊕(Λ²V⊗U)s and the full B₄. For α∈Λ³V, α(s−z)=ατ+αz has pure projection αz. For γ∈Λ²V, (γs)(s−z)=γzs=γzτ. The six z-divisible coefficients give the entire six-dimensional τ quotient since F(u)z=−ωu. Thus the exhibited isomorphism by s−z and its delayed returns hold with the given B₃. In the [444-dimensional construction](2026-11-18-125028-a-nonsplit-full-product-with-isomorphic-field-comparisons-at-every-depth.md) the boundary classes are z-divisible, so zΛ²V s=zΛ²V τ, which meets the relation space trivially. Its boundary module already has the stated actions.

For the [597-dimensional construction](2026-11-18-125222-coupling-the-balanced-row-by-a-nonsplit-extension-with-all-field-comparisons-exact.md), replace the defining plane at vertex three by

    K = {γ∈Λ²W | γ(d₀x+zx)=0 for every x∈V},
    X₃ = K(τ+z)⊗U = K(s−z)⊗U,     X₄ = (zΛ²V⊗U)τ.

In γ=q+zp the equation is p d₀x+q x=0 in Λ³V for all x∈V. Since d₀:V→Λ²V is an isomorphism, p is uniquely determined by q. The two vertex spaces therefore have dimension six, and z acts between them by an isomorphism. The s action agrees with z because (s−z)²=0. For each exterior x∈V,

    γ(τ+z)x = −γxτ+γ(d₀x+zx) = −γxτ.

Modulo F(U) this belongs to X₄, verifying closure. The old argument defining the embedding into six character-one Lie summands uses only these two boundary spaces, the invertible z, and the equality s=z there. In that embedding the component at three assigns to a vector its four exterior images, making the three other exterior actions compatible as well. The computation of the 36-dimensional extension space, the field comparisons and their 48-dimensional fourth-tensor return now apply to this corrected X.

Finally, in the [row endomorphism calculation](2026-11-18-125647-the-first-three-projective-columns-and-the-even-regular-hom-vector.md), preservation of F(U)τ gives AF(u)=F(Cu) from the coefficient of τ, hence AD_x=D_x C for all x. In the [balanced comparison](2026-11-18-125903-both-regular-infinities-for-all-balanced-full-product-rows-over-projective-columns.md), any degree-four relation with a fixed coefficient line would already have its τ coefficient F(u) in that line. For u≠0 the contractions F(u)x span ωU, ruling this out. A functional λ giving a map R₀→e₀Γ would similarly have λF(u)=0, whose z contraction forces λ=0. These two applications use only the coefficient of the normal generator.

## Canonical implications

The endpoint bar argument uses a functional on the actual image when that image ends in pure volume. The quartic relation also gives the explicit embedding R₄→R₀. The 597-dimensional family uses the modified six-dimensional X₃ above, with the ranks and homological conclusions recorded for that family.
