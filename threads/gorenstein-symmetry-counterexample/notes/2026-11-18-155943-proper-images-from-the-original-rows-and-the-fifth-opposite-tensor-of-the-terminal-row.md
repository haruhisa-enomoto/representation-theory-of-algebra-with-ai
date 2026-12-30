# Proper images from the original rows and the fifth opposite tensor of the terminal row

Date: 2026-11-18T15:59:43+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Use the [signed triangular construction](2026-11-18-155633-the-first-raising-module-detects-every-original-product-and-the-receiver-must-die-over-the-old-base.md) with P₀, B e₀=k, U≠0, Jⁿ⊗^L U=0 and B⊗^L U=C⊗^L U=0. Even with a proper original projection g:C→R₀, every intermediate row C generated at zero gives infinite ordinary right regular dimension. The same holds for arbitrary direct sums of the five original rows when B=G₀/xG₁ and Dₓ has rank one. There is a proper projection from the terminal row that induces isomorphisms on both tensor groups with D B. Its ordinary realization below has dimension 661, with a shift of the intermediate right simple recurring at the fifth tensor.

## Intermediate modules generated at zero

Under finite right dimension the argument for the [surjective projection](2026-11-18-155759-an-intermediate-row-surjecting-onto-the-original-row-cannot-kill-a-receiver-of-finite-original-tensor-lifetime.md#the-kernel-of-the-surjection) still proves that T and Vα persist, since the Hⱼ kill U and at least one detects M. The positive original field restrictions must therefore be surjective on the same ordinary targets.

Write S=R₀e₀=k². For any nonzero b∈S the cyclic right submodule bΓ in R₀ is isomorphic to G₀. Indeed the only original relations lie at four and are ρ(u)=F(u)(s−2z). If one of these lies in b⊗e₀Γe₄, take a nonzero functional ℓ annihilating b. Its cubic s coefficient ℓF(u) must vanish. The identity F(u)x=−efhz Dₓu and the fact that the four Dₓ span the space of two-by-two matrices imply u=0. This proves the cyclic submodule assertion.

If g has rank two at zero it is onto, which is [already excluded](2026-11-18-155759-an-intermediate-row-surjecting-onto-the-original-row-cannot-kill-a-receiver-of-finite-original-tensor-lifetime.md). If it has rank one and C is generated at zero, its image is the projective module bΓ. Its quotient tensor with U must vanish in ordinary degree since C⊗^L U=0, whereas G₀⊗U=U₀≠0 by the [dimension identity](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md). In rank zero the whole map g is zero. The positive field restrictions now give Extʲ(C,J⊕C)=0 for every j>0. Since C⊗U=0 and dim U is a positive multiple of v, C has zero alternating sum. The [arbitrary-kernel restriction](2026-11-18-155759-an-intermediate-row-surjecting-onto-the-original-row-cannot-kill-a-receiver-of-finite-original-tensor-lifetime.md#a-restriction-on-an-arbitrary-kernel) gives dim C=a v. Then χ(C,C)=0 and vanishing of its positive self-extensions forces C=0. The intermediate forward regular cone is T itself for C=0, again contradicting finiteness.

## The five original rows on the rank-one exterior coefficient

For rank-one Dₓ, the first Tor of Rᵢ with D B has dimension vᵢ by the [point calculation](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md#returning-points-on-the-entire-projective-quadric). A summand R₁,R₂ or R₃ in C gives at least four dimensions in Tor₁(C,D B), while Tor₁(R₀,D B) has dimension one. Hence g fails the required injection on this positive field.

If R₄ is a summand, take R₀ as the target for the dual Ext comparison. The terminal row has projective class 2[G₃]−8[G₄] and R₀ has vector (2,10,20,20,8). Thus χ(R₄,R₀)=−24 and dim Ext¹(R₄,R₀)≥24. On the other hand dim Ext¹(R₀,R₀)≤16 from its two terminal relations. This leaves at least eight classes outside the original image for every g. All remaining direct sums consist of copies of R₀, which are generated at zero.

## A proper row with both coefficient comparisons invertible

Over ℚ let U=M₀=N(k,0), B=G₀/eG₁ and C=R₄. Take g to be left multiplication on J by η=fhzs, and take q=q₀g where q₀:R₀→B is nonzero. Under both identifications Hⱼ(J⊗^L D B)=D B for j=0,1, the map on the row tests is left multiplication by η from the top to the bottom of the left exterior point D B=P_e. It is an isomorphism there. Indeed η has nonzero complementary cubic s coefficient in the normal form with s on the left modulo right multiples of e. Thus q is nonzero and g is nonzero with proper image, since C has zero bottom. Both C and B kill U and Q(iU)=0.

Choose α nonzero and put M=P₀⊕W with W=U/P₀. Map P₀ to any nonzero bottom vector of I, kill W and put f_U=0. The graded determinant is one by u=b=m=v and cᵀw=0. The preceding dimension deficit at R₀ proves infinite right regular dimension.

For the other side write Q′ for right signed tensor and Ind for right induction from Γ to the triangular base. Then Q′D T=Ind C. On Ind Z the signed triangle starts with (Z⊗M)⊗ₖD T and has middle term Ind(Z⊗J′), where J′=J⊕U⊗B. When Z=CJᵃ, Z⊗U=0 for every a≥0. The deleted-bottom sequence then gives Z⊗W=(Z e₀)[1].

The first value of a with (CJᵃ)e₀≠0 is a=3, where it has dimension sixteen in degree zero. Indeed C=e₄J and Jᵃ⁺¹e₀ is computed successively from P₀. For any ordinary old input supported up to r<4 all terminal relations tensor to zero, so the next tensor is ordinary, supported up to r+1, and its new top has twice the dimension at r. This follows directly from the [right projective row presentations](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md#bimodule-and-tor-e5e13-pages-68) with generators wᵢ,bᵢ in degrees i−1,i and relations only at four. Four steps give the asserted sixteen.

Until a=3 the signed source is zero. Hence (Q′)⁴D T=Ind(CJ³). At the next step Z⊗W is k¹⁶[1] and the product kills W. Its cone splits off (D T[2])¹⁶, giving the claimed recurrence at power five. The opposite regular input at the bottom old vertex contains D I in its old restriction. The killed W summand contributes (D I⊗W)⊗ₖD T[1] as a direct summand of its signed tensor. This coefficient is nonzero, since χ(W,I)=χ(U,I)−χ(P₀,I)=−2. Every resulting positive shift maps to zero in the ordinary evaluation target and has a recurring right power. This proves infinite left regular dimension.

## Corrected ordinary dimensions

For this column and B e₀=k, summing the blocks of the [ordinary graded Cartan matrix at one](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md#necessary-compatibility-of-the-graded-kernels) gives

    dim R = 83 + (256 + |U||B|) + (4 + |U|) + |C| + dim C e₀ + (10 + 2|M|).

Here |−| denotes total vector-space dimension. The diagonal ideal block at the intermediate vertex is C⊗P₀=C e₀. For the terminal row R₄ this gives 83+512+20+4+0+42=661. For the original row R₀ it gives 83+512+20+60+2+42=719. For the [terminal-kernel quartic and linear examples](2026-11-18-154832-a-terminal-kernel-clears-two-signed-tensors-and-the-receiver-reappears-in-the-third.md) it gives 83+1216+64+61+2+44=1470 and 83+1472+80+61+2+126=1824. Those three dimension counts originally assigned three to the diagonal ideal block. The 782-dimensional example has three bottom generators, so its count already used the dimension of that block.

## Canonical implications

With a receiver killed by both right rows and an original tensor power, a proper nonzero original image requires generators above zero. For a rank-one exterior added row no direct sum of original rows supplies the needed comparisons. The terminal projection attains the two isomorphisms on the added coefficient and has a separate first-extension deficit on the original bottom row.
