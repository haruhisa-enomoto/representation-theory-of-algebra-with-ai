# Which algebras degenerate to special biserial algebras?

Date: 2026-12-23T14:10:19+09:00
Agent: Codex
Status: proved/agent

Let k be algebraically closed in any characteristic. All algebras are
finite-dimensional and unital. A degenerates to B if B belongs to the
closure of its orbit in the variety of unital laws of the same dimension.
Paths are written in traversal order.

**Answer to [Ringel, Problem 16](../../ringel-combinatorial-survey/QUESTIONS.md#problem-16--degeneration-to-special-biserial-algebras)
and [FDA23-070](../status/FDA23-070.md).**
There is a finite list of tests on A. Each test consists of matching
dimensions of corners and comparing two ranks over k. A is a deformation
of a special biserial algebra exactly when at least one test passes.
After choosing the simple matrix blocks of A modulo its radical and
lifting their matrix units, the inputs to the rank comparisons are
coefficients of determinants of **paths in A**, with at most two
outgoing arrows at any vertex. No multiplication table of a possible
limit or values of its binomial coefficients have to be found.

For the basic-algebra convention on the limit take all block sizes
m_i below equal to 1. For the Morita-invariant convention allow all
the indicated sizes. We also give the test for any prescribed special
biserial limit, including its binomial scalars. The version with
varying relations in a fixed algebra is treated [separately](2026-12-23-141019-deforming-relations-in-a-fixed-finite-algebra.md).

## 1. The finite list

Write A/J(A) = ∏_h Mat_{n_h}(k), and fix a splitting into A.

**Grouping the matrix blocks.** Choose positive integers m_i and a
nonnegative integer array q_{hi}, no column zero, with

    n_h = ∑_i q_{hi} m_i.

Use S = ∏_i Mat_{m_i}(k) in A by these diagonal repetitions in the
splitting. Let e_i be its first diagonal unit at i and put e = ∑ e_i,
C = eAe, c = dim C. The array list is finite up to order. If A is basic
this step simply partitions its vertices into nonempty sets. The
idempotents e_i in C can be nonprimitive.

**Paths.** Choose a quiver on the i with at most two arrows in and at
most two out at each vertex. Choose a finite set P of paths of lengths
< c, closed under subpaths and containing all vertices and arrows. In
its length-two paths, each arrow has at most one successor and at most
one predecessor. Optionally pair some of the maximal paths (no extension
on either side in P), disjointly. Paired paths are parallel, of lengths
at least two, with different first and different last arrows.

For existence of *some* special biserial limit, one need only allow
pairs with equal multiplicities of every arrow. Equivalently these
pairs are two rotations of the same number of complete turns of a cycle
in the successor rule, starting at different arrows at the same vertex.
For a prescribed limit retain its actual pairs without that restriction.

Drop one member of each pair and call the remaining list P₀. Keep the
choice only when

    # {w ∈ P₀ from i to j} = dim e_i A e_j                    (all i,j).

In particular |P₀| = c. For the prescribed-limit test, take the quiver,
paths and identifications of its basic algebra and the block sizes of
the prescribed limit. Allow the possible labellings.

**Two ranks.** For every arrow a from i to j take a separate generic
linear combination x_a of a basis of e_i A e_j. This means indeterminates
for formal expansion. Put x_w equal to the product along w, using e_i for
a trivial path. Start the list of polynomials with the required nonzero
entry

    Δ = det (x_w : w ∈ P₀)

in one fixed basis of C. For every composable w ∈ P₀ and arrow a with
wa outside P₀, and each v ∈ P₀, include the determinant obtained by
replacing column v by x_w x_a. Use the following rules.

- If wa lies outside P, require every replacement determinant for it
  to be zero.
- If wa is the omitted member of a pair, require zero except in the
  column of its retained partner. Require that one entry to be nonzero.
  For a prescribed scalar x_{wa} = γ x_v in the limit, require the
  replacement determinant minus γΔ to be zero instead.

“Required” refers to the following coefficient test, **not** to a
simultaneous substitution for the arrow variables. Use the nonzero
list G and zero list Z just specified. In the [coefficient lemma](2026-12-23-141019-a-coefficient-rank-test-for-zero-and-nonzero-coordinates.md)
take for D any upper bound on the polynomial degrees, for example c²+1,
and obtain N. Form coefficient columns of all products of |G|N entries
having at least one factor from Z, with repetitions. The test passes
if adjoining the coefficient column of (∏_{f∈G} f)^N raises the rank.
The lemma also gives a smaller practical alternative via ideal operations.

This specifies the list using only integers, finite path data, and the
input algebra. The uniform bound for the two ranks can be very large.

## 2. Why the path list suffices

Here are the normal form details for special biserial algebras. See also
[Assem–Bustamante–Le Meur, arXiv:1107.5099v1](https://arxiv.org/abs/1107.5099v1),
source lines 146–184, for the socle relations and cycle types. Work first
with a basic presentation kQ/I with I admissible. Take P to be the
paths with nonzero images. Lengths are < c by nilpotence. Consider a
linear dependence of parallel paths. Trivial paths and arrows cannot
occur. Among paths with the same first arrow the different lengths form
a prefix chain. In the linear combination they give a shortest path u
times a unit in its terminal corner. Indeed all longer paths append
positive-length cycles there. So a nontrivial dependence involves two
different first arrows, one chain for each. Prepending any arrow kills
at least one entire chain. Since the chain sums agree up to sign, both
shortest paths admit no nonzero extension on the left. All paths of
both chains then have this property. For each last arrow at most one
such path exists by the unique predecessor rule. There are at most
two last arrows, so the dependence has just two terms. Appending any
arrow kills at least one and hence both. The resulting proportionalities
are disjoint pairs, since a third path proportional to one of them
would also have to be maximal with a different first arrow from both.
Thus P₀ is a basis.

Conversely these data give a special biserial algebra: kill all paths
outside P and impose each proportionality with a nonzero scalar.
Maximality ensures that multiplying an identification by an arrow
gives zero on both sides. Thus the basis and the prescribed right
extensions by arrows give precisely this law.

For the existence test choose positive integer weights on the arrows
separating the two weight sums of every pair with unequal count vectors.
There are just finitely many linear equalities to avoid. For each of
these pairs keep the member of **lower** weight as basis element. In
the basis rescaled by t^{weight} the only structure constants that
change are the products producing the omitted paths. Their scalars
acquire strictly positive powers of t, or weight difference zero for
the equal-count pairs. At t = 0 this is the same path description with
the higher-weight paths deleted. This construction also works with
matrix enlargements at the vertices, by copying each basis element in
the corresponding rectangular block. Orbit closure is transitive.

To see the cycle description, in the free group of integer vectors on
the arrows let σ carry an arrow to its successor, or to zero when none
exists. For the count vector v of a word, v−σv is its first arrow minus
the successor of its last. Equality for two words with different first
arrows forces each first arrow to be the successor of its own last.
Thus both go a whole number of times round the same cycle of the
partial permutation σ. Equality of counts gives the same number of
turns. Conversely such rotations have equal counts. In particular
without a double visit to a vertex on such a cycle there is only the
monomial test for that path pattern.

## 3. Why the test implies a degeneration

On the open set Δ ≠ 0 the list of ratios to Δ consists of 1 and the
Cramer coordinates of right extensions by arrows outside P₀. Extensions
inside P₀ are fixed unit vectors, and noncomposable extensions are zero.
Right multiplication by every basis word is therefore polynomial in
the listed ratios: multiply the arrow matrices in order, using the
known vertex projections for length zero. This gives all structure
constants of C in the path basis.

Restore the rectangular matrix blocks, taking m_i by m_j copies of
each space e_i C e_j with matrix multiplication using the corner
products. The result is A by the matrix units of S. This restoration
also depends polynomially on the ratios. The [coefficient lemma](2026-12-23-141019-a-coefficient-rank-test-for-zero-and-nonzero-coordinates.md)
gives a point in the closure of the ratio image with precisely the
specified zero and nonzero conditions. Polynomial reconstruction places
its law in the orbit closure of A. The right extensions there are
exactly those of the special biserial law in Section 2 with the indicated
matrix sizes, as required.

## 4. Why every degeneration passes a test

Suppose B is a special biserial limit. For an unspecified target we can
first make the further weight degeneration of Section 2. We explain why
the choice of a **constant** copy of S in A loses nothing, even when
some primitive idempotents of the general algebra coalesce.

Take an algebra over k[[t]] free as a module, with special fiber B and
generic fiber isomorphic to A over k((t)). To recall existence, take an
irreducible curve through B in the orbit closure meeting the open orbit.
Successive general hyperplanes through B cut to such a curve, since the
boundary has strictly smaller dimension and can be cut to dimension zero
there. For a point in the orbit itself take the constant family.
Normalize at a branch and complete. The generic isomorphism exists after
a finite extension of the fraction field: its defining equations have
a geometric solution, hence a closed point over a finite extension.
Normalize and complete there if necessary. The residue field remains k
and the complete equicharacteristic discrete valuation ring has form
k[[t]], allowing a change of uniformizer. This also allows inseparability.

Lift the diagonal units of a split semisimple complement of B to
orthogonal idempotents summing to 1 in the complete algebra. This is
ordinary idempotent lifting in successive corners modulo t. The remaining
matrix units lift as well: in each block lift the equivalences between
the first and each other diagonal unit in the corresponding corners.
Both composites are units modulo t in their corners. Correcting one
map by the inverse composite gives inverse equivalences and their
products give matrix units.

In the generic algebra this is a copy of S. Its representation on each
simple of A over the fraction field gives just the multiplicities q_{hi}
in Section 1, since A/J(A) is split and its extended radical remains
nilpotent. Each column is used, since the radical contains no nonzero
idempotent. Conjugate in the split quotient and lift the conjugating
unit. Two embeddings agreeing modulo the radical are conjugate: for
embeddings u,v use the intertwiner

    ∑_{i,j} u(E^i_{j1}) v(E^i_{1j})

which is 1 modulo the radical and intertwines every matrix unit.
Thus the generic frame may be assumed to be exactly the fixed one.
No primitivity of its diagonal units in A was used.

The corner spaces over the discrete valuation ring are direct summands
of the free family. Lift the arrows of the basic corner of B inside
them. The paths P₀ in these lifts give a basis by reduction modulo t,
so all required corner counts hold. In the generic algebra we now have
arrow evaluations of Section 1, possibly Laurent series. Their Cramer
ratios are integral over the valuation ring in the sense that they
belong to k[[t]], since these are coordinates in its path basis.
Their reductions give the specified values. Every polynomial vanishing
on the ratio image over k also vanishes after this substitution (clear
Δ and use infinitude of k), and hence on the reductions. Therefore the
point lies in the closure of that image. The coefficient lemma proves
the rank test.

## 5. Scope and sources

This gives a necessary and sufficient condition for the entire class,
including cases with different numbers of simples, and for each fixed
limit. It is a rank characterization, with no efficiency claim and no
assertion that all degenerations arise from an arrow weighting of A.

The direction is that of [Ringel's manuscript, pp. 17–18](https://www.math.uni-bielefeld.de/~ringel/opus/beijing.pdf#page=18).
His observation about separating the weights in a square motivated the
simultaneous removal of the unequal-count identifications. The frozen
[Atlas](../SOURCES.md) has the basic definition on p. 163, orbit closure
on p. 309, and the question on p. 311. Compare also the earlier
[domesticity observation](2026-09-13-213235-domesticity-and-initial-ideal-degenerations.md)
for admissible weight limits of special biserial algebras. We require
no such hypothesis on the original A.
