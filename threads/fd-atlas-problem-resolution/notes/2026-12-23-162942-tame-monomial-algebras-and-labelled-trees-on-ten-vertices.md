# Tameness of monomial algebras is detected on trees of at most ten vertices

Date: 2026-12-23T16:29:42+09:00
Agent: Codex
Evidence: proved/agent, using the covering and tree theorems below.

Throughout, k is algebraically closed and tame includes representation-finite.
The quiver need not be triangular in this note. Work with a basic
finite-dimensional monomial algebra B and its specified presentation.
Write J for its radical. A tree in the universal covering graph can be specified
downstairs by a finite tree with arrows labelled by arrows of Q, respecting
incidence and orientation and locally injective on the incident half-edges.
In particular two different incident edges must not fold to the same
half-edge. The two ends of a loop are distinguished. Such a labelled tree
lifts to an embedded subtree by unique path lifting and absence of backtracking.
Put on the tree exactly the monomial relations read along its directed paths.

**Test.** B is wild iff some such tree with at most ten vertices and diameter
at most eight has a Tits form taking a negative value on a nonnegative vector.
One can require the tree to branch. In particular B is tame iff B/J⁹ is tame.
If B is wild, it has a wild monomial quotient with at most ten vertices,
nine arrows, Loewy length at most nine and dimension at most 55.
All these conclusions are uniform in the characteristic.

## Reduction to a finite tree

Work componentwise. Take the ordinary universal cover of the graph, with
the lifted arrows and all lifted forbidden paths. Path bases show that the
resulting k-category covers B in the Galois sense (summing morphisms to the
lifts of a given endpoint restores its morphism space). It is locally bounded
by finite valency and the common length cutoff. Its deck group is free, hence
torsion-free. By Drozd–Ovsienko,
[Coverings of tame boxes and algebras](https://imath.kyiv.ua/~drozd/cover.pdf),
Theorem 9.1(1), the two sides are tame simultaneously. Here we use the
45-page preprint's tame/wild assertion, not an assertion about finite type.
The authors mention the incompleteness of an earlier announcement on p. 2.
Local copy `references/inbox/fda23-025/drozd-ovsienko-cover.pdf`,
SHA256 `e0e37fedf210375f08a9269a72eefb40ded9e458bfccb090eecd966d6ddac9b3`.
The locators in `references/derived/text/drozd-ovsienko-cover.txt` are
lines 54–69, 754–769, 2074–2079 and 2216ff. We use the theorem as a
literature input.

The cover is tame iff each finite connected subtree with the indicated
relations is tame. Each such subtree is full and convex, and its
representations extend by zero. Every finite dimension vector on the cover
lies in a finite subtree by taking the hull of its support. For clarity
about families, one can select for each vector d finitely many
one-parameter families covering its indecomposables up to finitely many
exceptions and extend them by zero. If a relative family over a localization
of k[t] uses modules of length r at the parameter, substitute an r by r
Jordan block with variable eigenvalue, excluding the finitely many poles.
There are only finitely many r at d. This gives families of vector d itself,
so their union over d is locally finite as in Definition 4.4. In the reverse
direction a family producing a module supported in the subtree must itself
vanish off the subtree, by its componentwise free ranks.

By Brüstle, [Tame tree algebras](https://doi.org/10.1515/crll.2004.013),
as stated also in Atlas Theorem 10.21, the finite tree test is weak
nonnegativity of its Tits form. Conversely, any negative value on a tree
gives wildness by the necessary Tits inequality and the dichotomy.
For a monomial presentation, minimal relations are just the paths forbidden
minimally under taking subpaths.

## The size bound

We recall the inflation argument of H.-J. von Höhne,
[On Weakly Non-Negative Unit Forms and Tame Algebras](https://academic.oup.com/plms/article-abstract/s3-73/1/47/1549148),
§1, especially (1.1)–(1.2), pp. 48–50. The proof below uses negative
integer vectors of arbitrary negative value for termination.

In any integral unit form (diagonal coefficients one), take a minimal
principal restriction admitting a negative value in the nonnegative
orthant. Call it f in n variables. Rational approximation and scaling let
us use real or integral witnesses interchangeably. Fix a strictly positive
negative-value vector z. Every mixed-sign vector v has f(v)>0, since
f(z+tv) is negative at zero and nonnegative at the two endpoints of the
bounded interval where z+tv≥0. Thus every real negative-value vector is
strictly positive or strictly negative. For n≥3 the cross coefficients
are in [−2,1], by testing sums and differences of coordinate vectors.
If the coefficient of xᵢxⱼ is 1, substitute xᵢ−xⱼ for xᵢ. The new form
is again unit. The inverse substitution preserves strict positivity and
strict negativity, so the new form is again minimal. The least coordinate
sum of a positive integral negative-value vector strictly increases. Indeed
substitution sends each such vector to a smaller one for the old form,
which must be positive since its j-coordinate is. Only finitely many forms
are available for fixed n. Thus we reach a form with nonpositive cross
coefficients on the same number of vertices.

Here is the elementary graph bound at this last step. Draw edges with
multiplicity given by the absolute coefficients. The graph is connected.
A proper connected enlargement of an affine diagram by an incident edge
has a negative witness on that diagram and at most one extra vertex.
Scale its positive null vector high and put 1 at the new vertex, or use
the vector itself for an extra internal edge. Hence a double edge or
degree at least four gives the required bound (affine Kronecker or the
four-leaf star). A cycle of length at most eight works by the same rule,
unless it is the entire graph and the form nonnegative. For a shortest
cycle of length at least nine with a branch, take the first edge off it
and arms of lengths two and six around it. This gives a negative star
on ten vertices, since the star with arm lengths 1,2,5 is affine. Extra
edges can only decrease the value.

In the remaining tree of maximum degree three, a path is positive definite.
With one branch point and arm lengths a≤b≤c the form is negative somewhere
iff 1/(a+1)+1/(b+1)+1/(c+1)<1, by minimizing along each arm at fixed
central value. Thus it contains a star with lengths (1,2,6), (1,3,4) or
(2,2,3). With at least two branch points take a closest pair at distance h,
their connecting path and the two additional neighbors at either end.
This is affine D, of size h+5. Unless it is the whole tree, some leaf
extends by one edge (no internal vertex branches by closest choice).
For h≤4 this gives at most ten vertices. For h≥5 use the branch point
with the extended arm, its other leaf and a path of length six towards
and if necessary through the other branch point. This gives (1,2,6).
This proves n≤10.

Back in the original tree the support of the minimal restriction is
connected by arrow edges, since terms between distinct such components
are nonnegative. It is therefore convex and its form is exactly that
of the subtree. It branches, since on a path even the relation-free
form is positive definite. Its diameter is at most eight. These
observations apply **before** inflation and finish the finite test.
To check negativity finitely for a form f=xᵀHx, enumerate nonempty
principal sets S and test H_SS u=−1 (the constant vector) with u>0.
One direction is substitution, the other follows by minimizing on the
unit simplex on the support of a negative minimum and rescaling.

## The small quotient

Every directed path on the witnessing tree has length at most eight.
Retain downstairs precisely the nonzero paths occurring as projections
of directed paths on the tree, including paths of length zero. This set
is closed under subpaths. Killing all other paths therefore defines a
monomial quotient. The labelled tree still immerses, its relations
have not changed and the quotient is wild by the test. There are at
most ten vertices, nine arrows, and at most ten stationary paths plus
one directed path per unordered pair of distinct tree vertices before
projection. This proves the dimension bound as well as the assertion
about truncation. It also bounds every **minimal** wild basic monomial
algebra in the sense of Atlas §10.2 by the same four numbers.

## Scope and sources

The use of the cover for **ordinary** type here is essential. The distinct
derived test in [Fonseca–Xin](https://arxiv.org/abs/2610.41759v1) uses
Euler forms. It was a pointer to the covering theorem and is not an input.
The hypercritical reduction predates this argument. The contributions
used below are the projected quotient, the uniform tests for presentation
classes and the sharp girth analysis. No priority assertion is intended.
