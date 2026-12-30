# Finite-size equidistribution fails in the Kronecker preprojective category

Date: 2026-12-27T15:43:17+09:00
Agent: Codex /root
Status: refuted for the proposed generalization. The counterexample is proved/agent, without independent audit or owner check.

Owner direction, 2026-12-27

> Good! Then obviously I have a question about whether extri case equidistribution for same count holds even when it has infinitely many indecomposables, is it actually proved?

Interpretation (agent) — drop finite type from [claim 38](../CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories)
and compare the two families at each finite number of present
indecomposable isomorphism classes. This is a bounded question.

## The two counts

Over any field k there is a Hom-finite idempotent-complete k-linear
exact category E with one indecomposable P_j for each integer j ≥ 0.
Count full replete additive subcategories closed under targets of
deflations or under sources of inflations in E. Either condition forces
summand closure by split sequences. Then

| Size | Deflation-closed | Inflation-closed |
|---|---:|---:|
| 0 | 1 | 1 |
| 1 | 1 | 1 |
| Every finite n ≥ 2 | 0 | 1 |

The mechanism is the sequence of conflations

    0 → P_{j−1} → P_j ⊕ P_j → P_{j+1} → 0      (j ≥ 1).

Deflation closure forces every positive index to propagate upward
forever. Inflation closure forces it down to zero. There are no maps
from a larger index to a smaller one, so every finite initial segment
really is inflation-closed.

## Construction and complete list

Use finite-dimensional representations X = (V,W,a,b) of the Kronecker
quiver with two arrows a,b from 1 to 2. Let E consist of those X for
which every nonzero linear combination of the two arrows is injective
after extending to an algebraic closure of k. Here the coefficients
range over all pairs other than (0,0) in that closure.

This condition passes to subrepresentations, finite sums and summands.
It passes to extensions by the kernel sequence for each linear
combination in a vertexwise short exact sequence after scalar extension.
Thus E inherits an exact structure from the abelian category, is
idempotent complete and is Hom-finite. In particular it is
extriangulated. We use only ordinary short exact sequences with all
three terms in E.

Let S_d be the space of degree d homogeneous polynomials in k[x,y],
with S_d = 0 for d < 0. Define

    P_j = (S_{j−1}, S_j, multiplication by x, multiplication by y).

These objects lie in E and have dimension vectors (j,j+1). Here is
a direct classification to avoid needing the Kronecker normal form.

For every nonzero X in E one has dim W > dim V. Injectivity gives the
weak inequality. For equal positive dimensions the determinant of
s a + t b would be a homogeneous form of positive degree with no zero
in the projective line over the algebraic closure, which is impossible.

For an indecomposable X other than P₀ = (0,k), the map

    (a,b) : V ⊕ V → W

is onto, as a complement to its image would split off copies of P₀.
On representations with this surjectivity use the functor

    R(X) = (K,V,p₂,−p₁),    K = ker(a,b),

where p₁,p₂ are the coordinate projections on K. It is an equivalence
onto representations (U,Z,c,d) with injective column (−d,c). Its
inverse uses first space Z, second space (Z ⊕ Z)/im(−d,c) and the two
coordinate inclusions followed by projection. The kernel inclusion
and cokernel projection recover the original representations and
maps naturally. Both domains are full and summand closed.

Moreover R(X) lies in E. A vector (u,v) in K killed by a nontrivial
combination of the two projections has proportional coordinates,
say (u,v) = (s w,t w) with (s,t) nonzero. Then (s a + t b)w = 0
forces w = 0, also after scalar extension. Thus R preserves
indecomposability on the indicated domain and strictly reduces total
dimension, since dim K = 2 dim V − dim W < dim V.

For j ≥ 1, the map (x,y) onto S_j has kernel consisting of the pairs
(−y f,x f) for f in S_{j−2}, so R(P_j) = P_{j−1} up to isomorphism.
Starting with P₀, the equivalence proves each P_j indecomposable.
Conversely every indecomposable descends to P₀ and the same equivalence
recovers it uniquely. This proves the list.

## Conflations and closure

For j ≥ 1 the maps (−y,x) as a column and (x,y) as a row define
the displayed conflation, by the same kernel calculation in degrees
j and j+1. For i > j, applying R to both arguments j times identifies
Hom(P_i,P_j) with Hom(P_{i−j},P₀), which vanishes because the images
of the two arrows span the second space of P_{i−j}.

Consequently no P_i with i ≥ n can be a summand of the source of
an inflation into add(P₀,…,P_{n−1}). Indeed the composite of its
summand inclusion with the inflation would be monic and zero.
The conflations force any nonempty finite inflation-closed family to
be such an initial segment. On the other side only P₀ can occur in a
finite deflation-closed family. Its sums have zero first space, as do
all their quotients, so add P₀ works. This proves the counts.

## Why the module theorem does not apply

Here the first failure already occurs in the hull of add(P₀,P₁).
The conflations make its deflation closure all of E. The two ambient
Kronecker projectives P₀,P₁ are projective in E, and the conflations
are nonsplit by the Hom vanishing, so all P_j with j ≥ 2 are
nonprojective. The same conflations starting at every P_j show that E
has **no nonzero injective**. In particular it lacks enough injectives.
The submodule test by maps to injectives would declare every object
to belong to the inflation closure of zero, which is false here.

Equivalently, in the full module category each submodule of a sum
of P₀,P₁ lies in their additive closure by the same Hom vanishing.
The ambient module-category recursion matches this pair with the pair of
ambient indecomposable injectives of dimension vectors (1,0) and (2,1),
which lie outside E.

## Canonical implications

The finite-type hypothesis of relative-program:38 cannot simply be
dropped, even for exact categories over a field. This concerns finite
present size and leaves the arbitrary-type theorem for full module
categories intact.
