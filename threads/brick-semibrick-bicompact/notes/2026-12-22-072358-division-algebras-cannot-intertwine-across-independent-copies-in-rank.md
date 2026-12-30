# Division algebras cannot intertwine across independent copies in rank

Date: 2026-12-22T07:23:58+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the dyadic completion R over a field k and the family of
embeddings ι_i from the [bounded word construction](2026-12-22-071945-many-independent-embeddings-of-a-single-completed-matrix-algebra.md).
For countable k one may take the copies on almost disjoint
infinite sets of positions. No topology on k itself is used.

**Theorem.** Let D be any k-division algebra acting on two
finite projective right R-modules by R-linear maps. Place
these actions on two different copies. If there is a nonzero
R-linear intertwiner then D is finite-dimensional over k.

The key point is a bound independent of the size of the
matrices on a tail of the tensor product. The argument also
works for an infinite algebraic division algebra.

## A finite estimate

Let L=k^l, W=k^q and consider a k-linear space V of operators
on L⊗W. Suppose

    rk [a,1⊗g] ≤ r       for all a∈V and all g∈GL(W),           (1)
    rk a > 4r            for 0≠a∈V,

using ordinary matrix ranks and additive commutators. For k
finite require the first test also after amplifying W by
any power of two, scaling r by that power and allowing all
units on the amplified W. Then dimₖ V≤l².

Fix a and write U=graph(a)⊆(L⊕L)⊗W. Over an infinite field
choose g giving the maximum rank r₀ of

    U → ((L⊕L)⊗W)/U,       v ↦ (1⊗g)v mod U.

This is the rank of the commutator, bounded by r. Let K be
its kernel. For every endomorphism h of W we have

    (1⊗h) K ⊆ U + (1⊗g)U.

Indeed take the linear term of a bordered maximal minor at
g in direction h. Thus for the space B⊆L⊕L spanned by the
slices of K on W,

    K ⊆ B⊗W ⊆ U + (1⊗g)U.

The distance dim(U+Z)−dim(U∩Z) between U and Z=B⊗W is
at most 2r₀. More precisely both individual losses are
at most r₀. A subspace of B projecting isomorphically to
its first projection is the graph of a map there. Extend
the map arbitrarily to b:L→L. On the projection of U∩Z
the difference a−b⊗1 takes values in
(B∩(0⊕L))⊗W. Consequently

    rk(a−b⊗1) ≤ (dim U−dim(U∩Z)) + dim(B∩(0⊕L)) q ≤ 2r₀.

For infinite k take a to be a linear combination of a basis
of V with independent indeterminates as coefficients. A
constant g can be chosen at the joint generic maximum, by
infinitude of k. All the spaces and the choice of b above
can be computed by Gaussian elimination over the rational
function field. We get b(a) rational with rank error ≤2r.
On a nonempty open set the error has constant rank ≤2r.
At a k-point of this set the derivative of the error in
every direction c has rank ≤4r, by the same bordered minor
calculation (the kernel maps into the image). In particular
if the derivative of b in direction c is zero then rk c≤4r.
For the hypothesis rk c>4r off zero, the derivative of b
is therefore injective from V to End(L).

For finite k the maximum calculation with fixed a can be
made over the algebraic closure. Its rank is still bounded
by r. Indeed the nonzero minor is realized over a field of
degree a power of two for sufficiently large degree, so use
restriction of scalars in the amplified test. The minimum of

    dim U + dim(B⊗W) − 2 dim(U∩(B⊗W))

over subspaces B of (L⊕L) over the algebraic closure is at
most 2r. The minimizers are closed under sums by submodularity,
so the largest minimizer is unique and defined over k by
Frobenius invariance (use a reduced echelon matrix). For
this B, choose b over k as above. The vertical contribution
is bounded by dim(B⊗W)−dim(U∩(B⊗W)), since U is a graph.
Thus the rank error is at most 2r. Distinct elements of V
must give distinct b for the hypothesis rk a>4r off zero.
Counting gives dimₖ V≤l² in this case too.

## Applying the estimate

Let T be a nonzero intertwiner, extended by zero in free
coordinates, with a=rk T>0 in normalized rank. Write x_d,y_d
for the two matrices for d∈D, extended by zero using the
presenting idempotents. Their products and the equations

    y_d T = T x_d

hold in these coordinates. Put H=im T. Every nonzero d acts
invertibly on H, with inverse y_{d⁻¹} there.

Work in the coordinates of the target copy and approximate
T within ε>0 by T₀ using the first N triples, with the
exceptional triples for the two embeddings included. In
the almost disjoint construction instead take the first N
positions including the intersection. On the remaining
target positions every finite unit g is a product of at most
C units on the tail each commuting with all the x_d or with
all the y_d, by the bounded word theorem. For almost disjoint
sets this holds with C=1. Put H₀=im T₀ and let p₀ project
onto H₀ in the finite coordinates. The two images H,H₀
intersect in codimension ≤ε on each side. On H₀ set

    A_d = p₀ y_d |_{H₀}.

For d≠0 we have rk A_d ≥ a−3ε, by restriction to the
intersection and projection from H. For any of the letters h
commuting with the y_d the commutator on H₀ is zero. For
a letter h commuting with the x_d compute

    [y_d,h]T = y_d(hT−Th) − (hT−Th)x_d.

Since h commutes with the rectangular finite matrix T₀
using the same tail action on both sides, this has rank
at most 4ε. Replacing T by T₀ costs at most ε. As h
commutes with p₀ this bounds the commutator on H₀ by 5ε.
Consequently

    rk [A_d,g] ≤ 5Cε

uniformly in d and the finite target tail unit g.

Let b be the matrix size of the initial positions and l
the ordinary rank of T₀ there. H₀ therefore has normalized
dimension l/b. Each A_d is computed on these l coordinates
and the target tail alone. Take any m independent elements
of D over k and approximate their A-matrices simultaneously
by finite matrices, with sum of rank errors below ε. This
is possible using only the initial and target tail positions.
For every k-linear combination the error is still below ε.
Nontrivial combinations have rank at least a−4ε, and all
commutator ranks after any further amplification on the
target tail are at most (5C+2)ε. Here and above the
intertwining estimate for h uses the original tensor
coordinates on the tail in the construction by triples,
after the common change to the target basis.

Take ε from the outset so that a−4ε>4(5C+2)ε. At a finite
stage with q tail coordinates, the matrices now satisfy
the finite estimate with r=(5C+2)ε b q, as required.
Thus m≤l². The integer l was fixed
before choosing m, proving the theorem.
