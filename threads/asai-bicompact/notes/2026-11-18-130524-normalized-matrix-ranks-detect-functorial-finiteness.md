# Normalized matrix ranks detect functorial finiteness over every field

Date: 2026-11-18T13:05:24+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k. Fix finite right modules M,N with Hom_A(M,N)=0 and let L=D_k N. A common orthogonal is a nonzero right module W with Hom_A(M,W)=0=Hom_A(W,N). Allow arbitrary dimension unless finite dimension is specified.

**Theorem.** The following are equivalent.

1. A common orthogonal exists.
2. There is a normalized Sylvester matrix rank on A for which the presentation defects of M on the right and L on the left both vanish.
3. There is a unital k-algebra homomorphism from A to a rank ultraproduct B of full matrix rings over finite fields such that M⊗_A B=0=B⊗_A L.

The sizes of the matrix rings in (3) may tend to infinity along the ultrafilter. B is simple, von Neumann regular and stably finite, and carries a faithful normalized matrix rank. For a bicompact pair, each of (1)–(3) detects failure of functorial finiteness. For a functorially finite pair, the sum of the two defects has a strictly positive lower bound over **all** normalized Sylvester ranks on A. The bound below uses a single two-term silting certificate.

## Finite fibres and the ring of matrices

Suppose first that the pair is bicompact and fails functorial finiteness. There are finite nonzero modules U,V of the same class in K₀(mod A) with Hom(U,N)=0=Hom(M,V). This is numerical disjointness for functorially finite pairs and its converse, applied over k. Choose composition series of U,V and identify their factors in matching isomorphism classes. Spread a basis of A and its multiplication table, all four modules, the two filtrations and their identified factors over a finitely generated integral subring S⊂k. Bases adapted to the filtrations preserve their exactness. After inverting nonzero minors the three Hom vanishings, including Hom(M,N)=0, hold in all fibres. The filtrations give equal nonzero ordinary classes in each fibre, regardless of whether their factors stay simple. Spread finite free presentations of M and L at the same time, preserving their exactness at the last two terms by keeping the ordinary vector-space ranks. [Asai, Theorem 4.3](https://arxiv.org/abs/2604.04505v2) [Finite-fibre specialization](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion)

At every closed point over any finitely generated integral subring extension of S inside k the residue field is finite. Over it, absence of a finite common orthogonal would give a bicompact pair by the Hom criterion, then a functorially finite pair by finite-field Asai. The specialized U,V contradict numerical disjointness. Choose a finite common orthogonal at every such point. A choice of minimum dimension is a brick, since the nonzero image of any endomorphism is again a common orthogonal. [Common-orthogonal criterion](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md#2-the-criterion) [Finite-field Asai](../CLAIMS.md#3-asais-conjecture-holds-over-fields-algebraic-over-finite-fields-and-for-scalar-extensions-of-their-algebras) [Finite residue fields](https://stacks.math.columbia.edu/tag/00GB)

For every integer b≥1 we may localize S at one more element so that there are no geometric witnesses of dimension at most b at any point of this open. For each dimension the image of the common-orthogonal locus in the representation scheme is constructible. It omits the generic point. Indeed, a geometric generic witness extends to the algebraic closure of k. Its finitely many coordinates are then defined over a finite extension of k, and restriction gives a finite witness over k. For this last implication incoming Hom uses extension–restriction adjunction. Outgoing Hom uses coinduction, which is isomorphic to scalar extension for a finite field extension, including an inseparable one. Equivalently one can use vanishing of W⊗_A L for the outgoing test. Constructibility gives the required open for the finitely many dimensions. [Chevalley's theorem](https://stacks.math.columbia.edu/tag/054K)

Index the closed points used as follows. For a finite subset F of k and an integer b, adjoin F to S, invert the element giving the open for b, and choose a closed point i of this ring. Write k_i for its residue field. Choose a finite common orthogonal W_i there and put n_i=dim W_i>b. Take an ultrafilter ω containing every cone of indices above any (F,b), ordered by inclusion and increasing b. The residue of any scalar a∈k is defined on the cone F∋a. Arbitrary values outside the cone give a well-defined element of the ultraproduct of the fields. Finite sums and products are respected, and nonzero scalars have inverses there. Consequently **the whole field k** embeds centrally in the ring
```
B = (∏ᵢ Mat_{nᵢ}(kᵢ)) / { (Xᵢ) | lim_ω rank(Xᵢ)/nᵢ = 0 }.
```
The actions on W_i give homomorphisms from the specialized algebra to End_{k_i}(W_i)ᵒᵖ, identified with the full matrix rings by transpose in chosen bases. The structure constants of A then give the asserted unital map A→B. For every i, M_i⊗B_i and B_i⊗L_i vanish, where B_i=End_{k_i}(W_i)ᵒᵖ. This follows from the two Hom vanishings, by tensoring with the full endomorphism ring as in the common-orthogonal criterion. In the free presentations extended to B_i the resulting surjections onto free terms split. Choose the two splittings at each i. In the product, and hence in B, their matrix identities still hold. This gives precisely the two tensor vanishings in (3).

If a finite orthogonal W already exists over k, spread it and keep the two Hom vanishings by inverting nonzero minors. On each fibre take enough copies to have dimension greater than b. The same construction gives (3). These two cases exhaust (1) by the common-orthogonal criterion.

For a rectangular matrix over B define its rank by taking the ultralimit of the ordinary ranks of block representatives divided by n_i. Replacing any finitely many entries by rank-zero sequences leaves the limit unchanged. Ordinary matrix rank gives the Sylvester axioms, with rank(1)=1. The rank is faithful by the definition of the ideal. Coordinatewise inner inverses give regularity. If an element has rank δ>0, on an ω-large set its ordinary rank is at least δn_i/2. Partition each identity matrix there into at most ⌈2/δ⌉ diagonal blocks of that rank or less. Each block factors through the given matrix. Thus every nonzero element generates the unit ideal. For equal-size square matrices C,D over any field, I−CD and I−DC have equal rank, since D and C induce inverse maps on their kernels. This holds also on every fixed amplification and proves stable finiteness in the quotient. Diagonal projections of sizes ⌊t n_i⌋ have rank t for every 0≤t≤1.

The matrices splitting the two tensor extensions in (3) give zero presentation defects for the pulled-back rank on A. The nonzero regular right module of B is also a common orthogonal by adjunction.

## Arbitrary Sylvester ranks and the silting estimate

A normalized Sylvester matrix rank ρ assigns nonnegative real numbers to rectangular matrices over A. It sends 0 to 0 and 1 to 1, is submultiplicative in the sense ρ(XY)≤min(ρ(X),ρ(Y)), is additive on diagonal blocks, and bounds the rank of a block upper triangular matrix below by the sum of the diagonal ranks. It defines ranks on maps between finite projectives by adjoining zero on complementary summands of free modules. Write ρ(P) for the rank of the identity of P. A right module with a finite presentation P₁→P₀→X→0 has defect
```
dᵣ(X) = ρ(P₀) − ρ(P₁→P₀).
```
For a left module use row vectors acting on the left of the matrix to obtain dₗ. Thus a right projective map f and its left projective dual f*=Hom_A(f,A) have the same matrix rank, and ρ(P*)=ρ(P).

Here are the presentation facts needed for the estimate. For a presentation by free modules, adding redundant relations leaves the matrix rank fixed by factorization in both directions. Adjoining a generator with a defining relation adds an identity block after elementary operations. These moves compare two free presentations by adjoining both lists of generators and relations, so the defect is independent of the presentation. Adding complementary projectives gives the stated projective formula. Adding relations shows that defect decreases under quotients. For an extension of X by Z, take free generators of Z and lifts of generators of X. Lift the relations of X using the generators of Z. The resulting presentation is block upper triangular with the two individual relation matrices on its diagonal. Thus defect is subadditive on extensions. The arguments with row vectors give the left-hand statements.

If X∈T(M)=Filt(Fac M), each filtration factor H is generated by at most dim_k H images of M. The quotient and extension inequalities give dᵣ(X)≤(dim_k X)dᵣ(M). Likewise Y∈F(N) implies dₗ(D_kY)≤(dim_k Y)dₗ(L).

Suppose now that (T(M),F(N)) is a functorially finite torsion pair. Take a basic two-term silting complex inducing it, with summand differentials f_j:P₁ⱼ→P₀ⱼ. Put C_j=coker f_j and K_j=ker νf_j, where ν is the Nakayama functor. Then C_j∈T(M), K_j∈F(N) and D_kK_j=coker f_j*. The differences g_j=[P₀ⱼ]−[P₁ⱼ] form an integral basis of K₀(proj A). These statements include shifted projective summands and arbitrary ground fields. [Two-term silting and its two finite halves](https://arxiv.org/abs/2604.04505v2) [Projective presentation and the Nakayama kernel](2026-11-11-112939-presentation-weights-and-ordered-controller-classes.md)

Write [A]=Σ_j z_j g_j. The additive projective rank evaluates g_j as dᵣ(C_j)−dₗ(D_kK_j). Consequently
```
1 ≤ Σⱼ |zⱼ| ( dim_k Cⱼ · dᵣ(M) + dim_k Kⱼ · dₗ(L) ).
```
This gives a strictly positive bound for dᵣ(M)+dₗ(L), uniform over all normalized ranks. In particular (2) excludes a functorially finite pair. Since the tests have zero cross-Hom, absence of all arbitrary-dimensional orthogonals would give exactly such a pair. This proves (2)⇒(1) and the theorem.

If A has minimum dimension among counterexamples over k, its map to B is injective. Otherwise the common orthogonal given by B is supported on a proper quotient. The induced tests on this quotient give another bicompact failure by the quotient Hom adjunctions. Moreover a faithful normalized rank is bounded below by a positive constant on the nonzero elements of every fixed finite-dimensional k-subspace. Indeed the spans of the elements of rank less than ε stabilize for ε decreasing to zero. Any vector in the stable span is a sum of at most the dimension of the space many scalar multiples of such elements for arbitrarily small ε, and has rank zero by subadditivity. Faithfulness makes the stable span zero. [Faithfulness in a least counterexample](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md#3-a-least-counterexample)

For the every-field conjecture the outstanding implication is that, under zero cross-Hom, simultaneous zero defects force an ordinary finite-dimensional common orthogonal over k. The ultraproduct uses possibly varying residue fields and unbounded matrix sizes.
