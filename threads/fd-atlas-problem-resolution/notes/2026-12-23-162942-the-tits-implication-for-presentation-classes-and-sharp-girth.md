# The Tits implication for classes of triangular algebras and a sharp girth bound

Date: 2026-12-23T16:29:42+09:00
Agent: Codex
Evidence: proved/agent. Answers the class question [FDA23-025](../status/FDA23-025.md).

Work over an algebraically closed field k. Let Q be any finite acyclic
quiver, with parallel arrows allowed, R the arrow ideal of kQ, I⊆R²,
A=kQ/I and J=rad A. Use
`q_A = Σ xᵢ² − Σ_{arrows i→j} xᵢxⱼ + Σ rᵢⱼ xᵢxⱼ`,
where rᵢⱼ counts a basis from i to j of I/(RI+IR).
These are intrinsic numbers, the corresponding dimensions of Ext²
between simples by the second step in the minimal resolutions, obtained
by taking the tops of the kernels of the arrow maps. For invariance of
the relation counts and the convention see also [Kasjan–Skowroński](https://arxiv.org/abs/1905.06028v1),
source lines 159–167. All path and graph conditions below refer to
the indicated presentations. We give two answers, a finite classification
of whole classes, and a closed sharp sufficient bound.

## Which quivers and radical layers work for all relations?

Fix Q. Optionally prescribe any of the numbers
`dim eⱼ(Jˡ/Jˡ⁺¹)eᵢ`, impose arbitrary restrictions on this finite
array, require particular paths to vanish, and impose any upward-closed
condition on the array r (entrywise order). Use decidable conditions for
the algorithm. This includes prescribing all Cartan entries, the Loewy
length or an upper bound on it. There is a finite forbidden list test
for whether **every** member satisfies

    q_A weakly nonnegative  ⇒  A tame.

1. Enumerate subpath-closed sets of paths in Q containing the vertices
   and arrows, keeping the requested data. Count the paths in each
   layer and corner. Count minimally omitted paths for r.
2. Discard sets on which q has a negative value on the nonnegative
   orthant. The elementary linear test is in the
   [tree lemma](2026-12-23-162942-tame-monomial-algebras-and-labelled-trees-on-ten-vertices.md).
3. For each remaining set look for an immersed labelled tree of at most
   ten vertices and diameter at most eight with negative Tits value
   as in that lemma. A path in the tree is kept exactly when its
   label sequence is kept.

The class works iff the last search finds nothing. Every failure comes
with a monomial counterexample in the class and the finite labelled
tree certifying wildness. In particular the test on Q alone classifies
all acyclic quivers for which the implication holds **uniformly**,
in any characteristic. For arbitrary families of such inputs apply the
criterion to each input.

To prove completeness, degenerate A as follows. Give arrows positive
integer weights, a large common part plus distinct powers of two, so
that shorter paths weigh less and different paths of the same length
and endpoints have distinct weights (acyclicity). In each corner of I
take a reduced echelon basis, leading with **lowest** weight. The
pivots span a monomial ideal I₀ since they are closed under path
multiplication when defined. This also follows from the limit obtained
by scaling each arrow by t to the power of its weight and each row by
the inverse of its pivot power. Nonpivots give common quotient bases.
All product reductions are polynomial in t and at t=0 give
B=kQ/I₀. This is a degeneration in the variety of algebras, with all
nonzero fibers isomorphic to A. The rank of every space of paths of
length ≥l modulo I equals the number of nonpivots there, since reduction
never shortens a path. Required zero paths stay zero. The corner
dimensions of I remain constant while those of RI+IR can only drop at
zero, as they are ranks of matrices of arrow multiplications on the
displayed bases. Thus r(B)≥r(A) and q_B≥q_A on the nonnegative orthant.
If A was wild, so is B by Geiß,
[On degenerations of tame and wild algebras](https://doi.org/10.1007/BF01193544)
([GEISS95](../SOURCES.md)). This proves completeness. The reverse
direction uses the monomial presentations themselves.

For an individual A, one such degeneration with no witnessing tree
suffices for tameness. A wild degeneration alone does not assert
wildness of A.

## A ninth radical power and minimal wild algebras

In fact if A/J⁹ is monomial then A is tame iff A/J⁹ is tame. Choose
lifts of arrow generators in a monomial presentation of the truncation
and a compatible system of vertex idempotents, giving a presentation of A
(top generators generate since J is nilpotent). Modulo R⁹ the echelon
construction then has the same pivot paths as the prescribed monomial
ideal. Hence B/rad⁹B ≅ A/J⁹. The [tree lemma](2026-12-23-162942-tame-monomial-algebras-and-labelled-trees-on-ten-vertices.md) proves the assertion
by Geiß and inheritance of tameness by quotients.

In particular, in this class any minimal wild A equals its ninth
truncation and is monomial. It satisfies all the small-quotient bounds.
This covers e.g. every Q in which between any ordered pair of vertices
there is at most one directed path of length **between two and eight**.
It does not settle Ringel Problem 2 in general over algebraically closed fields.
Even without the truncation assumption, if q_A has a negative witness
then there is a wild quotient supported on at most ten vertices.
Take the support of a minimal negative restriction by von Höhne's
argument in the lemma. Killing complementary vertices retains the
arrows on the support and cannot increase any r there, since the
images of the original generators suffice.

## Sharp girth theorem

Suppose I is generated by relations involving only paths of lengths
2 through m, m≥2. This includes all algebras of Loewy length at most
m (truncate the generators and include paths of length m). If the
girth of the underlying undirected multigraph is **greater than m+8**,
then weak nonnegativity is equivalent to tameness. Count parallel
edges as a cycle of length two and give a forest infinite girth.
The same conclusion holds with the following more local assumptions
in place of the girth inequality.

* Every immersed branching tree on at most ten vertices embeds in Q
  as a full subquiver on its projected vertices.
* Each path occurring in the specified generating relations whose
  endpoints are in such an image lies in that tree.

Indeed, if A is wild, its degeneration B has a witnessing tree T.
Girth greater than m+8 suffices for both bullets. Identification along
a nonbacktracking tree path, an extra edge, or a distinct path of
length ≤m between two vertices of T gives a cycle of length at most
8, 9 or 8+m, respectively. In the last case take a segment between
successive visits to the tree if necessary. For endpoints on T,
the specified relations are now combinations of paths in T and
so are multiples of individual paths. The trees in the two bullets
can always be restricted to diameter ≤8 since they branch.

For precision about **minimality**, project kQ onto kT by killing the
other vertices and arrows. The remaining minimal relation space for
A on each pair of tree endpoints maps onto the minimal space of
the projected ideal. A relation from I between these endpoints is
generated by the specified generators and their path multiples.
Modulo RI+IR it is spanned by those specified generators lying
in the tree. If a combination of those belongs to the product of
the projected ideal with the arrow ideal on either side (sum of both),
the same expression already works in kQ, as the surviving generators
are pure tree paths. Thus these minimal spaces agree. Each of their
path representatives is a pivot in I₀. On T the monomial ideal I₀
can kill additional paths, but it contains the projected ideal and
in fact equals it there. To see equality, project any echelon row
with pivot in T to T. Parallel paths inside T are unique, so its pivot
must belong to the projected ideal. Hence q_A restricted to T is
the Tits form of the witnessing tree, a contradiction. The converse
is Atlas Theorem 10.17.

## Equality can fail at every m

Take a star with central variable z, arms of edge lengths 1,2,6,
and alternating orientation with z a source. The ends of the two
longer arms are sources, with variables a and b respectively, and
u is the neighbor of a. Add a directed path of length m from b
to a with new internal vertices t₁,…,tₘ₋₁. Kill this path and the
two-step path from its last internal vertex through a to u. These
are the only two minimal relations. The quiver is acyclic, its unique
cycle has length m+8 and the Loewy length is m. At m=2 this is a
radical-square-zero algebra. Removing the internal vertices gives
the hereditary wild star (1/2+1/3+1/7<1), so the algebra is wild.

Let H be the relation-free quadratic form of the star. The full form is

    H + ab + Σ tᵢ² − Σ tᵢ tᵢ₊₁ − b t₁ − (a−u)tₘ₋₁,

where both sums are internal to the added path. The two internal
sums together equal half the sum of the squared end variables and the
squared successive differences, counting the sole end twice for m=2.
Thus the form is bounded below on the orthant by

    H + ab − b²/2 − max(a−u,0)²/2.

For a≤u, minimize H with z,a,b fixed by linear interpolation on the
arms and optimizing the short leaf. This gives
`H + ab − b²/2 ≥ (z−3a−b)²/12 + ab/2`.
For a≥u the part involving a besides ab becomes
`a²−ua−(a−u)²/2 = (a²−u²)/2 ≥ 0`.
After dropping those terms, the remaining star with arms 1,1,6
and the subtraction b²/2 has nonnegative form. Completing the two
leaf squares leaves half the sum of squared differences along the
six-edge arm. This proves weak nonnegativity and sharpness.

## Provenance

The precise request is to identify classes (Atlas p. 217). The theorem
also supplies a decision procedure for all the uniform classes in the
first section. No finite procedure for individual arbitrary triangular
algebras is being claimed. The forward lookup for the Atlas title
returned no exact match from either provider. The checked inputs above
are mathematical sources, with no claim that the class results are new.
