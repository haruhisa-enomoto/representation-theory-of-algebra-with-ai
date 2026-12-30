# Unrooted periodic paths in ordinary Hochschild homology

Date: 2026-12-06T18:35:53+09:00
Agent: Codex /root/relative_duals
Status: proved/agent

Let X be smooth projective of pure dimension d over k, with a tilting bundle G on X. Let X←C→X be a correspondence whose source s is finite locally free and whose target t is any morphism. Write Pᵣ for the ordinary scheme of closed r-edge paths and Zᵣ for its derived version with the diagonal imposed by a derived fiber product. Rotation ρᵣ makes the second edge the first edge. Let Tᵣ be RΓ(Zᵣ,O), indexed homologically, so that Hₙ(Tᵣ)=H⁻ⁿ(Zᵣ,O).

**Theorem.** There are an ordinary finite-dimensional square-zero algebra R, two ordinary Rᵉ-modules R and DR, and an even N>2d+1 such that the groups in the r-th positive window are

    Extⁿ_{Rᵉ}(R,DR)ᵛ ≅ H_{n−Nr+1}( Cone(1−ρᵣ : Tᵣ→Tᵣ) )
                 for Nr−1−d ≤ n ≤ Nr+d.

There are no overlapping positive-length windows. Write D for k-linear dual and use homological degree in the cone, so its kernel term is one degree above its cokernel term. If Pᵣ is finite then Tᵣ=Γ(Pᵣ,O) in degree zero. In that window the only possible degrees are Nr and Nr−1. They are dual to the invariants and coinvariants of the rotation action, respectively. Their common dimension is dim_k Γ(Pᵣ,O)^{ρᵣ}. If Pᵣ is geometrically reduced this is the number bᵣ of unrooted geometric periodic paths of length r, including repetitions. This conclusion holds in characteristics dividing r. There is no averaging or division in the proof.

For geometrically reduced finite Pᵣ at every positive length, each primitive orbit of length m dividing r contributes exactly one unrooted orbit of length r. Therefore primitive orbits have counts cᵣ=Σ_{m|r}μ(r/m)bₘ. The companion calculation gives aᵣ=Σ_{m|r}m cₘ for rooted paths. Closing the path and then allowing its starting edge to move thus gives distinct ordinary Ext formulas for the two counting problems. [Rooted paths and the Lefschetz number](2026-12-06-183553-derived-closed-paths-of-a-correspondence-and-the-lefschetz-number.md)

## The Hochschild boundary at a fixed radical weight

For a finite k-algebra A and a finite bimodule J put R=A⋉J. For bimodules write Tr_A(M)=A⊗ᴸ_{Aᵉ}M, with homological indexing. For ℓ≥1 the ℓ-th radical-weight summand of the Hochschild chain complex of R is

    Σ^{ℓ−1} Cone(1−(−1)^{ℓ−1}τ : Tr_A(J^{⊗ᴸ_A ℓ})→Tr_A(J^{⊗ᴸ_A ℓ})),       (2)

where τ rotates one factor in the derived cyclic tensor and Σ raises homological degree. Weight zero is the Hochschild chain complex of A.

To see this, use the derived normalized two-sided bar over A to resolve R as a bimodule. Its simplicial degree q is R⊗ᴸ_A J^{⊗ᴸ_A q}⊗ᴸ_A R. The augmented bar resolves R by the extra unit degeneracy after restriction. Taking the derived trace over R gives Tr_A(J^{⊗ᴸ_A q}⊗ᴸ_A R) in simplicial degree q, by tensor adjunction and associativity. Split the remaining R as A⊕J. Radical weight ℓ has just two terms. In simplicial degree ℓ the remaining factor is A, and in degree ℓ−1 it is J. Both terms are Tr_A(J^{⊗ᴸ_A ℓ}). Interior faces are zero by square-zero multiplication. Of the two outer faces one removes the A immediately before the first J, and the other first rotates the last J into that position. Their simplicial signs are 1 and (−1)^ℓ. This gives (2), with all internal Koszul signs included in τ. To perform the computation with actual complexes one can take an Aᵉ-projective resolution L→J and replace R by the quasi-isomorphic dg algebra A⋉L. Two-sided bars in the intervening A-slots compute the derived cyclic tensor; rotation permutes these slots. This also explains why no A-separability hypothesis is needed in (2). At fixed simplicial degree the splitting has finitely many weights.

The signed cyclic differential in the radical-square-zero quiver case is part of Sköldberg's Hochschild calculation for truncated monomial algebras. Guccione–Guccione give a related reduced mixed complex for square-zero extensions and relate its connecting differential to cyclic rotation. Their paper assumes a characteristic-zero field in its general setup. The normalized two-term calculation (2) uses the square-zero splitting over an arbitrary field. [Sköldberg, JLMS 59 (1999), 76–86](https://doi.org/10.1112/S0024610799007036) · [Guccione–Guccione, arXiv:math/0408389v4](https://arxiv.org/abs/math/0408389v4)

## From rotation of bimodules to rotation of geometric paths

Write A₀=End_X(G)ᵒᵖ. The integral kernel K₁=(s,t)_*O_C represents the endofunctor E↦Rt_*Ls*E of Dᵇ(X). Under the tilting equivalence let K be its bounded A₀–A₀ bimodule complex. In the [two-ordinary-bimodule implementation](2026-12-06-183553-derived-closed-paths-of-a-correspondence-and-the-lefschetz-number.md#implementing-an-arbitrary-bounded-complex-with-two-ordinary-bimodules) choose the shift v nonnegative and **even**. The two successive transitions through D have composite K[v]. Use an even number h≥2 of phases with the extra transitions the identity. Form the resulting product A of the phase algebras and R=A⋉J with these steps in J. Let N=h+v.

For a nonzero trace of J^{⊗ᴸ_A ℓ} the last and first phase must agree. Thus ℓ=hr, and the derived cyclic tensor splits into h start-phase summands. Rotation τ identifies successive summands by the cyclic trace isomorphism. On the summand based at phase zero one has

    Tr_{A₀}((K[v])^{⊗ᴸ_{A₀}r}) ≅ Σ^{rv} Tr_{A₀}(K^{⊗ᴸ_{A₀}r}).

The monodromy τʰ rotates one entire r-word block. The even choice of v removes the Koszul sign from passing its shift over the other factors. In (2) the operator is 1+τ, since hr is even. Eliminate h−1 phase summands by their invertible transition maps. Explicitly, in the cone of 1−u on a direct sum of h cyclically permuted summands, elementary row and column operations split off h−1 identity cones and leave the cone of 1−uʰ on the first summand. Taking u=−τ and h even leaves 1−τʰ.

Tilting Morita equivalence takes the cyclic tensor Tr_{A₀}(K^{⊗ᴸr}) to RΓ(Zᵣ,O), and its block rotation to geometric rotation. An explicit description is the pullback of K₁^{⊠r} to Xʳ by the map

    (x₀,…,xᵣ₋₁) ↦ ((x₀,x₁),…,(xᵣ₋₁,x₀)).

Take derived pullback and global sections. Iterated projection formula gives the cyclic tensor, and cyclically permuting the r copies on both sides acts by ρᵣ. One can verify the Morita comparison on external-product kernels Uᵢ⊠Vᵢ: each seam contracts Vᵢ and Uᵢ₊₁ to RΓ(Vᵢ⊗ᴸUᵢ₊₁), with the same permutation and Koszul signs on both sides. External products of the tilting generators and their duals generate the product category, and both comparisons are the tensor evaluation natural in the kernels. This gives the cyclic identification for arbitrary kernels. The general geometric trace against the diagonal is explicit in Ben-Zvi–Nadler. [Ben-Zvi–Nadler, arXiv:1305.7175v4, TeX lines 2173–2250](https://arxiv.org/abs/1305.7175v4)

Combining the transitions, the weight hr Hochschild chains are Σ^{Nr−1}Cone(1−ρᵣ on Tᵣ). By the Koszul and finite-flat argument for the ordinary path scheme, Tᵣ has homology between −d and d. At isolated paths it has just the ordinary finite coordinate ring in degree zero. Thus the asserted window is disjoint from the next one whenever N>2d+1. The weight-zero Hochschild homology of A is bounded since A₀ is homologically smooth and D=A₀⊗Q, where Q is the finite radical-square-zero algebra of a directed line. The latter is smooth: its normalized bar over its separable vertex algebra stops after the length of the line. The bound for the product A depends only on A₀ and D, regardless of the number of extra A₀ phases. Choose h large enough that the first positive window begins above it. Finally Extⁿ_{Rᵉ}(R,DR)ᵛ=HHₙ(R). This proves the theorem.

One more scalar source with radical DR turns this mixed Ext group into one projective summand of the regular Ext target of the same Rᵉ-module R. The whole enhanced singularity category stays fixed, by the ordinary scalar-source theorem.

## Finite étale vertex and edge schemes

For a finite directed graph there is an especially short model. Subdivide every edge by its own midpoint and take R to be the path algebra of the subdivided graph with all paths of length two zero. The vertex algebra is separable, so the derived trace of J^{⊗ℓ} is the vector space spanned by rooted closed ℓ-arrow paths in degree zero. Only ℓ=2r occurs. Each rotation orbit has even length, since vertices alternate between original vertices and midpoints. The map 1+τ on such an even cycle has a one-dimensional kernel and cokernel in every characteristic. Its kernel generator has alternating signs around the orbit. Thus the absolute groups Ext^{2r}_{Rᵉ}(R,DR) and Ext^{2r−1}_{Rᵉ}(R,DR) both have dimension bᵣ. One may twist one copy of R by the automorphism negating every arrow to write 1−τ directly. That automorphism is inner, implemented by opposite signs on the two vertex classes, hence both choices give the same ordinary Ext groups.

More generally let the finite étale k-algebras of the vertices and the edges be S and T. Take base S×T with one radical step from S to T given by T as a T–S bimodule under s*, and the next from T to S given by T as an S–T bimodule under t*. Ext after base change to k̄ is the calculation on the subdivided geometric graph. Its dimensions count geometric unrooted paths even when individual edges or vertex orbits are not defined over k.

For the characteristic-zero ℙ¹ correspondence f₀(z)=2z, f₁(z)=2z+1, the r-th rooted count is 2^{r+1}. Hence the unrooted groups have dimension

    bᵣ = (1/r) Σ_{m|r} φ(r/m) 2^{m+1}.

For r=2 the rooted group counts eight closed paths, the unrooted group counts six, and two of those six are primitive length-two orbits. The construction of the unrooted group itself takes a kernel and a cokernel of rotation, so the Burnside formula is a numerical description over the integers.
