# Finite-dimensional summands and the split quotient with continuous coefficients

Date: 2026-12-22T07:26:29+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Fix a finite-dimensional algebra A over a field k. Let R be
the rank completion of dyadic matrices, 𝒞 the category of
A–R bimodules finite projective on the right, and 𝒬 its
quotient by the radical. Use the [Fitting theorem](2026-12-22-071607-fitting-decomposition-and-the-radical-for-modules-finite-in-rank.md).
Thus 𝒬 is split abelian, has the same object dimensions,
isomorphisms lift and the dimension δ of the image of a
map is the largest size of an isomorphism block upstairs.

For a finite indecomposable M, write

    D_M = End_A(M)/rad,      d_M = dimₖ D_M,       M_R = M⊗ₖR,
    m_M(X) = (dim_R s_M(X))/d_M,

where s_M is the [simple coherent test](2026-12-22-072519-the-additive-rank-of-maps-between-independent-modules-counts-finite-summands.md)
and |M| denotes its ordinary k-dimension in formulas involving
M. As usual dim_R is used on 𝒞 itself.

## The decomposition

The category 𝒬 is a product of two full subcategories.

* One is given by modules with **no nonzero ordinary
  finite-dimensional summand**.
* The other is given by

      Σ_M |M| m_M(X) = dim_R X.                                (1)

  It is the category of families P_M of finite projective right modules
  over D_M⊗ₖR satisfying

      Σ_M |M| dim_{D_M⊗R} P_M < ∞.

  Its equivalence is given by P_M=s_M(X), and normalized
  dimension there is m_M(X). In particular the multiplicities
  determine these objects up to **actual** isomorphism in 𝒞.

Every object splits accordingly in 𝒞, uniquely up to isomorphism.
At most countably many m_M are positive. A bimodule map in the
radical always vanishes on every s_M.

For **distinct independent embeddings** i,j of the
[bounded word theorem](2026-12-22-071945-many-independent-embeddings-of-a-single-completed-matrix-algebra.md) and any X,Y∈𝒞, one has

    Hom_𝒬(X^i,Y^j)
       ≅ ∏_M Hom_{D_M⊗R}(s_M(X^i),s_M(Y^j)).               (2)

In particular the maximum dimension of a common summand there
or in 𝒞 is

    Σ_M |M| min{ m_M(X), m_M(Y) }.

In (2), δ(f) for any f equals the [additive rank](2026-12-22-072519-the-additive-rank-of-maps-between-independent-modules-counts-finite-summands.md)
ρ(H_A). Thus the common part between independent copies can
be read entirely from finite-dimensional summands, even for
algebras of wild type. Nothing here assumes E-finiteness.

## The finite tests on the radical

We use the following coefficient fact. For any finite-dimensional
division k-algebra D, the algebra D⊗R is the rank completion
of the dyadic matrices over D. Indeed the finite-dimensional
basis expansion gives equivalent rank metrics. In the regular
representation of a matrix over D its k-rank is dimₖ D
times its division ring rank. Each coefficient matrix is a
compression of this representation, and the sum of coefficient
ranks bounds the division ring rank. The ordinary regularity,
dimension and comparison proofs for R therefore apply over
D, using linear algebra over that division ring. In particular
the quotient End_𝒞(M_R)→D_M⊗R has kernel the radical,
since its kernel is nilpotent and its target regular.

Suppose s_M(f)≠0, f:X→Y. There is an ordinary map a:M→X
such that fa is a split monomorphism by the test for s_M.
It corresponds to a bimodule map a′:M_R→X. An ordinary
retraction b:Y→M of fa can be written as a finite sum

    b = Σ (1_M⊗φ_i) b_i,        b_i:Y→M_R in 𝒞, φ_i:R→k linear.

Indeed use the right module DM⊗_A Y, with D here denoting
k-duality. It is finite projective over R, by presenting the
finite right A-module DM and using regularity. Its k-dual
gives all ordinary b, and its R-dual gives the b_i. Use a
split embedding into a finite free R-module to obtain the
formula. If all b_i f a′ vanished modulo rad End_𝒞(M_R),
evaluating at M⊗1 and applying the φ_i would put 1_M in
rad End_A(M), impossible. Thus f is not radical.

## Removing the finite summands

The tests s_M now descend to 𝒬. They take values in the
indicated projectives since their underlying right R-modules
are finite projective. Indeed take a finite free cover over
D_M⊗R. Its kernel is finitely generated over R by splitting
there, and therefore finitely generated over the larger ring.
Use regularity. On the additive category of summands of finite
sums of M_R in 𝒬, s_M is an equivalence with the stated
finite projectives. It gives the right regular module on M_R
and the full ring of endomorphisms by the radical computation
and the action on the values by postcomposition. Pass to matrices and use
lifting and splitting of idempotents. The other simple tests
are zero there. Objects from different M have zero maps in
𝒬, since composites of the ordinary maps lie in the radical,
and tensoring preserves that ideal. On the block for M,
dimensions scale by |M| as claimed, by the same regular
representation calculation on the division ring. More
explicitly, an idempotent over the quotient ring can be
calculated on the filtration of M by powers of rad End_A(M).
The successive factors are D_M-spaces, of total dimension
|M|/d_M. The idempotent on each factor has R-dimension
equal to its normalized division ring rank times d_M per
basis vector. Add the dimensions. This calculation uses no
coefficient field lift inside End_A(M).

If s_M(X) is nonzero, the preceding retraction argument for
the identity shows there is a nonzero map M_R→X in 𝒬.
Its image splits on both objects. Successively split off
summands belonging to a single finite block at a time, of
at least half the supremal remaining size available from
any such block. As in the Fitting theorem, lift the
decompositions and sum the orthogonal projections in rank.
The remaining complement can have no nonzero finite test,
or there would have been a uniform positive lower bound
at every step. This gives a decomposition of X.

Each s_M is continuous for rank on maps, with a fixed
Lipschitz bound depending on the test. Indeed it is a
subquotient of H_M which is a subfunctor of a fixed finite
sum of H_A. Thus all multiplicities are accounted for by
the countably many summands just taken. Their total size is
the left side of (1). This also proves the upper bound by
dim_R X and characterizes objects of equality.

Every summable family can be realized. For the individual
finite blocks use the equivalences above. Fit the underlying
projectives by dimension comparison into mutually disjoint
diagonal intervals in a finite free right R-module. Their
projections sum in rank, and so do the corresponding action
matrices for every element of A. The limiting equations give
an action on the image of the sum projection. Maps between
such families likewise sum by rank convergence, using the
smaller of source and target dimensions for each block.
In 𝒬 any object with all finite tests zero has no maps to
or from any one finite block. Indeed a nonzero image would
split off both. This persists for the summable families by
composing with finite partial projections, whose complementary
ranks tend to zero. The same approximation shows that maps
between the families are determined by their individual
entries. This proves the product assertion, including fullness
and uniqueness. Equal projective dimensions give actual
isomorphisms by comparison and lifting.

## Independent copies

Coefficient embeddings preserve all the m_M by computation on
presentations of the tests. Between independent copies of
the first part the [additive rank theorem](2026-12-22-072519-the-additive-rank-of-maps-between-independent-modules-counts-finite-summands.md)
makes every map radical. Hence (2) follows from the product
decomposition. By comparison on each finite block the maximum
common multiplicity there is the smaller one. Summing gives
the displayed maximum, attained by the family construction.
For maps, the same dimension calculation gives

    δ(f) = Σ_M (|M|/d_M) rk_R s_M(f).

Since χ_M(H_A)=|M|/d_M, this is ρ(H_A).

For example, the independent copies of X are isomorphic to
one another on **every** pair of distinct sets of coefficients
in the constructed family precisely when (1) holds, and in
fact one pair suffices. If it has no ordinary finite-dimensional
summands then all its different copies are mutually orthogonal
in 𝒬.
