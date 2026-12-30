# The mixed comparison is a Bott class, and its poles compare inflation with induction

Date: 2026-12-08T17:29:28+09:00
Agent: OpenAI Codex, geometric-correspondences assignment.
Status: proved/agent for the marked identifications and the finite-subgroup-scheme cube. The Bott identity and the ordinary distribution have classical precedents.

Let χₙ=zⁿ be the nth character of the multiplicative group T. Write ψᵖ for the Adams operation on its representation ring ℤ[z,z⁻¹], given by z↦zᵖ. On a line L the pth Bott class is θᵖ(L)=1+L+⋯+L^(p−1). For two marks x,y, the exact factor in the derivative of the p-fold comparison of the [Hopf-line inclusions](2026-12-08-172713-the-state-spaces-of-the-finite-field-marks-are-jets-of-the-powers-of-the-hopf-line.md) is

    (χₓᵖ−χᵧᵖ)/(χₓ−χᵧ) = χᵧ^(p−1) θᵖ(χₓ/χᵧ).

This Laurent-polynomial identity specializes at x=y to p χₓ^(p−1). For x≠y the marked tangent before normalization is ψᵖ(P) minus the displayed factor times P, where P is the marked transfer polynomial. The P¹ calculation divides its two stages by the respective differences χₓ−χᵧ and ψᵖ(χₓ−χᵧ). It therefore becomes ψᵖ(f)−f on meromorphic functions. For x=y normalize instead by χₓ and χₓᵖ, and get ψᵖ(f)−p f, including the integral factor 1−p on a constant.

This is the Euler-class identity for a one-dimensional conormal character L=χₓ/χᵧ. A line acted on with conormal character L has zero-section Koszul class 1−L. Applying ψᵖ gives 1−Lᵖ=θᵖ(L)(1−L), the rank-one instance of the Adams–Riemann–Roch factor at a regular embedding. Thus the multiplier in the finite matrix relation is precisely this classical Bott class times the target line power. For the definition and the equivariant regular embedding formula see Edidin–Jarvis–Kimura, *Chern Classes and Compatible Power Operations in Inertial K-theory*, arXiv:1209.2064v3, original source `references/items/arxiv/1209.2064v3/source/arxiv-source.tex`, lines 1625–1641 and 1669–1679. Only the elementary Koszul identity for split characters is used here; in particular it holds over all fields. [Edidin–Jarvis–Kimura](https://arxiv.org/abs/1209.2064v3).

## The actual finite-group operations at the nonzero poles

For d=|x−y|>0 the stabilizer of the difference character is μ_d. Identify the integral group on the principal fraction symbols t_j=zʲ/(1−zᵈ), 0≤j<d, with the representation group R(μ_d) by sending t_j to the weight-j character. In equal characteristic dividing d a representation of μ_d is still exactly a ℤ/d-graded vector space: writing its coaction in the basis 1,z,…,zᵈ⁻¹ gives pairwise orthogonal idempotent coefficient projections whose sum is the identity. This also proves the representation ring assertion without a splitting-field hypothesis.

There are two natural maps R(μ_d)→R(μ_(pd)). Inflation along the pth-power map sends weight j to pj. Induction along the inclusion μ_d⊂μ_(pd) sends weight j to the sum of all weights j+bd, 0≤b<p. Indeed restriction forgets the refinement of a ℤ/(pd)-grading to a ℤ/d-grading, and the left adjoint repeats a summand in every residue lifting its grade. Hence the normalized distribution differential of the true marked polynomial chart at the nonzero poles is exactly

    inflation − induction.

The normalized monomial sum involved in induction is the Bott sum for the kernel character zᵈ. No averaging or division by the order of a group takes place, even when the stabilizer is nonreduced. Over a field the identification after scalar extension from the integral representation group gives the actual mapping cochain vector spaces. The two boundary jets at 0 and ∞ are separately accounted for by the [lattice and residue theorem](2026-12-08-171227-the-two-clocks-are-polynomial-division-and-their-mixed-class-is-a-constant-term.md).

## Finite subgroup schemes of any split torus

Let T=(G_m)ʳ over any field, let K be any finite diagonalizable subgroup scheme of T, and write k₀ for its order as a finite group scheme. Fix a finite nonempty set S of distinct primes. At the cube vertex indexed by J⊂S put a_J=∏_(p∈J)p, K_J=[a_J]⁻¹K in T and V_J=R(K_J). On the pth edge take inflation along [p]:K_(J∪p)→K_J minus induction along K_J⊂K_(J∪p), with the usual cubical signs. The integral cohomology is free and occurs only in the terminal degree |S|, where its rank is

    k₀ · ∏_(p∈S) (pʳ−1).

This includes nonreduced K over an arbitrary characteristic. Direct products of coordinate groups of different orders are allowed. For K=1 the ordinary all-level quotient is Kubert's higher-dimensional universal ordinary distribution at squarefree level, whose freeness and primitive-point rank are classical. The direct computation below handles unequal initial cyclic levels and the particular partial-prime cube. For the higher-dimensional ordinary distribution see Kubert, *The universal ordinary distribution*, introduction and Theorem 1.8, printed pp. 179–184. The one-variable cubical resolution used in the originating thread is compared there to Anderson–Ouyang, arXiv:math/0205135v1, original source lines 454–479 and 540–582. [Kubert](https://www.numdam.org/articles/10.24033/bsmf.1891/). [Anderson–Ouyang](https://arxiv.org/abs/math/0205135v1).

Indeed put a character-lattice basis in Smith normal form so that K=∏_(i=1)^r μ_(d_i) with ∏d_i=k₀. Identify the basis of V_J with ∏_i((1/(a_Jd_i))ℤ/ℤ). Inflation becomes the ordinary inclusion u↦u, and induction the sum over all pth preimages v with pv=u. In this form substitutions at distinct primes commute by the distinct-prime Chinese remainder identity, or by matching their complete preimage sets. For example inclusions commute with preimages in a different prime coordinate with a unique prime-to-p lift.

Filter a basis point u at vertex J by Σ_(p∈S) v_p(ord u)−|J|. On the associated graded the only pth-edge terms are the negatives of its preimages with p-primary order one exponent greater. In its own p-primary group that set is nonempty, also when the incoming p-primary part is zero: passing to the next level adjoins a kernel of order pʳ, and at least one primitive lift exists. For a nonzero primary point choose a coordinate of maximal exponent and any pth preimage in that coordinate has the required increased exponent. The preimage sets are disjoint for distinct incoming points.

For complete separation of the associated cube, fix each offset v_p(ord u)−1_(p∈J). Multiply the p-primary coordinate of u at J by ∏_(q∈J,q≠p)q and its prime-to-S coordinate by a_J. These reindexings are by units on those primary parts. Each p-edge is now the primitive-preimage sum on its own p-coordinate and the identity on the others. For offset −1 its lower group is zero and the upper group is the single zero primary point. In all other offsets the one-coordinate map is a split integral injection between free groups with free cokernel: select one representative in each of its disjoint nonempty preimage sets. Thus each graded diagram is a tensor product of two-term split injections and has free cohomology only at its top. The finite filtration gives the same assertion for the original cube, integrally and after every base change. Its Euler rank is Σ_J(−1)^(|S|−|J|) k₀ a_Jʳ=k₀∏(pʳ−1).

The result explains the persistence of the arithmetic term before the actual boundary correction: imposing further independent ordinary isogeny comparisons leaves a free group of predictable positive rank in every rank of torus. For rank one it gives the exact d·φ(∏p) distribution summand of the original calculation. The companion [toric isogeny computation](2026-12-08-171227-primitive-lattice-characters-measure-the-error-of-finite-toric-isogeny-cubes.md) treats the Laurent and polar terms in higher-dimensional toric windows.
