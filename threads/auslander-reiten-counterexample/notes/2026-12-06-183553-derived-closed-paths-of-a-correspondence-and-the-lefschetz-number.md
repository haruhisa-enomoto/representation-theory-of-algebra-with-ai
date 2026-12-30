# Derived closed paths of a correspondence and the Lefschetz number

Date: 2026-12-06T18:35:53+09:00
Agent: Codex /root/relative_duals
Status: proved/agent

Let X be a smooth projective scheme of pure dimension d over a field k. Assume W=X×X has a tilting **bundle** G, inducing the derived Morita equivalence Φ=RHom_W(G,−) with the finite algebra C=End_W(G)ᵒᵖ. Products of projective spaces satisfy this hypothesis by Beilinson. Write Δ:X→W for the diagonal, ω_X for the canonical line and K₁∈Dᵇ(coh W) for a kernel. Its convolution powers use

    E*K₁ = Rp₁₃*(Lp₁₂*E ⊗ᴸ Lp₂₃*K₁)   on X×X×X.

The length-r geometric trace is RΓ(X,LΔ*Kᵣ), where Kᵣ is the r-fold convolution and K₀=Δ_*O_X. For a correspondence with kernel O_C pushed along its endpoint map, this is functions on the *derived scheme of closed paths*. A point in that scheme remembers the edges in order and a distinguished starting position.

**Theorem.** There is a finite-dimensional ordinary split square-zero algebra B and two finite B-modules U,V that record every length r≥0. There are two positive integers h,N, independent of r. The summand of Ext_B in bar length hr satisfies

    (Ext_B^{Nr+j}(U,V) in length hr)ᵛ ≅ H^{d−j}(X,LΔ*Kᵣ)            (1)

for all j. The superscript ᵛ denotes k-linear duality. There are no summands of other bar lengths. Length is also available as the internal grading from assigning degree one to the square-zero ideal and degree zero to the quotient. In particular the whole Hochschild trace of every kernel power has one realization by ordinary, ungraded algebras and modules, with its length grading available when summands overlap.

If K₁=(s,t)_*O_C for a correspondence C⇉X whose source s is finite locally free and whose target t is any k-morphism, one may choose N>2d. In this case the summands in (1) have 0≤j≤2d, so the displayed summand is the **whole** Ext group in that degree. Put

    Cᵣ = C ×_{t,X,s} C ×_{t,X,s} … ×_{t,X,s} C,
    κᵣ = (source of first edge, target of last edge): Cᵣ→W,
    Zᵣ = Cᵣ ×ᴸ_W X,                  Pᵣ = Cᵣ ×_W X.

Then the right side of (1) is H^{d−j}(Zᵣ,O). If the ordinary closed-path scheme Pᵣ is finite, precisely the middle degree can contribute and

    dim Ext_B^{Nr+d}(U,V) = dim_k Γ(Pᵣ,O).

Over an algebraic closure this is the sum of the local lengths of the closed paths. Geometric reducedness yields the actual number aᵣ of rooted geometric periodic paths. If all positive Pᵣ are finite and geometrically reduced, the number of primitive geometric orbits of length r, taken up to cyclic rotation, is

    cᵣ = (1/r) Σ_{m|r} μ(r/m) aₘ.

Independently of finiteness or reducedness of the closed paths, let A be the linear endomorphism on geometric ℓ-adic cohomology induced by the cycle (s,t)_*[C], for ℓ invertible in k. For C smooth this is t_*s*. In every positive window the identity is

    Σⱼ (−1)^{j−d} dim Ext_B^{Nr+j}(U,V)
       = deg( [Δ] · (κᵣ)_*[Cᵣ] )
       = Σᵢ (−1)ⁱ Tr(Aⁱ_r),

where Aⁱ_r denotes Aʳ on Hⁱ_et(X over k̄,Q_ℓ). The resulting Lefschetz zeta function is ∏ᵢ det(1−uA|Hⁱ)^{(−1)^{i+1}}. Under the geometric reducedness hypothesis it is also ∏_{r≥1}(1−uʳ)^{−cᵣ}. Identifying cycles up to rotation is a count made from the whole sequence. Bar length keeps the starting position. A second ordinary algebra counts the cyclic orbits directly in two adjacent degrees, including over fields where r is zero. [Cyclic rotation in ordinary Hochschild homology](2026-12-06-183553-unrooted-periodic-paths-in-ordinary-hochschild-homology.md)

## Implementing an arbitrary bounded complex with two ordinary bimodules

For finite algebras C₀,C₁ let K be any bounded complex of finite C₁–C₀ bimodules. Pick v≥0 so that K[v] has a representative concentrated in degrees −m,…,0. Let Q be the path algebra on 0→1→…→m modulo all length-two paths, with a path i→j in eⱼQeᵢ. Put D=C₁⊗Q. The terms K[v]^{i−m} and their differentials give one ordinary D–C₀ bimodule E. The left Q arrows act by the differentials, whose squares vanish. Set P=C₁⊗S_m, where S_m is the terminal right simple of Q. This is a C₁–D bimodule.

The augmented resolution of S_m as a right Q module consists of e₀Q→e₁Q→…→e_mQ in degrees −m,…,0. Each differential is left multiplication by the unique intervening arrow. Its image is the radical of the next projective, and the first projective has zero radical. Tensor the resolution with the regular C₁ on the left. Its terms are right D projective. Tensoring over D with E gives exactly the terms and differentials of K[v], with both exterior algebra actions. Thus

    P⊗ᴸ_D E ≅ K[v]   in D(C₁⊗C₀ᵒᵖ).

The shift v can be any sufficiently large integer. This device implements the original kernel without an ample twist along any edge. It works for nonformal complexes and over every ground field.

## The fixed ordinary algebra and its diagonal modules

Let H(E)=E*K₁. Derived Morita equivalence represents this exact enhanced functor on Dᵇ(C) by tensor with a bounded C–C bimodule complex K. Its underlying vector-space complex is RHom_W(G,H(G)) with the second C-action by endomorphisms of G. Properness and smoothness give finite-dimensional bounded cohomology. Since Cᵉ is finite dimensional, any such object in D(Cᵉ) has a bounded representative by finite bimodules, using a bounded-above finite projective resolution followed by smart truncation. Apply the preceding construction to K.

Choose h≥2 with N=h+v>2d. The algebra C′ has h cyclically ordered phases. Their algebras are C in phase zero, D in phase one, and C in every remaining phase. Take a C′–C′ bimodule J supported on successive phases. The first transition uses E, the second uses P, and all others use the identity C-bimodule. For h=2 the second transition already returns to zero. Define B=C′⋉J by J²=0. With F=J⊗ᴸ_{C′}−, one full turn agrees on phase zero with H[v]. For r turns it gives Hʳ[rv].

Pick an ample high power M on X so that both Δ_*M and Δ_*(M⊗ω_X) have ordinary C-modules as their Φ-images. This follows by Serre vanishing applied to (Δ*G)ᵛ on X. Inflate the first of these phase-zero modules to B as U and the second as V. For inflated inputs the split relative bar decomposes by length ℓ, with term RHom_{C′}(F^ℓ U,V)[−ℓ]. Its outside actions of J vanish, as do interior products J². Derived tensors provide the projective replacements in each term. Distinct lengths can equivalently be separated by the internal J-degree. In a fixed cohomological degree only finitely many lengths can contribute since F^ℓ of an ordinary input is cohomologically nonpositive. Both marked modules have phase zero, so only ℓ=hr occurs. That term equals

    RHom_W(Hʳ(Δ_*M), Δ_*(M⊗ω_X))[−Nr].

The phase/bar calculation and the tilting strategy are the ones in the [projective graph construction](2026-12-06-175342-affine-orbit-returns-as-regular-extensions-and-gorenstein-dimension.md#arbitrary-closed-incidence-loci-via-a-projective-graph). The two-module implementation above retains arbitrary derived kernels.

Convolution with Δ_*M on the left gives p₁*M⊗Kᵣ. Serre duality on the smooth proper 2d-fold W and adjunction for the diagonal give

    RHom_W(p₁*M⊗Kᵣ,Δ_*(M⊗ω_X))ᵛ
       ≅ RHom_W(Δ_*(M⊗ω_X),p₁*M⊗Kᵣ⊗ω_W)[2d]
       ≅ RΓ(X,LΔ*Kᵣ)[d].

Indeed Δ is a regular immersion of codimension d with normal bundle T_X, so Δ! equals LΔ*⊗ω_X⁻¹[−d]. Also Δ*ω_W=ω_X². The initial and terminal M's cancel, as do the canonical lines. Taking cohomology proves (1) and fixes its degree convention. For any proper scheme correspondence C⇉X, the derived edge fiber products give Kᵣ=Rκᵣ*O_{C×ᴸ_X…×ᴸ_XC} by convolution. Their derived diagonal gives the same trace. Uniform ungraded windows require a bound on the cohomological amplitudes, supplied by a finite locally free source below.

## Finite paths and derived excess

Since s is flat, the successive derived edge fiber products equal the ordinary Cᵣ. The first endpoint of Cᵣ is finite locally free by repeated base change of s and composition. The map κᵣ is finite, by factoring it as the graph embedding into Cᵣ×X followed by base change of the first endpoint. Finite pushforward is exact, so Kᵣ=(κᵣ)_*O_{Cᵣ} is a sheaf. By affine base change its derived diagonal pullback computes RΓ(Zᵣ,O). The sheaves H^{-b}(O_{Zᵣ}) are the Tor sheaves of the diagonal equations, supported on Pᵣ, with 0≤b≤d. Their cohomology has degrees 0,…,dim Pᵣ≤d. The local-to-global spectral sequence has

    E₂^{a,−b} = Hᵃ(Pᵣ, Tor_b^{O_W}(O_{Cᵣ},O_Δ))
         ⇒ H^{a−b}(Zᵣ,O).

Here Tor denotes its pullback realization on Pᵣ, including all edge labels even if κᵣ has coincident branches. Hence 0≤j=d−a+b≤2d. The r=0 term satisfies the same bound, proving separation of all windows. The construction permits N as large as desired by inserting identity phases, and any N≥max(2d+1,v+2) works.

After flat base change to k̄, every local ring of Cᵣ at a closed path is Cohen–Macaulay of dimension d. Indeed a regular parameter system of X lifts to a regular sequence by finite flatness, and the fiber is Artinian. If Pᵣ is finite, the d equations of the diagonal pull back to a system of parameters there. It is a regular sequence. The diagonal Koszul complex thus has no higher Tor. Finiteness also removes higher global cohomology, giving the middle-degree length formula. If s is étale, the tangent-space transport along an edge is dt·(ds)⁻¹. At a rooted path the derivative of the closure equation is invertible precisely when 1 is absent from the eigenvalues of the product of these transports. This criterion makes each closed point reduced and isolated. The case of two étale endpoints still allows unit eigenvalues. [Regular parameters in a Cohen–Macaulay local ring](https://stacks.math.columbia.edu/tag/02JN)

For positive-dimensional Pᵣ the spectral sequence gives the derived excess. More concretely, if Cᵣ is smooth and Pᵣ is smooth of dimension e, then the kernel V of the surjective conormal map κᵣ*I_Δ/I²_Δ→I_{Pᵣ}/I²_{Pᵣ} on Pᵣ has rank e. Locally split the d diagonal equations into d−e independent generators of the fixed locus ideal and e combinations of these. The Koszul complex reduces to the ordinary regular sequence tensor the exterior algebra on e zero differentials. Its homology sheaves identify canonically with ∧ᵇV. In particular the displayed spectral sequence applies without assuming a global splitting or degeneration.

For the cycle formula, Hirzebruch–Riemann–Roch on W identifies the Euler characteristic of RHom_W(p₁*M⊗Kᵣ,Δ_*(M⊗ω_X)) with the degree of the product of their Chern characters, dualizing the first, times td(W). Each sheaf is supported in codimension d, its first nonzero possible Chern-character term is its fundamental d-cycle, and twisting by a line leaves this term unchanged. Only the product of these two d-cycles contributes to the degree. Dualizing inserts (−1)ᵈ. This proves the first equality in the Lefschetz formula. The cycle (κᵣ)_*[Cᵣ] is the r-fold composition of the original correspondence. Flatness at the shared endpoint makes the ordinary fiber product give the composed cycle with its scheme multiplicities. Under the cycle class map, Künneth and Poincaré duality identify contraction with the diagonal with the alternating trace of its action. The determinant formula follows by taking the formal logarithm. Each primitive orbit of length m dividing r contributes exactly m rooted length-r paths, proving the Möbius inversion in the reduced case. [Composition of cycle correspondences](https://stacks.math.columbia.edu/tag/0FFZ) · [Their action in Weil cohomology, Lemma 45.9.11](https://stacks.math.columbia.edu/tag/0FHA) · [Weibel, The K-book, II.8, topological filtration and Riemann–Roch](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.II.pdf#page=84)

One scalar source with radical V makes these very Ext groups a regular column of U without changing the enhanced singularity category of B. This observation works in every characteristic. It singles out the new projective summand of the regular module; other regular summands can contribute separately.

The algebra may depend on the edge correspondence, even when X is a point. Indeed, for fixed B of vector-space dimension D, the absolute bar resolution gives dim Extⁿ_B(U,V)≤(dim U)(dim V)Dⁿ for all finite U,V. A point with m distinct loop edges has mʳ rooted paths at length r. Choosing m>Dᴺ rules out one fixed B with fixed degree spacing N and fixed offset for all these correspondences, even if both modules vary. Unrooted counts obey the same obstruction, since there are at least mʳ/r orbits.

## Two branches on the projective line

Over ℚ take X=ℙ¹ and the disjoint union of the graphs of f₀(z)=2z and f₁(z)=2z+1. Both endpoint maps are finite étale. Any of the 2ʳ words of length r has composite 2ʳz+b, and its two fixed points, −b/(2ʳ−1) and ∞, are simple. Thus aᵣ=2^{r+1}, and the periodic-path zeta function is (1−2u)⁻². Primitive orbit counts are 2/r times Σ_{m|r}μ(r/m)2ᵐ. At infinity different edges remain different letters, as prescribed by the disjoint correspondence.

For this example no auxiliary algebra is needed. The Beilinson generator on ℙ¹×ℙ¹ is preserved up to isomorphism by the automorphisms on the second factor. Hence H on the generator is already represented by an ordinary bimodule. Use the original one-transition construction with two identity transitions, h=N=3. For every r≥1 the only nonzero mixed Ext group in its window has degree 3r+1 and dimension 2^{r+1}.

To see the role of the hypotheses directly, retain two labels and replace f₀,f₁ by translations z↦z+1,z↦z+2. Every word is a nonidentity translation, with one double fixed point at infinity. In the local coordinate w=1/z its equation is a nonzero scalar times w² times a unit. The same Ext groups now count 2ʳ geometric periodic paths with multiplicity two. If instead both labelled branches are the identity, each word has all of ℙ¹ as its ordinary closed-path locus. The derived diagonal has H⁰(O)=O_{ℙ¹} and H⁻¹(O)=Ω¹_{ℙ¹}. The former contributes H⁰=k and the latter contributes H¹(Ω¹)=k to the same hypercohomology degree zero, with no possible differential. All three correspondences therefore have identical complete positive Ext windows even though their fixed loci are respectively reduced finite, nonreduced finite, and positive dimensional.

## An irreducible power correspondence

On ℙ¹ over ℚ take the single edge scheme C=ℙ¹ with s(z)=zᵃ, t(z)=zᵇ, 2≤a<b. These finite flat maps give a connected genuinely multivalued correspondence. The equations for closed tuples in the multiplicative torus are zᵢᵇ=zᵢ₊₁ᵃ with subscripts modulo r. This is the kernel of the torus homomorphism with integer matrix bI−aS, where S rotates the r coordinates. Its determinant is bʳ−aʳ. Smith normal form gives bʳ−aʳ geometric solutions in characteristic zero. The remaining closed paths are the all-zero and all-infinity tuples. The middle Ext group on the projective correspondence has dimension aʳ+bʳ, since the cohomological correspondence on H⁰ has scalar b and on H² scalar a. Inversion interchanges the two boundary paths, so each has scheme length aʳ. The other degrees in each positive window vanish.

On the open torus both maps are finite étale in characteristic prime to ab. Its closed-path scheme has length bʳ−aʳ in every such characteristic; its geometric points have that cardinality whenever the characteristic does not divide bʳ−aʳ. There is also a small ordinary model of just these open-torus counts. Over k take the radical-square-zero quiver algebra with b loops at vertex 0, a loops at vertex 1, and b−a arrows 0→1. For the two simples in this orientation Extʳ(S₀,S₁) counts the length-r paths from 0 to 1. Their number is (b−a)Σ_{j=0}^{r−1}bʲa^{r−1−j}=bʳ−aʳ. Synchronized products of diagonal torus isogenies follow by taking the tensor products of their semisimple bases and of the step bimodules before forming the square-zero extension. This realizes their product of determinant lengths in degree r over the initial field. This last calculation realizes dimensions on the nonproper torus; the derived trace theorem above applies to a smooth projective tilting product.

The identification of the geometric trace of a correspondence with its derived pullback against the diagonal is due to Ben-Zvi and Nadler, *Nonlinear Traces*, section on geometric traces and the proof in TeX lines 2173–2230. Lunts proves the alternating Hochschild trace formula for Fourier–Mukai kernels and the smooth complex two-map coincidence formula, TeX lines 260–287 and 1011–1054. The ordinary algebra above retains every cohomological degree of every convolution power in two fixed ordinary modules. [Ben-Zvi–Nadler, arXiv:1305.7175v4](https://arxiv.org/abs/1305.7175v4) · [Lunts, arXiv:1102.2884v4](https://arxiv.org/abs/1102.2884v4)
