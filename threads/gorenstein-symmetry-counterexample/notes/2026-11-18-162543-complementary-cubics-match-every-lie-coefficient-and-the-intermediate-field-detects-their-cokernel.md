# Complementary cubics match every Lie coefficient and the intermediate field detects their cokernel

Date: 2026-11-18T16:25:43+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

In the five-vertex construction over ℚ, pushing the original column I=Je₀ into eight terminal projectives gives a monomorphism j:I→U that is an isomorphism after derived tensor with the dual of every finite Lie module. This receiver has a determinant-one realization in dimension 24026 which also lifts the old positive field kernel on every input. Both regular injective dimensions are infinite. More generally, whenever B e₀=k and B has a self-extension in degree at least two, every first product with added image jI gives infinite right regular dimension, for arbitrary intermediate row and pointing.

## Pushing the column into terminal projectives

Let W have exterior basis e,f,h,z and write ω=efhz. Use the four cubics ηₑ=fhz, η_f=−ehz, η_h=efz, η_z=−efh. They form a basis of Λ³W and xηₓ=ω. Send the generator of P₁ to the column of these four elements in P₄⁴, giving Φ:P₁→P₄⁴. The column is nonzero at one. At zero the four exterior letters map to independent tuples of volume forms, and multiplication by s gives a nonzero tuple of cubic s coefficients independent of those forms. Thus Φ is monic. For every finite Lie representation A write N(A) for its left module with spaces Λ⁴⁻ⁱW⊗A at i, and H=D N(A) for its vector-space dual. The transpose of H⊗Φ is the isomorphism A⁴→Λ³W⊗A given by the same exterior basis. Hence H⊗Φ is an isomorphism. Projectivity makes this a derived assertion.

Identify ΩI=P₀⁸⊂P₁² by the minimal presentation of I, use φ=Φ⊕Φ and set

    U=P₄⁸/φ(ΩI),      F=U/jI=(P₄⁴/ΦP₁)².

The induced j:I→U is monic. Every H above kills F by its two-term presentation. Consequently H⊗^L j is an isomorphism, including for all lowering weights Hₐ=D N(Vₐ,a+2). The receiver has dimension vector 8u₀ for u₀=(4,10,10,5,1)ᵀ and projective dimension one. Since H₀J=0 and H₁J=H₀⊕H₀[1], its weight-zero tensor vanishes and its weight-one tensor has one dimension in degrees zero and one.

## A determinant-one algebra with these comparisons

Use the [quotient-square rows](2026-11-18-161414-a-single-added-row-lifts-every-missing-positive-class-and-a-quartic-receiver-passes-the-graded-test.md#making-the-added-row-annihilate-the-entire-receiver), replacing the cyclic bottom summand of the added row by H₀. Explicitly let C₁=ker(R₀→S₀ʳ), E=rad(G₀/G₀e₄) and L=(S₂ʳ)⁶⊕(S₃ʳ)⁶. The rows are

    C=C₁⊕G₄⊕L,      B=H₀⊕E⊕L⊕(S₁ʳ)¹¹⊕(S₂ʳ)²⁰⊕(S₃ʳ)⁴.

The original projection g includes C₁. The added projection q sends C₁ to E by the quotient square, G₄ into the terminal socle of H₀, and L identically to L. The square gives joint injectivity of Torₐ(g,X),Torₐ(q,X) for every a>0 and every ordinary old left X. In addition B⊗^L U=0. The Lie summand kills I, and the presentation of U uses only P₀ and P₄, where every other added summand vanishes. There is a higher self-extension of B from S₁ʳ to S₃ʳ, given by the quadratic relations.

Let Zᵢ,ᵢ₊₁ be one-dimensional at i and i+1 with s the identity and all exterior arrows zero. Every H=D N(A) kills this module by derived tensor. The two nonzero adjacent terms of its [Lie resolution test](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md#a-dual-of-the-resolution-over-the-five-vertex-base) are joined by the identity, since the exterior terms in the differential vanish. Take

    Z=Z₁₂¹⁹⁸ ⊕ Z₂₃²⁶² ⊕ Z₃₄⁹⁸,      M=I⊕Z,      f=(proj_I,j proj_I).

Choose any nonzero vector in U₀ for the pointing P₀→U. Thus every Lie tensor of f_U is an isomorphism. The right vectors are b=(1,20,42,24,1)ᵀ and c=(1,10,26,26,9)ᵀ. Put u=8u₀ and m=130v−4u=(2,200,460,360,98)ᵀ for v=(1,4,6,4,1)ᵀ. Write a=bᵀG⁻¹, r=cᵀG⁻¹, D=J_cG⁻¹ and F_y=(1+yD)⁻¹ for the original Cartan and ideal matrices. The [four binomial Cartan columns](2026-11-18-161414-a-single-added-row-lifts-every-missing-positive-class-and-a-quartic-receiver-passes-the-graded-test.md#making-the-added-row-annihilate-the-entire-receiver) give aF_yu=4y rF_yu, and av=rv=0 with Dv=0. Substituting m and u into

    p(y)=(1+y aF_yu)(1+y² rF_ym)−y³(rF_yu)(aF_ym)

gives p(y)=1. The ordinary algebra has dimension 83+(256+240·88)+(4+240)+72+1+(10+2·1120)=24026.

To see the forward recurrence directly, C⊗Z₁₂ is nonzero in ordinary degree since C has an S₂ʳ summand and the top of Z₁₂ is at two. Let i denote inflation from the old algebra, Q signed left tensor, Vα the pointed receiver and T the intermediate simple. For any input with nonzero field V the signed source contains Z₁₂⊗ₖV in the kernel as a direct summand. Its positive shift splits off in the next old component, with zero structural arrow from the new field, since that arrow factors through the unsigned target. In particular Q²(iZ₁₂) contains iZ₁₂⊗ₖ(C⊗^L Z₁₂)[1]. Both iU and Vα have nonzero field at their first step because G₄⊗U=U₄. Both therefore survive. The [higher self-extension of B](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation) forces infinite right regular dimension.

On the opposite side Q′D T=Ind C. The same killed Z₁₂ splits off (C⊗^L Z₁₂)⊗ₖD T[1] from (Q′)²D T. The old restriction of the bottom regular input contains D I. Here D I⊗^L Z₁₂ is nonzero because χ(Z₁₂,I)=(dim I)ᵀG⁻¹ dim Z₁₂=12. The killed summand gives a positive shift in the evaluated source that maps to zero in its ordinary target, by the [opposite bottom evaluation](2026-11-18-155943-proper-images-from-the-original-rows-and-the-fifth-opposite-tensor-of-the-terminal-row.md#a-proper-row-with-both-coefficient-comparisons-invertible). Thus the ordinary left regular dimension is infinite.

## What the last nonzero field requires of the cokernel

In the usual notation Xₐ and Vₐ are the old part and the field in QᵃY. Put δₐ:Vₐ→B⊗^L Xₐ for the induced structural map. Suppose a finite right side forces eventual vanishing of Y=iU or Vα and b is the last nonzero field. Since Vₐ₊₁=C⊗^L Xₐ, tensoring the old transition at b by C gives an isomorphism

    (C⊗^L M)⊗ₖV_b → (C⊗^L J⊗^L X_b) ⊕ (C⊗^L U)⊗ₖ(B⊗^L X_b).

The added projection is (C⊗^L f_U)⊗δ_b. When δ_b is an isomorphism, C⊗^L f_U is onto on homology in every degree, as V_b≠0. In particular C⊗coker(f_U)=0 in ordinary degree. This necessary condition applies independently of the eight-generator construction.

For the present U, H₁⊗^L U≠0. Every H₁ is an unshifted summand of H₁₊ₜJᵗ for every t. Thus if f_J=0, or the entire orbit has zero field, the original transition retains all J powers of U, contrary to eventual death. Since H₀⊗^L U=0 the [last weight-one comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#the-last-field-and-the-first-two-weights) forces δ_b to be an isomorphism when b≥1. At b=0 the input is Vα. The original target at weight one is H₁J⊗U=0, so the arrow is again (H₁⊗f_U)⊗δ₀ and has nonzero domain because κ f_J≠0, where κ:I→L₁ is the first raising embedding. This proves the cokernel condition at every possible b.

If im f_U=jI, this yields C⊗F=0. In particular the four cubics give a surjection C e₁→(C e₄)⁴, and by naturality also a surjection g(C)₁→g(C)₄⁴. Set tᵢ=dim g(C)ᵢ. Then t₁≥4t₄.

There is also the lower bound t₄≥t₁−2. The original R₀ is free on two generators through degree three, with two terminal relations. Before taking those relations, choose a leading monomial basis of its subspace g(C)₁ in the two copies of the space of letters. Filter the word algebra by s-degree, so the associated graded algebra is exterior on five letters. Refine this by a lexicographic exterior monomial order within each of the two free coordinates. A nonzero product obtained by extending a leading letter with a disjoint triple has that same coordinate and extended exterior monomial as its leading term. Each marked letter extends to four distinct four-element sets. Each marked four-element set accounts for at most four incidences. Thus one obtains at least t₁ independent degree-four products before the two terminal relations, proving the bound. Together the inequalities imply 3t₄≤2, hence t₄=0.

Every rank-one exterior point Y_x=G₀/xG₁ then annihilates the image of g under the [original epimorphism π_x:R₀→Y_x](2026-11-18-161205-a-proper-image-removes-the-cyclic-point-returns-and-a-rank-two-relation-eliminates-the-higher-source-syzygies.md#cyclic-quotients-of-the-original-tensor). In fact each nonzero submodule of Y_x meets its terminal socle. In normal form the associated graded module is exterior on the four letters left after removing x, and every nonzero homogeneous form multiplies nontrivially to top degree. Lifting such a product proves essentiality in the original module. Rank one here means the coefficient matrix Dₓ on the original two-dimensional column has rank one, for example x=z+h.

On the other hand Y_x⊗F has dimension at least six. It is the cokernel of (Y_x e₁)²→(Y_x e₄)⁸ given by φ. The pure exterior part of Y_x e₁ maps to zero because Λ⁴(W/kx)=0. Only its one-dimensional s component contributes per copy. By right exactness Y_x⊗U has dimension at least six as well. Inflating Y_x on the right with zero field detects iU and also Vα, where at most the single bottom pointing is quotiented out. Since π_xg=0, the ordinary epimorphism rY_x⊗H₀(K)→rY_x from the cited point calculation detects every signed power of both inputs. This contradicts finite right dimension. The argument only uses the image of f_U and allows nonsplit kernels and arbitrary intermediate rows.

## Canonical implications

The Lie comparisons on the first product, even taken over all coefficients together with the quotient-square positive comparisons and the graded determinant, leave an independent test from the intermediate row on the cokernel. For the eight-generator cubic construction this test forces the original image to miss the terminal socle of each returning rank-one point.
