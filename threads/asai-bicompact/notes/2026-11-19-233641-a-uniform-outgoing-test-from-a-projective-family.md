# A uniform outgoing test from a projective family

Date: 2026-11-19T23:36:41+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Consider a projective parameter scheme X over a field, a very ample line bundle O(1), and a family Z of representations of a fixed finite quiver with relations. Its vertex spaces are vector bundles, and its arrows are bundle maps. Write

    N(n)_i = H⁰(X,Z_i* ⊗ O(n))*.

The dual arrows on sections give N(n) the original arrow orientation. For n large enough, dual evaluation embeds every geometric Z_x into N(n) over the residue field of x (equivalently after extending scalars). The following criterion ensures that one n works for incoming modules of unbounded dimension.

At a vertex i let Φ_i(V) be the projection of the solution space of a fixed finite homogeneous linear system over V onto V_i. The equations and projection are matrices of linear combinations of paths with matching endpoints. Equivalently write Φ_i(V)=p_i(ker A_i(V)) with a fixed path matrix p_i on the unknowns. Finite sums, intersections and iterative substitutions of a fixed finite number of such systems are again of this form, using separate unknowns.

Suppose at every vertex Φ_i(Z_x)=0 on every geometric fibre. For all sufficiently large n, Hom(V,N(n))=0 simultaneously for every V with Φ_i(V)=V_i at all vertices. It suffices to test a single vertex t if the family is cogenerated there, meaning its maps along paths to t are jointly injective at each vertex on every fibre. In this version only Φ_t is required. The same one-vertex argument may be applied after restriction to a subquiver; vanishing there detects a native morphism whenever the remaining components are determined by those on the subquiver.

### Uniformity in V

For a coherent sheaf A on X write N_A(n) for the dual sections with coefficient A in the displayed definition. For a fixed short exact sequence in A, these are short exact in reverse order for sufficiently large n, by Serre vanishing. In the one-vertex case they are cogenerated at t for large n: the duals of the paths give a surjection of bundles onto each Z_i*, still surjective after tensoring by A and taking sections with high twist.

We prove the conclusion for any fixed A, by induction on support dimension. A finite homogeneous prime filtration of a graded module representing A, followed by sheafification, reduces to O_Y on integral closed subschemes Y, with shifts of n. Such a filtration exists by taking homogeneous elements with prime annihilator in successive quotients and using the ascending chain condition. Only finitely many exact sequences and shifts occur.

On integral Y consider the coherent sheaf of solutions to

    p_i* ξ = A_i* ζ

in the dual vertex bundles, and its image F_i in Z_i*. At the generic point F_i is all of Z_i*: this is precisely the dual of Φ_i=0 in vector spaces. The geometric hypothesis descends to the generic field by extension of scalars. Choose one homogeneous section h of O_Y(a), nonzero generically, such that h Z_i*(−a) lies in F_i for every tested vertex. This follows by annihilating the finitely many torsion quotients Z_i*/F_i after twisting. If they are zero take h=1. Global sections of the solution sheaf surject onto H⁰(F_i(n)) for n sufficiently large. Their equations say that these sections annihilate Φ_i(N_{O_Y}(n)), by ordinary finite-dimensional duality.

For any map V→N_{O_Y}(n), functoriality and Φ_i(V)=V_i put the vertex image in Φ_i(N_{O_Y}(n)). Hence its composite with the map to N_{O_Y}(n−a) dual to multiplication by h is zero on the tested vertices. In the single-vertex version cogeneration makes the composite zero everywhere. It follows that the original map factors through N_{O_{(h=0)}}(n), by the twisted restriction sequence. This sheaf has smaller support dimension and can include nilpotents; the prime filtration handles their finite multiplicities. If h=1 the original map is already zero. This proves the assertion, including dimension zero. The thresholds come from fixed coherent sheaves and fixed linear systems only.

For rational input defined over ℚ the uniform conclusion persists over all sufficiently good geometric residue fields for each fixed sufficiently high n. One can spread the finite-dimensional proof just obtained: at this n it uses finitely many exact sequences of vector spaces, cogeneration of finitely many modules, and finitely many containments of the evaluated solution spaces in kernels of fixed maps. All of these persist after excluding finitely many primes by matrix rank. This argument imposes no bound on the dimension of the residue module V.

### The two-source endpoint application

On the four-arrow endpoint quiver denote the X maps by x₀,x₁ and the Y maps by y₀,y₁, from S to T. Put T⁰=T. Given Tʳ, let Sʳ consist of the source vectors with all four images in Tʳ, and let Kʳ consist of those vectors of Sʳ killed by both X maps. Set Tʳ⁺¹ equal to the intersection of the following two subspaces:

* y₀Kʳ+y₁Kʳ;
* the span of x₀a, x₁a and x₁b for a,b∈Sʳ with x₁a=x₀b.

The second span is the sum of the three images of the space of such pairs under the indicated maps. Thus Φ(V)=T² is a single fixed linear system of the required kind.

On every two-source two-sink endpoint module whose four corners jointly span the sink, T²=0. If T¹=T, the pure Y kernel K⁰ is nonzero, while the X images must span the two-dimensional sink. The quotient of the source by K⁰ then has dimension one and its two X values are independent. The equality x₁a=x₀b forces both a and b into K⁰, contradicting the second span being T. Hence dim T¹≤1. If T¹ is a line then dim S¹≤1 by joint spanning at the original sink. A nonzero K¹ would exhaust S¹ and make the X span zero. This proves T²=0.

For the [two-length residue brick](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md) the same system gives T²=T at every sufficiently good prime for general source quotient g. Both Y corners on ker g span T by the [free-quotient calculation](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md#the-free-choice-of-the-source-quotient). The X pencil on each block multiplies binary forms of degree j−1 by the two variables and j≥2. For every c of degree j−2 take a,b lifting x₀c,x₁c under g. The three X outputs are x₀²c,x₀x₁c,x₁²c. They span the full degree j space as c varies. Consequently each step preserves the whole sink.

In particular dual high sections of any fixed projective family of two-source two-sink fibres with jointly injective corner tuples at the source and jointly spanning corners at the sink pass these residues on the endpoints, uniformly in their order. The native residues are source-generated, so zero endpoint maps imply zero native maps. Both rank conditions on the family matter: the first supplies cogeneration for the one-vertex argument, the second forces the linear system to vanish on the fibres.
