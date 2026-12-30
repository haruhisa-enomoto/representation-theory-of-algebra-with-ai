# A strict matrix rank inequality and restriction of a whole two-layer system

Date: 2026-12-13T01:15:01+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let A be a basic selfinjective finite-dimensional algebra without simple projective summands over an algebraically closed field. Let X₁,…,Xₘ be projective-free representatives of nonzero pairwise Hom-orthogonal scalar bricks in stmod A, generating it by unshifted extensions, sums and summands. If J²Xᵢ = 0 for J = rad A and every i, then

    m = s(A).

There is no bound on the Loewy length of A and no hypothesis on its Nakayama permutation. In particular, this gives both inequalities for an additive stable equivalence in the node-free selfinjective case whose simple images have this property, by the [transport and realization theorem](2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md). One may apply any common stable autoequivalence before testing the hypothesis. Over a multivertex selfinjective algebra a generating singleton has at least three Loewy layers at every syzygy.

## A rank test for arbitrary systems

Here no length restriction is imposed on the Xᵢ. Use the cited realization F from mod B to mod A taking the ordinary simples Lᵢ of a basic selfinjective B to the specified Xᵢ. Use its **left** adjoint G, which is exact, preserves projectives and induces a quasi-inverse stable equivalence. Indeed the kernel of F is projective on both sides and its other dual is again projective on both sides by Frobenius duality. Thus the left adjunction passes to stable categories. Write Sᵥ for the simples of A and set

    gᵥ = dim G Sᵥ > 0,       dᵢ = dim P_B(Lᵢ) > 0.

For a map h:Q→P between finite projective A-modules let ρᵢ(h) be the rank of Hom_A(h,Xᵢ). Put Y = im h, let c(Y) be its composition vector and let G₀Y denote the projective-free part of GY. Then

    gᵗ c(Y) − Σᵢ dᵢ ρᵢ(h) = dim G₀Y.                         (1)

In fact ρᵢ(h) equals the dimension of maps Y→Xᵢ factoring through projectives. These are exactly the maps extending to P, by injectivity of each intermediate projective. The adjunction identifies the ordinary and stable Hom comparisons with those for GY→Lᵢ. A map from a projective-free module to a simple through a projective is zero, since otherwise lifting to its cover splits off that cover. Thus ρᵢ(h) counts the copies of P_B(Lᵢ) in GY. Exactness of G gives (1).

For **every nonzero radical matrix h** the right side is at least one. Indeed Y lies in JP and has no nonzero projective summand, since its inclusion would split in P. Equality holds precisely when Y is isomorphic to one of the Xᵢ. In particular the matrix of the composite of the cover and hull of Xᵢ attains the minimum. Formula (1) is the projective-factor formula of [Claim 31](2026-12-05-144520-composition-vectors-and-ranks-of-maps-through-projectives.md) in a form that can be applied to matrices obtained by deleting blocks.

## The algebra on the short arrows

The assertion is blockwise. A block with an indecomposable projective of length two is an isolated radical-square-zero cycle. Indeed its unique outgoing arrow ends at the vertex of its simple socle, and this is the only arrow into that vertex by the injective hull. The Nakayama permutation transports this pattern around its orbit, isolating the cycle. Claim 13 applies on such blocks. We may thus suppose that every indecomposable projective has Loewy length at least three.

Fix a vertex section E and write Σ for the two-sided socle. Then Σ⊂J². Put

    U = ann(J²),       Z = U ∩ J².

Both annihilators of J² agree by Frobenius duality, since J² is invariant under the Nakayama automorphism. In particular U⊂J, and JU+UJ⊂Σ. Choose an E-bimodule complement W of Z in U. The algebra

    C = E ⊕ W ⊕ Σ  ⊂ A

is Frobenius with the same socle, vertex labels and socle permutation, and has radical cube zero. In fact the product form of a Frobenius functional on A restricts to U with left and right radicals Z, by double orthogonality. Thus it is nondegenerate on W, where products take values in Σ. The vertex section pairs perfectly with Σ on both sides, so the restriction to C is nondegenerate as well. Multiplying by W detects every nonzero W-component in the radical. Hence the socle of C is Σ.

Choose a further E-bimodule complement L so that J = W ⊕ L ⊕ J². The key is that L acts by zero on every Xᵢ. This will also ensure that restriction does not increase their ordinary Hom spaces.

## Indecomposability on the short arrows

Fix a nonsimple X = Xᵢ and assume now that **all** Xⱼ are killed by J². Write T = X/JX and R = JX = soc X. The latter equality holds since a simple submodule outside JX would split. Consider the bipartite quiver representation with source spaces Tᵥ, sink spaces Rᵥ and arrow maps from a Peirce basis of W. We prove that it is indecomposable, including the exclusion of any isolated summand at a source or sink.

Let h:Q→P be the composite of the projective cover of X and its injective hull. Its entries belong to U since J² kills X. Identify the tops of Q with T and the socles of P with R. Suppose the quiver representation splits into nonzero parts indexed by a, with T = ⊕Tᵃ and R = ⊕Rᵃ. Use compatible projective decompositions Q = ⊕Qᵃ and P = ⊕Pᵃ, using covers and injective hulls. The off-diagonal blocks of h have entries in Z. Indeed for each projective generator in Qᵃ its image multiplied on the left by any w in W lies in Rᵃ. Thus the entries in the other rows are left-annihilated by W. On U that forces them into Z by the nondegenerate product pairing on W.

Let hₐ be the diagonal blocks, allowing a zero domain or codomain. The off-diagonal entries are in J², so for every j

    ρⱼ(h) = Σₐ ρⱼ(hₐ).

Moreover c(im hₐ) ≤ c(Tᵃ)+c(Rᵃ) entrywise. The image of JQᵃ is in the socle of Pᵃ, and the remaining quotient is generated as a vector space by the top of Qᵃ. Consequently

    gᵗ(c(Tᵃ)+c(Rᵃ)) − Σⱼ dⱼ ρⱼ(hₐ) ≥ 1.

For a nonzero block this follows from (1), and for a zero block from positivity of g and the nonzero part of the quiver representation. Summing gives at most one part, because (1) for h has right side one.

## Vanishing of the other arrows

The full representation on the arrows of W and L has open orbit with these fixed top and bottom spaces. For completeness, vary all arrow maps freely from T to R, killing R. These modules satisfy all relations since they are modules over A/J². They have no projective summands. Near the specified point the two layers remain the actual top and socle, by the open rank conditions. The [open-orbit argument](2026-11-19-074802-graded-hereditary-count-and-radical-cube-zero.md) for a generating system applies. Indeed the stable Hom spaces from the Xⱼ have upper semicontinuous dimensions. For j≠i they remain zero and for j=i detection forces dimension at least one. Thus the ordinary Hom dimension from X and the dimension of its projective-factor subspace remain constant, by opposite semicontinuities. The identity map extends locally in the ordinary Hom kernel bundle to isomorphisms. An isomorphism gives basis changes on T and R, proving the orbit assertion.

Keeping the W-arrows fixed, the stabilizer on these two layers must therefore have an open orbit on the vector space of the L-arrows. This stabilizer is the automorphism group of the indecomposable quiver representation just proved. Its endomorphism algebra is local with residue k. The scalar units act trivially by simultaneous change of basis. The remaining group consists of 1 plus the nilpotent radical, so has a nonzero invariant linear functional on the L-arrow space whenever that space is nonzero. For instance, on each vertex space choose a basis adapted to the radical-power filtration so that the group acts by unitriangular matrices. On duals and tensor products one again has triangular matrices with unit diagonal in suitable bases. Such a functional precludes an open orbit. Hence the L-arrow space is zero. Simple Xᵢ already have zero radical action.

## Restriction and generation

All Xᵢ remain projective-free over C since Σ kills them. Their ordinary Hom spaces agree over A and C by the vanishing just proved. Their projective-factor subspaces agree as well. To see this, embed Xᵢ in its A-injective hull P. Its image lies in UP, where on a summand Aeᵥ this notation means Ueᵥ. Project each such summand of UP to (W⊕Σ)eᵥ along a vertexwise complement of Σ in Z. This is C-linear because WZ=0. Its composite on Xᵢ is injective, as it fixes the socle and the socle of Xᵢ over C is unchanged. This gives an embedding in the direct sum P′ of the corresponding Ceᵥ. Maps to Xⱼ through projectives are obtained by extending along these embeddings, over either algebra. Maps out of P and P′ to Xⱼ are prescribed by the same arbitrary choices of generator images. Their composites agree since the projection difference is in J²P.

Finally each Sᵥ is a summand in stmod A of a module filtered by the Xᵢ. One may use the realization F and a module whose stable image is Sᵥ. Thus Sᵥ is an actual summand of that filtered module by Krull–Schmidt. Restriction to C preserves the summand and the filtration, and Sᵥ is the corresponding simple over C. This proves generation in stmod C. The argument needs no assertion that restriction sends projectives to projectives. The [radical-cube-zero theorem of Claim 13](2026-11-19-074802-graded-hereditary-count-and-radical-cube-zero.md) now gives m = s(C) = s(A).

## Perfect fields

Let A be selfinjective over a perfect field, without semisimple blocks. The same conclusion holds as equality of rational permutation characters for any Galois-stable geometric generating system satisfying the common length hypothesis. Indeed the union of radical-square-zero blocks can be handled separately, with only ordinary simples as nonprojective indecomposables. On the rest choose E, W, L already over the ground field using separability of the semisimple quotient and hence semisimplicity of the category of E-bimodules. The radicals, annihilator spaces and their intersections commute with algebraic closure. Equality of the left and right annihilators and the socle assertions can also be checked in the split basic corner. For precision, after extension take a full basic idempotent e in the vertex section. All these ideal calculations pass to the corner because 1 belongs to EeE, so for E-bimodule subspaces V,V′ one has eVV′e = eVeV′e and V = E(eVe)E. This also identifies the corner of each annihilator with the annihilator in the corner. Thus eCe is exactly the algebra constructed above in eAe, and e is full for C too.

Restriction commutes with these two Morita reductions and with the Galois action before reduction. It therefore gives a Galois-stable generating system on the geometric radical-cube-zero algebra with exactly the original permutation on its members. Its geometric ordinary simples are those from the same vertex section. Apply the [radical-cube-zero character theorem](2026-12-05-145956-simple-permutation-characters-for-radical-cube-zero-forms.md). This applies in particular to an additive stable equivalence when the transported geometric simple system has the stated properties. Passing to orbits gives the count over the ground field and all its algebraic extensions.

## Canonical implications

In a counterexample over an algebraically closed field, after reduction to the node-free selfinjective setting every common syzygy of either transported system must include a member with at least three Loewy layers. The rank inequality (1) applies without a layer hypothesis. The deletion step above uses the common two-layer hypothesis to make every omitted off-diagonal block act by zero on every test module.
