# A noncyclic right coefficient preserves the ordinary comparison on two lowering points

Date: 2026-11-18T15:05:24+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Over ℚ there is a 44-dimensional right Γ-module B and a single element b∈B e₀ which preserve the ordinary bottom of both M₀ and M₄. The derived tensor with B kills the incoming M₁ and M₅ and a receiving extension P of their sum. The bottom comparison from R₀⊗^L P to B⊗^L J⊗^L P is injective in both degrees. The original and added degree-two groups on J⊗^L P have the same dimension two.

## A right coefficient with an embedded projective

Use the [five-vertex base and ideal](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Write Gᵢ=eᵢΓ, K for the original two-dimensional ideal coefficient, V_j=Symʲ(ℚ²), M_j=N(V_j,−j), and R₀=e₀J. The four exterior letters are e,f,h,z and the fifth letter s satisfies s²=0 and sx+xs=d₀x. Put ω=efhz, λ=20 and r=s−λz. Take c₁=efh. Choose the exterior cubic c₂ dual, under right exterior multiplication to ω, to the Lie element acting by D=H+E, where H=x∂ₓ−y∂ᵧ and E=x∂ᵧ. Thus c₂z=0 and c₂s on a point acts by ωD.

Present B on b at zero and p at one by the relations

    p r = 0,       b ξ₁ + p c₁ = 0,       b ξ₂ + p c₂ = 0,
    ξ₁ = (−4−λ)ω,                         ξ₂ = c₂s.

The last two relations lie at four. In G₁/rG₂ every exterior degree has pure exterior representatives, by moving r to the left in the normal form. The classes of c₁,c₂ are independent there. Thus bΓ≅G₀ and the quotient by it has vector (0,1,4,6,2). The full vector of B is (1,6,14,16,7). Its right projective resolution has terms, in degrees zero to three,

    G₀⊕G₁,       G₂⊕G₄²,       G₃,       G₄.

The first differential is the three displayed columns. The next is left multiplication by r into the G₂ summand, and the last is left multiplication by r into G₃. Indeed r²=0, and the left r normal form identifies the kernel of each successive multiplication with its preceding image. The two extra columns create no syzygy because their terminal cubic classes are independent.

On N(W,t) with scalar central action t≠λ, the r differential on the full exterior complex contracts by interior multiplication in the z direction divided by t−λ. Truncating at vertex one leaves only the bottom W, identified by r from vertex one to zero. In the resolution of B this reduces the two terminal columns to the map W²→W² with rows

    ((−4−λ)I, D),       ((t−λ)I, D).

Here the second row has been negated, since r c_i=−c_i(s−λz) by d₀(Λ³)=0. The relative positions of the two entries in each row are unchanged. After bottom elimination the remaining operator is (t+4)D/(t−λ). The Lie operator D is conjugate to H. It is invertible on every odd V_j. This proves B⊗^L M₁=B⊗^L M₅=0, and the same vanishing on F=N(V₃,3). On M₀ and M₄ the remaining operator is zero. Both their degree-zero and degree-one tensors are the entire coefficient space. In degree zero the inclusion b gives an isomorphism from the bottom. In degree one the terminal relation coordinates (v₁,v₂) are (0,v₂) on M₀ and (D v₂/(λ+4),v₂) on M₄.

These bottom injections necessitate a projective submodule even for other right coefficients. If b gives an injection from the bottoms of M₀ and M_j for any j≥1, every degree-four relation on b annihilates both points. The degree-four normal form consists of ω and the four exterior cubics times s. The trivial point detects the ω coefficient. On M_j the residual operators are the three sl₂ generators and −j times the identity. They are independent by faithfulness and trace. Thus the cyclic module has no terminal relation. Any earlier nonzero homogeneous element has a nonzero right continuation to degree four. Indeed, in the untruncated algebra a nonzero s coefficient can be multiplied by a complementary exterior form to produce a nonzero volume times s in degree five. For a nonzero pure exterior element use a complementary form followed by s. A nonzero monomial continuation has a nonzero prefix to degree four. Hence bΓ≅G₀. In particular an entirely cyclic row passing these ordinary comparisons cannot kill M₁.

## Two incoming points and their terminal connecting map

Adapt the [mixed terminal construction](2026-11-18-145927-a-terminal-kernel-and-a-quartic-off-diagonal-entry-reach-the-second-homology.md). Let Y have basis t,zt at three and two, with ht=2zt, st=zt, e=f=0. Let Y⁺ be exterior on h,z, generated at three, with s=3z−h and e=f=0. Form Y→L→Y⁺ by imposing (s−3z+h)u=zt on a lift of the top of Y⁺. On these modules the exterior rules determine the lower actions, and s−3z+h kills t. Thus the extension is nonsplit, with vector (0,1,3,2,0).

On Y the point cochain for M_j has differential 1+j−2μ on Cartan weight μ, times z. Matching weights are +1 for M₁ and +3 for M₅. On Y⁺ the z coefficient 3+j is invertible. Thus each point has one-dimensional Ext¹ and Ext² into L, and central deformation takes the first group isomorphically onto the second. Set V=M₁⊕M₅ and take L→P→V using the cocycles ψ₁=ℓ₁t and ψ₅=ℓ₃t, where ℓ_μ extracts the corresponding weight. The two original point types are mutually derived orthogonal. Their individual self-cohomology has dimensions one in degrees zero, one, three and four. The two connecting isomorphisms therefore give Ext⁰,¹,²(M_j,P)=0 and one dimension in each of degrees three and four for j=1,5. The full r complex on L is acyclic, by the nonzero z coefficients on its two constituents. As L₀=L₄=0 the row resolution gives B⊗^L L=0, hence B⊗^L P=0. The original row R₀ also kills L because its resolution uses only these endpoints.

Write Y_P=J⊗^L P. The first homology Z of Y_P embeds in W=M₀⊕M₄ as the kernel of Δ:W→J⊗L. Indeed J⊗^L L is ordinary since L₄=0, and J⊗^L V≅W⊕W[1] by the [point tensor calculation](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) and Ext²(W,W)=0. At zero the target of Δ vanishes. At four it equals K⊗L₃. Writing k₊,k₋ for a weight basis of K, the row relation on each lowering summand is represented by

    p ↦ k₊⊗yp − k₋⊗xp.

Its connecting map contracts the second tensor factor with ℓ₁ or ℓ₃ and multiplies by t. This is the [top relation calculation](2026-11-18-145557-a-terminal-receiver-clears-the-first-three-extension-groups-and-returns-in-degree-two.md). On V₄ denote the weight-w monomial by p_w. The contraction has nonzero k₊ and k₋ components on p₄ and p₂ respectively, and vanishes on p₀,p₋₂,p₋₄. The V₀ summand has nonzero k₋ component. Therefore Z₄ is spanned by

    (1,d p₂),       (0,p₀),       (0,p₋₂),       (0,p₋₄)

for d≠0. Since R₀ has projective dimension one, H₂(R₀⊗^L Y_P) is the first Tor of R₀ on Z. Its relation kernel on W has no trivial-point component and is the lowering V₃ inside K⊗V₄. Membership in K⊗Z₄ requires both xp and yp to be of weights at most zero. Thus the degree-two original group consists of k₊⊗yp−k₋⊗xp for p in the span of xy²,y³.

For the added row write J_L=J⊗L. This module has bottom zero and top K⊗L₃ of dimension four. Its full r complex is acyclic. In the original ideal presentation the bᵢ generators give the twisted K⊗L submodule, and the wᵢ generators give the same twisted complex shifted one vertex, up to an overall sign. The twist replaces s by s+Σx C_x. On Y its r coefficient is (2−λ)I+2C_h on z, with C_h=diag(−1,1). On Y⁺ it is (4−λ)I on z plus (−I+C_h) on h. Both complexes contract, and exact sequences give acyclicity on J_L. The G₀ term and the truncated r strand are now acyclic on J_L, leaving H₁(B⊗^L J_L)≅(K⊗L₃)² and no other homology.

Projection of the B resolution onto its two terminal relation coordinates is a chain map to G₄²[1]. On J_L it identifies first homology with the preceding two copies. On J⊗^L V it identifies second homology with the pairs (v₁,v₂) described by the two rows, now inside W₄². Naturality gives (Δ₄v₁,Δ₄v₂) for the connecting map. If both are zero, v₂=(a,ad p₂+u₀p₀+u₋p₋₂+u₋₋p₋₄). In v₁ the raising part of D first gives a nonzero weight-four term unless a=0, and then gives a nonzero weight-two term unless u₀=0. The two other coefficients are free. It follows that H₂(B⊗^L Y_P) is two-dimensional and its second terminal coordinate is exactly the span of p₋₂,p₋₄ in Z₄. Its full homology has dimensions 6,16,2 in degrees zero, one, two, from the same triangle. There is no higher homology.

The ordinary bottom element b induces R₀⊗^L P→B⊗^L Y_P. After projection P→V the source map is an isomorphism because R₀⊗^L L=0. On J⊗^L V≅W⊕W[1], the bottom inclusions on both points are isomorphisms onto their degree-zero B tensors. Hence the comparison on P is injective in each of its two degrees, with dimension six in each. This repairs the ordinary loss caused by the single trivial-point coefficient.

## Why the added generator needs higher syzygies

Suppose bΓ≅G₀, B e₀=kb, B⊗^L F=B⊗^L P=0 and pd B≤1. Let a_i be the signed multiplicities of G_i in a minimal resolution of B. Then a₀=1 and a₁=d≥0 is the number of new generators at one, since there is no relation on b. The two Euler equalities give a·(1,4,6,4,1)=0 and a₁+3a₂+2a₃=0. Put x=a₂+a₃. Since Y⊂P, Tor₁(B,Y) injects into Tor₁(B,P)=0. Thus x=dim(B⊗Y)≥0. The equalities give

    a₂=−d−2x,       a₃=d+3x,       a₄=−1−2d.

The same injection gives Tor₁(B,L)=0, and χ(B⊗^L L)=0 gives B⊗L=0. A minimal generator at three would contribute a nonzero ordinary tensor with L₃, as relations into this summand start at four and L₄=0. Thus there is no such generator and a₃≤0. This forces d=x=0, giving the dimension vector of G₀−G₄. It is too small to contain G₀. Hence every such right coefficient has projective dimension at least two.
