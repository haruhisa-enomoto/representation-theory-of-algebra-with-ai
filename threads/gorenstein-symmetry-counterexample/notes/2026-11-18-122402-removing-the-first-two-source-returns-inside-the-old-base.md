# Removing the first two source returns inside the old base

Date: 2026-11-18T12:24:02+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over ℚ a 465-dimensional nine-simple algebra in the [auxiliary-vertex construction](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) has nonzero reverse product, determinant one and no returns through the auxiliary coefficient at any depth. Inside the original factor the first two tensor powers of the source S₀ have zero new-vertex components. In the third power a shift of S₀ splits off. The opposite regular resolution detects the same nonzero old tensor with the two arms interchanged. Both regular injective dimensions are infinite.

## Coupling the lower layers of the correction

Keep C=N(k,1), U=D C, the lower brick B₀=Je₀ and the right submodule X₀⊂e₀Γ of the [441-dimensional construction](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md). Write N=D X₀. This time let M₀=B₀ itself. In L=N(k,2) take the old submodule W with its full spaces at zero through two, the three-dimensional span of e,f,h in its exterior-degree-one space at vertex three, and zero at four. These spaces are closed under arrows since the arrows lower the vertex. Thus dim W=(1,4,6,3,0). Set

    M₁=N⊕W³,                dim M₁=3v=(3,12,18,12,3).

Use multiplication B₀⊗X₀→J as β₀, with zero product on the other summand. The second auxiliary product is zero. The operator s−z on L is d₀+z wedge and gives an exact complex by contraction with the central dual vector. At vertex three its kernel is precisely kz, the image of the degree-zero differential. Replacing that space by span(e,f,h) and removing vertex four therefore preserves exactness on W. It follows that both old derived Hom groups between C and each of M₀,M₁ vanish, by the Lie resolution and its four-degree duality. Since J⊗^L C=U⊗^L J=0, the same proof as in the auxiliary-vertex reduction kills all comparisons through U. Here U has vector v, and both m₀=(2,2,0,0,0) and m₁=3v have alternating dimension zero. Writing K₀(y)=G+yJ_c, one has vᵀK₀(y)⁻¹=(1,−1,1,−1,1), since K₀(y)ᵀ sends that column to v. Thus the three-column Schur complement is unipotent up to an ordering: its first row is (1,y,0), its second is (0,1,0), and its third has last entry one. The determinant is one and the dimension is 81+272+6+2(4+48+1)=465.

The full derived comparisons satisfy

    RHom(B₀,M₁)=0,                  RHom(J⊗_Γ^L B₀,M₁)=0.

The module B₀ is supported at zero and one and its projective resolution has generators only there. The projective models of J⊗^L B₀ are supported at most at two, since the left columns Je₀,Je₁ have projective presentations with top indices at most two. Both inputs consequently have zero derived Hom into N, supported at three and four. On the other target W, their derived Hom is the same as into L because the vertex spaces and maps through vertex two agree. RHom(B₀,L) vanishes by old Lie duality: s−2z is invertible on B₀. Also RHom(J⊗^L B₀,L)=0, since D L⊗_Γ^L J=0 by [reflection of the killed lowering endpoint](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) and the [projective dual of L](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). This proves both vanishings in every degree.

## The first surviving return

Let G be the tensor functor on the factor Γ,f₀,f₁ of the base, as in the auxiliary-vertex reduction. Since G(B_*f₀)=0, the source triangle and the two comparisons give

    G S₀ = i(J⊗^L B₀)[1],                 G²S₀ = i(J²⊗^L B₀)[1].

The row W³ is unused on the second arm of β₀. In G³S₀ it therefore gives its full split field contribution from RHom(J²⊗^L B₀,W³). The Euler characteristic of this complex is −24. In fact the Euler vector of J²⊗^L B₀ is (2A)²m₀=(8,24,24,8,0), while dim W³=(3,12,18,9,0). Their pairing (dim W³)ᵀG⁻¹(2A)²m₀ is −24. A shift of S₀ therefore splits from G³S₀, and its powers never vanish. The three copies of W also yield a shift of S₀ in G S₁ from a nonzero trace-zero field class on their endomorphism space. Since some right regular cone always detects S₁, the right regular dimension is infinite.

For the opposite side set K_u=cone(B₀⊗X₀→J) and transport opposite bimodules and dual modules by the old reflection. Denote the reflected duals of B₀,W³ by B',W' and the opposite of K_u after reflection by K'_u. The old cone for that orientation splits as

    K' = K'_u ⊕ (W'⊗D B')[1].

The opposite internal factor has the two sources f₀,f₂, with the same calculation of G and Q on these two vertices and the labels one and two exchanged. In particular the old input governing G'^nS'₂ is V'=cone(K'⊗^L B'→(N'⊕W')[1]), where N' is the reflected dual of N. The W' part of the map is W' times the scalar trace D B'⊗^L B'→k. Its cone is nonzero, since B'=D(e₄J) has thirteen first self-extensions by the [upper-brick calculation](2026-11-18-120415-a-faithful-dual-ideal-action-with-nonsplit-image-and-its-regular-obstruction.md). Thus a shift of W' splits from V'.

In K'³⊗^L W' take the term with two successive K'_u factors followed by the W'⊗D B' factor. Its field part D B'⊗^L (K'_u)²⊗^L W' is the old D(W³)⊗^L K_u²⊗^L B₀ with the order reversed under reflection. The two vanishings proved above give K_u²⊗^L B₀=J²⊗^L B₀. The Euler computation proves that this field part is nonzero. Consequently a shift of W' recurs after three old cone powers. No power of K' kills V', so G'^nS'₂ does not eventually vanish. The opposite regular cone at g is B'f₁ with first tensor S'₂, giving the left regular infinity.

## Canonical implications

Ordinary attachments can pass every auxiliary comparison and remove the first two internal source returns without losing a nonzero product or the graded determinant. The third return comes from an unused summand in M₁. Its opposite obstruction uses the self-extensions of the other arm B₀. A further change has to control either this unused component in the effective product or its subsequent old tensors.
