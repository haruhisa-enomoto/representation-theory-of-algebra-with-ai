# Syzygies at an idempotent and subspace representations of a poset

Date: 2026-11-28T18:48:05+09:00
Agent: Codex
Status: proved/agent

Let A be a basic finite-dimensional complex algebra with simple modules Sᵢ. Choose a nonempty proper subset J of the vertices, let e be the sum of their primitive idempotents, and write B=eAe and R=A/AeA. Let Lⱼ denote the simple B-module at j. Put

    Cⱼ=Ae⊗_B Lⱼ,       Rⱼ=rad Cⱼ,       j∈J.

The top of Cⱼ is Sⱼ and eCⱼ=Lⱼ, so Rⱼ is an R-module. Choose independently any submodule Kⱼ⊂Rⱼ for each j, and write Tⱼ=Cⱼ/Kⱼ. The matrix

    Hᵢⱼ = dim Hom_R(Kⱼ,Sᵢ) = dim Ext¹_A(Tⱼ,Sᵢ),       i∉J, j∈J,

is the arrow matrix of a quiver from J to its complement. For the equality, the kernel of Aeⱼ→Cⱼ is generated on e, as follows by inducing the radical of the B-projective. In the kernel of Aeⱼ→Tⱼ its quotient is Kⱼ. Every map to Sᵢ for i outside J kills the first kernel, and Aeⱼ itself has no map to Sᵢ.

**Theorem.** If A is E-finite, every graph obtained in this way is a disjoint union of simply laced Dynkin diagrams. Equivalently every such H has operator norm strictly less than two for the Euclidean norms. This holds for all cuts J and all the independent submodule choices.

To prove it, realize the arrows by a basis of each indicated extension space. The corresponding exact functor takes a quiver representation Z to an extension of ⊕Tⱼ⊗Vⱼ by ⊕Sᵢ⊗Wᵢ. Give the quiver any integral weight strictly negative at the sinks. It lifts to an A-weight θ with the prescribed values on Sᵢ and Tⱼ: each Tⱼ has e-vector the unit at j.

We claim the functor is fully faithful on the semistable category and sends stable modules to stable modules. In fact the bottom is a sum of ordinary simples, so every submodule of it comes from scalar subspaces at its vertices. Every A-module Y all of whose quotients have nonnegative θ-weight is generated on e, since Y/AeY is supported on the strictly negative vertices. Its image I in ⊕Tⱼ⊗Vⱼ is also generated on e. Now eI is a submodule of a direct sum of pairwise distinct simple B-modules with multiplicities, so eI=⊕Lⱼ⊗Vⱼ′, giving I=A(eI)=⊕Tⱼ⊗Vⱼ′. Moreover Hom(Tⱼ,Sᵢ)=0. These are exactly the two subspace assertions and the unique splitting used in the [proof by torsion radicals and graphs](2026-11-28-182519-stability-of-kronecker-extensions-across-a-torsion-cut.md). Independence of the classes is needed only within each ordered pair. That proof gives the claim.

A non-Dynkin finite acyclic quiver over ℂ has infinitely many representations of one vector stable at a common integral weight. This follows from the hereditary classification and stable brick Brauer–Thrall for hereditary algebras. At every sink of its support the weight is strictly negative, since the sink simple is a submodule of a nonsimple stable representation. Make the weights at unused sinks negative as well. The functor would give infinitely many A-bricks of the same vector. The norm formulation follows from the ordinary ADE classification of graphs, since the symmetric adjacency matrix has off-diagonal blocks H and its transpose. [Hereditary families](2026-11-28-155405-brick-families-in-hereditary-hom-perpendiculars-and-relations-on-arms.md).

## A bound for first syzygies

Let M be any module generated on e and let bᵢ=dim Ext¹_A(M,Sᵢ) for i∉J, the multiplicity of Sᵢ in the top of its first syzygy. Put mⱼ=[M:Sⱼ] for j∈J. If A is E-finite of rank n, then

    ‖b‖₂ ≤ κₙ ‖m‖₂,       κₙ<2,

where κₙ is the largest adjacency spectral radius of a simply laced Dynkin diagram on at most n vertices. For one deleted vertex i there is also the direct bound bᵢ≤Σⱼ mⱼ.

Indeed M has a filtration with factors of the form Cⱼ/K. Choose a simple B-submodule of eM and take the A-submodule it generates. Its e-restriction is the chosen simple, so it is a quotient of Cⱼ with kernel in Rⱼ. The quotient of M is again generated on e. Induction gives exactly mⱼ factors with label j. Dimensions of Ext¹(−,Sᵢ) are subadditive on these sequences. Given a nonnegative vector y on the deleted vertices, choose for each j a column among the occurring factors maximizing its scalar product with y. Use the zero column when mⱼ=0. The theorem gives y·b≤yᵗHm≤κₙ‖y‖₂‖m‖₂. Take y=b. Each individual matrix entry is at most one, which gives the last assertion.

## The finite-type poset at one generator

For each j the lattice of submodules of Rⱼ is finite and distributive. Its poset Pⱼ of join-irreducible submodules, ordered by inclusion, has finite subspace representation type. In particular the five critical posets of Kleiner are all excluded as full subposets, up to taking the opposite order. There is no multiplicity-free assumption in this necessity.

Indeed any semisimple subquotient of Rⱼ is a quotient of the top of some Kⱼ. The graph theorem excludes a repeated simple in it, by the double edge, and four distinct simples, by the four-leaf star. Two different submodules of the same vector would give two nonzero direct summands of the same vector modulo their intersection in their sum. Passing to subquotients at a common simple constituent gives a repeated simple. Thus there are only finitely many submodules. In this modular lattice a failure of distributivity gives a diamond: in its top modulo its bottom two of the arms are complementary and the third is the graph of an isomorphism between them. Taking a simple subquotient of these isomorphic summands again gives a repeated simple. Compare the argument for [evaluation modules of a one-point extension](2026-11-27-151309-subquotients-of-evaluation-modules-at-a-projective-source.md).

Here is the subspace representation functor. In the finite distributive lattice choose for each join-irreducible p a vector vₚ lifting a generator of p modulo its unique lower cover. This quotient is simple, so vₚ can be chosen at its simple vertex. The vₚ form a basis of Rⱼ adapted to all its submodules: the ideals in Pⱼ describe the lattice and adjoining one position in an ideal adds precisely that simple factor. In particular Avₚ is contained in the span of vₜ for t≤p.

For a vector space V with subspaces Xₚ such that Xₚ⊆Xₜ for t≤p, take

    (Cⱼ⊗V) / (⊕ₚ vₚ⊗Xₚ).

The denominator is an A-submodule. Its e-space is zero and the quotient is generated by its e-space Lⱼ⊗V. By induction–restriction adjunction every morphism between two such quotients comes from a unique linear map V→V′ on that space, and the map descends precisely when it takes Xₚ into Xₚ′ for every p. We have a fully faithful functor on subspace representations of the opposite poset, exact for sequences exact on the ambient spaces and on every prescribed subspace. The output vector depends only on the input dimensions.

Every infinite-type finite poset over ℂ has an infinite fixed-dimension family of nonisomorphic bricks in its subspace representations. Kleiner's theorem gives a full critical subposet, and Samoilenko–Yusenko exhibit the Schurian families on the five critical posets. To extend to other positions one can assign the sum of subspaces at all smaller retained positions; preservation of these sums adds no morphism conditions. On an infinite subfamily the finitely many possible added dimensions are constant. The critical ambient dimensions are 2,3,4,6,5, respectively. Thus detection from the poset already uses at most six copies of Cⱼ as generator. [Samoilenko–Yusenko, arXiv:1103.1085v2, source lines 125–149 and 265–356](https://arxiv.org/abs/1103.1085v2), [Futorny–Iusenko, arXiv:1707.00396v2, source lines 1281–1290](https://arxiv.org/abs/1707.00396v2).

If Rⱼ is thin, meaning that each simple vertex occurs at most once, the functor describes **all** modules generated on e with e-restriction a sum of Lⱼ. Such a module is the quotient of Cⱼ⊗V by a submodule in Rⱼ⊗V, by the adjunction. At each position its kernel is necessarily vₚ⊗Xₚ. The order relations needed for invariance are exactly the reachabilities by nonzero action coefficients: in the thin case an invariant subset of positions is exactly a submodule of Rⱼ. Thus the subspaces form the required opposite-poset representation. In particular in E-finite type this entire category has only finitely many indecomposables. For a single generating vertex j with eⱼAeⱼ=ℂ the restriction on eM is automatic. For Schurian algebras this bounds all bricks with top supported at one vertex, and dually those with socle supported at one vertex.

Repeated labels can prevent essential surjectivity. For the arrow from a source into ℂ[x]/(x⁴), C at the source has uniserial radical with four copies of the sink simple. Its join-irreducible poset is a chain, whereas there is an infinite fixed-vector family of bricks generated at the source. Submodules of a direct sum of these radicals can mix different positions at the same vertex. [The length-four example](2026-11-27-151309-orthogonal-extensions-at-a-truncated-polynomial-vertex.md).

## Canonical implications

The Dynkin restriction tests arbitrary submodules in the radicals of modules induced from corner simples, and bounds first syzygy multiplicities of every module generated on that corner. The submodule lattice supplies an ordinary fully faithful poset category, including with repeated labels. Thinness identifies an entire category of corner-generated modules for which E-finiteness already forces representation-finiteness.
