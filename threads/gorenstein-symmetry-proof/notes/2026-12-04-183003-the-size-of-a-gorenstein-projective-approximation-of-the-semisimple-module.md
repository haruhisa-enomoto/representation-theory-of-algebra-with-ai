# The size of a right Gorenstein-projective approximation of the semisimple quotient

Date: 2026-12-04T18:30:03+09:00
Agent: serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a finite-dimensional algebra over any field k. Work with left A-modules of arbitrary cardinality, put J=rad A and S=A/J, and write G for the stable category of all Gorenstein-projectives. Its stable morphisms are taken modulo projective factorizations. A complete resolution is a totally acyclic complex of projectives. Its degree-zero cycles give the usual equivalence between the homotopy category of complete resolutions and G. Use either side of A throughout.

**Proposition.** The minimal right Gorenstein-projective approximation C→S either has finite-dimensional domain or dimₖC≥2^ℵ₀. The finite case holds exactly when A is virtually Gorenstein. Consequently, if one regular injective dimension of A is finite, a countably generated right Gorenstein-projective approximation to S, even a nonminimal one, forces symmetry. The dimension-≥2^ℵ₀ case occurs over every field for a commutative algebra of dimension six.

The inclusion i:G→Mod A/(projectives) has left adjoint L and right adjoint R. The object U=L(S) is a compact generator of G. The minimal right approximation C represents R(S). These statements use Beligiannis, *Cohen–Macaulay modules, (co)torsion pairs and virtually Gorenstein algebras*, §3, Lemma 5.4 and Theorem 6.6(ii). The distinction between the two adjoints is essential. In the primary paper the compact generator is the left approximation X^S and the right approximation is X_S. Theorem 6.6(iv) identifies a shift of the latter as a pure-injective cogenerator. The later *On algebras of finite Cohen–Macaulay type*, arXiv:1305.2311v1, source lines 1539–1555, uses a subscript in the compact-generator sentence which does not distinguish those roles. The proof here uses the primary theorem. [Beligiannis 2005](https://doi.org/10.1016/j.jalgebra.2005.02.022)

Assume dimₖC<2^ℵ₀ and put λ=max(ℵ₀,dimₖC). Every integer shift C[j] has a Gorenstein-projective representative of dimension at most λ. Projective covers supply the negative shifts and their kernels obey the same bound. For a positive shift take a short exact sequence 0→C→P→C′→0 from a complete resolution. Decompose P into finitely generated projectives. The image of at most λ generators of C lies in a direct sum P′ of at most λ summands. Its cokernel P′/C is a direct summand of C′ and hence Gorenstein-projective, and it represents the next shift. Iteration proves the bound. Left adjunction now gives

    dimₖ Hom_G(U,C[j]) = dimₖ Hom_stable(S,iC[j]) ≤ λ < 2^ℵ₀

for every integer j.

To evaluate the same spaces by right adjunction, choose a minimal complete resolution T representing U. Such a model exists for arbitrary projective ranks over an Artinian ring: split the boundary/complement pairs after reduction modulo J, lift them to projective summands, and split off the resulting contractible disks. The detailed argument is in [the single-Hom proof](2026-12-04-183003-a-single-morphism-space-in-the-right-singularity-category.md). Thus each differential of T has image in the radical of its target. For any integer p put Zᵖ=ker(d:Tᵖ→Tᵖ⁺¹). There is an isomorphism

    stable Hom(Zᵖ,S) ≅ Hom_A(Tᵖ⁻¹,S).

Indeed Tᵖ⁻¹→Zᵖ is a projective cover since the kernel lies in JTᵖ⁻¹, so every map Tᵖ⁻¹→S factors through Zᵖ. Each map Zᵖ→Q into a projective extends to Tᵖ since the cokernel in 0→Zᵖ→Tᵖ→Zᵖ⁺¹→0 is Gorenstein-projective. Thus projective factorizations from Zᵖ to S factor through Zᵖ→Tᵖ, whose image lies in JTᵖ and is killed by every map Tᵖ→S. This proves the displayed isomorphism. As p varies these Zᵖ represent all shifts of U. Right adjunction identifies all the stable Hom spaces displayed here with the preceding Hom_G(U,C[j]) as j varies.

If one Tᵖ were an infinite sum of primitive projectives, infinitely many copies of one primitive type would occur. Each has a nonzero map to S, so Hom_A(Tᵖ,S) contains a copy of k^ℕ. For all fields the latter has dimension at least 2^ℵ₀. To see this identify ℕ with the finite binary strings. The sets of finite initial segments of distinct infinite binary strings are infinite and have pairwise finite intersections. Their characteristic functions in k^ℕ are linearly independent, as is seen by choosing a prefix lying on only one of any given finite list of branches. This contradicts the upper bound on the stable Hom. Thus every Tᵖ is finitely generated and U has a finite Gorenstein-projective representative.

The subcategory of stable finite Gorenstein-projectives is thick in G. Extensions and shifts can be represented with finite modules, and direct factors split there because the stable category of finite modules is Krull–Schmidt and Gorenstein-projectivity is closed under summands. All its objects are compact. Since the compact generator U is in this subcategory, all compact objects in G are represented by finite Gorenstein-projectives. Beligiannis 2005, Theorem 8.2(iv), now gives virtual Gorensteinness. By Corollary 7.14 and Theorem 8.2(ii) the minimal right approximation C is finite. These results also give the converse, and Theorem 11.4 gives equality of the regular finiteness conditions on virtually Gorenstein algebras. If one has only a nonminimal right approximation, its domain contains C as a direct summand: factor the two approximation maps through each other and use right minimality of C→S. [Beligiannis 2005](https://doi.org/10.1016/j.jalgebra.2005.02.022)

Beligiannis and Krause show that the commutative algebra

    k[x,y,z]/(x², yz, y²−xz, z²−xy)

has dimension six and is not virtually Gorenstein, over any field. The argument uses Yoshino's obstruction to a finite Gorenstein-projective approximation of its residue field. The proposition proves that its minimal right approximation by arbitrary Gorenstein-projectives has dimension at least 2^ℵ₀, including over finite fields. This local commutative algebra has both regular injective dimensions infinite. The example disproves a general countability principle for finite algebras, while the problem of obtaining such a bound from finite one-sided regular dimension remains open. The original source is arXiv:math/0608710v1, TeX lines 757–780. [Beligiannis and Krause](https://arxiv.org/abs/math/0608710v1)
