# Finiteness of all bounded simple sheaves forced by 2-cluster tilting

Date: 2027-01-01T08:00:20+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## The result

Let Λ be a 2-representation infinite algebra over an
algebraically closed field k, and use finite left modules.
Suppose C is a 2-cluster tilting subcategory of mod Λ.
By the [coherence consequence](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md),
we can work with the HIO–Minamoto sheaf heart ℋ in
Dᵇ(mod Λ). Write Φ for the inverse 2-shifted Serre
functor. Let B be the Serre subcategory of sheaves X with

    dim H⁰(Φ^m X) bounded as m→+∞,

using cohomology in the module category. Recall from the
[bounded part theorem](2027-01-01-063235-the-bounded-part-of-a-hypothetical-two-cluster-tilting-subcategory.md)
that B consists of regular modules, is a length category,
and its inclusion into mod Λ is exact. Each simple object
of B is periodic under Φ.

**Theorem.** There are only **finitely many simple objects
of B up to isomorphism**, with no bound on dimensions
imposed. More precisely for simples S,T of B in different
Φ-orbits,

    min(dim Ext¹(S,T), dim Ext¹(T,S)) ≤ 2.                      (1)

The bound is at most one if either simple is not fixed
by Φ or has a nonzero first self-extension. It is zero
if both have one of these features.

**Consequence.** Let H and K be path algebras of connected
finite acyclic quivers of representation-infinite type
over an arbitrary field, with at least one wild. If
H⊗ₖK has even one nonzero sheaf with bounded high twists
in its HIO–Minamoto heart, then mod(H⊗ₖK) has no
2-cluster tilting subcategory. Here the heart is available
by [graded coherence](2027-01-01-051419-graded-coherence-for-tensor-products-with-a-wild-hereditary-factor.md).
In particular this test needs no assumption on adjacency
spectral radii.

We give the proof. The geometric input is a density
statement at a periodic module. It is useful even over
countable algebraically closed fields.

## Periodic modules and nearby bounded objects

Let Rep_d(Λ) denote the affine variety of unital Λ-module
structures on k^d. A module X is called periodic if
Φ^l X≅X for some l>0. No cluster tilting hypothesis is
needed for the following density lemma.

**Lemma.** Let X be a periodic point in Rep_d(Λ) and
let Z be any irreducible component through X. The points
in Z whose representatives stay modules of bounded
dimensions under all integer powers of Φ form a
Zariski dense subset of Z.

We use that Φ and its inverse are given by derived tensor
with bounded complexes of finite projective bimodules.
Indeed Λ has finite global dimension and k is algebraically
closed, so the enveloping algebra has finite global dimension
as well by tensoring resolutions of simple modules.
In particular for a fixed power and a family of modules
the output is represented by a bounded complex of vector
bundles with Λ-actions. Concentration in degree zero is
open, and there the degree-zero spaces form a vector
bundle by matrix reduction. We also use that positive
powers of Φ preserve D^{≤0} and negative ones preserve
D^{≥0}, by the derived tensor description and
2-representation infinitude. In particular a module
fixed by a positive power is regular.

### The algebraic closure of a finite field

Suppose first k is the algebraic closure of a finite
field. Put Ψ=Φ^l with ΨX≅X. In Rep_d(Λ) take the open
sets U and V on which Ψ and Ψ⁻¹, respectively, produce
modules of dimension d. These are open by the preceding
observation and local constancy of the Euler characteristic
of a complex of vector bundles. They both contain X.

The correspondence of triples

    (M,N,f),             M∈U,   N∈V,   f:ΨM ≅ N,

is a frame bundle over U and also a frame bundle over V.
For the first, a frame for the cohomology vector bundle
over U determines N and the isomorphism f. For the
second, use the quasi-inverse and the equivalent data
Ψ⁻¹N≅M. These descriptions identify the bundles
algebraically. The maps induced by a quasi-inverse and
the unit and counit act in families by matrix reduction
on the complexes where the cohomology is concentrated
in degree zero. Equivalently one may fix the bimodule
complexes, realize the compositions with the unit or
counit by quasi-isomorphisms, and use the natural
degree-zero identifications after tensoring. The
quasi-isomorphisms between these projective models
remain such on tensoring with the families, since the
cones are split acyclic as complexes of right modules.

Both projections are thus locally products with GL_d.
They identify the sets of irreducible components over
U and V. This induces a permutation of the components
through X, since the correspondence sends X to its own
orbit and GL_d is connected. For clarity, each component
of the representation variety is invariant under GL_d,
and each component of the correspondence is the full
inverse image of the corresponding component under
either projection. A triple with endpoints X therefore
establishes the restriction to the components through X.

Choose a cycle starting from Z. Concatenate the indicated
correspondences around the cycle, requiring the intermediate
points to lie in the successive components and in the
common domains. The resulting space is irreducible and
projects dominantly to Z at both ends. Indeed at each
step the projection to an intermediate component is a
frame bundle over an open set. Fiber products of successive
steps are locally products over the relevant nonempty
opens, and these opens remain dense by dominance.
Equivalently one can use the single power of Ψ given
by the length of the cycle, on the open of definition
of all the intermediate steps.

Choose a common finite field of definition for these
data. Applying the Frobenius intersection theorem of
[Varshavsky, arXiv:1405.6381v3](https://arxiv.org/abs/1405.6381v3)
(arxiv-source.tex lines 254–270) to this irreducible
correspondence on Z gives a point whose second endpoint
is a Frobenius power of the first. We can also restrict
over any smaller nonempty open on the first projection,
retaining both dominances. The starting module is
periodic, since the functor commutes with that Frobenius
and the module is defined over a finite extension.
This proves the lemma in this case.

### Other algebraically closed fields

Let O be any nonempty open in Z. Choose an integral
curve through X in Z meeting O, normalize it and take
a point x over X. If Z has dimension zero the assertion
is immediate. The curve assertion is the usual
curve selection in a variety: for example use a finite
Noether normalization and take the inverse image of
a general line through the image of X. The image of
the proper closed complement of O is proper closed,
and a component through X lying over this line has
dimension at least one by the number of equations,
so dominates the line. On the smooth curve near x
take an étale parameter t vanishing at x.

Take all these data over a finitely generated subfield
F of k, enlarging to include the coefficients of Λ,
the complexes for Ψ=Φ^l and Ψ⁻¹, the point X and
isomorphisms of both outputs at X with X. In positive
characteristic we can assume F has positive transcendence
degree since k is not algebraic over a finite field in
this case. Choose a nontrivial discrete valuation on F
at which the data have good reduction, in the following
sense.

* The algebra is finite free over the valuation ring in
  the chosen basis. The two bimodule complexes have
  integral models projective termwise as right modules,
  and their reductions applied to the reduction of X
  still have only degree-zero cohomology, isomorphic
  to the reduction of X.
* The curve is smooth at the reduced point in the
  chosen neighborhood, the parameter is étale there,
  and the map to the representation space is defined
  there with the stated reduction.

These requirements involve only finitely many nonvanishings
after spreading out over a finitely generated domain:
record projective summands by idempotents, preserve the
ranks at X by unit minors, and for the smooth parameter
use a nonzero Jacobian minor. A valuation as stated
exists. For example take the normalization of that
domain after the needed localizations, and a height
one prime. This is a positive dimensional normal domain
of finite type over the prime field in positive
characteristic or over ℤ in characteristic zero. Its
height one local rings are discrete valuation rings.

Now take a point near x, over the henselization, with
t a sufficiently small nonzero power of a uniformizer.
It exists by the étale lifting property, since the
chosen residue point is rational. It can be chosen
to map into O since the complement on the curve has
only finitely many points. These points over the
henselization are algebraic over F and can be viewed
in k. The resulting module M has the same reduction
as X. Applying Ψ or Ψ⁻¹ gives again a module with
that reduction. Indeed matrix reduction over the
valuation ring, lifting the unit minors of the
reduced differential, leaves a free cohomology term
in degree zero of rank d and commutes with reduction.
The statement can be iterated indefinitely, since
the reduced module is always isomorphic to the same one.

Thus all powers of Ψ take M to d-dimensional modules.
The intermediate Φ twists stay modules by using
nonnegative and nonpositive powers from either end of
each interval of length l. Their dimensions are bounded
by the fixed complexes computing the l possible
intermediate powers on d-dimensional modules. This
proves the density lemma.


## The dimension comparison

For a d-dimensional module M, every irreducible component
of Rep_d(Λ) through M has dimension at least

    d²−χ(M,M).                                                  (3)

Here χ is the Euler form of Λ. We recall a proof to
avoid restrictions on the choice of quiver relations.
Write ρ for the action on M. Use the normalized bar
cochains C^i of Λ with values in End_k(M), that is,
multilinear maps on i arguments vanishing if any argument
is the unit, with differential ∂ defined using ρ.
They compute Extⁱ_Λ(M,M) by the bar resolution tensored
over Λ with M.

In the affine space ρ+C¹ the equations are the vanishing
in C² of the defect

    f_σ(a,b)=σ(a)σ(b)−σ(ab).

Associativity gives ∂_σ f_σ=0, where ∂_σ:C²→C³ is
the same differential expression with σ used at the
two ends, even before σ is multiplicative. Choose a
complement to ker ∂_ρ in C². The restriction of ∂_σ
to this complement is injective in a neighborhood of
ρ. There it suffices to impose vanishing of the
projection of f_σ onto ker ∂_ρ. The number of equations
is at most rank(∂:C¹→C²)+dim Ext²(M,M). Since the
kernel on C¹ has dimension

    d²−dim End_Λ(M)+dim Ext¹(M,M),

the elementary codimension bound proves (3).

Now let S,T be simples of B in different Φ-orbits,
put X=S⊕T, and write d=dim X. We have

    m=dim Ext¹(S,T),         n=dim Ext¹(T,S),
    a=χ(S,S),                b=χ(T,T).

By the bounded part theorem a,b are each 1 or 2.
Indeed for a simple S its endomorphism algebra is k,
and Ext²(S,S) is dual to Hom(S,Φ⁻¹S). If ΦS≇S then
Ext¹(S,S)=0 by the orbit bound in that theorem.
If ΦS≅S then its dimension is at most one. Thus
a=2 exactly for a fixed, rigid simple. Between the
two orbits both Hom and Ext² vanish. Consequently

    χ(X,X)=a+b−m−n.                                             (4)

There are only finitely many choices of a simple
object of B of dimension at most d. Here is the
argument of the
[equal radii note](2027-01-01-075258-equal-integral-squared-radii-exclude-cluster-tilting-for-hereditary-products.md#the-finiteness-statement).
For each simple orbit the sum v of its classes over
one period has χ(v,v)>0, by the orbit bound and
Serre duality. Two different orbits have χ(v,w)≤0
since only first extensions can be nonzero between
their simples. Thus the class of one simple determines
its orbit: otherwise the two orbit sums would be
positive multiples of the same vector, since translation
of classes is linear. There are finitely many classes
in a fixed dimension bound and each orbit is finite.

In a neighborhood of X, every d-dimensional module Y
belonging to B must be an extension of S and T in one
order or the other. To prove this, shrink the neighborhood
by upper semicontinuity of Hom so that

* there are no maps from or to any of the other finitely
  many simples in the dimension bound,
* Hom spaces from or to S and T have dimension at most
  one.

Moreover we may suppose that if both Hom(S,Y) and
Hom(Y,S) have dimension one, their composition to
End(S) is nonzero. Indeed on the closed set in this
open where the dimensions are both one they form
line bundles and the nonzero composition condition
holds at X. Do the same for T. Finally we can require
the Grothendieck class to be constant, by the ranks
of the vertex idempotents.

As B is a length category and its inclusion in modules
is exact, Y has a simple subobject and simple quotient
among S,T. If it has the same one on both sides,
it splits off by the composition condition. The
complement must have both a simple subobject and
a simple quotient of the other type by the Hom bounds,
so splits off that other simple too. If the subobject
and quotient are different they compose to zero
and their dimensions sum to d. This proves the assertion.

The locus of all extensions of T by S has dimension
at most

    d² + n − 2.

Indeed choose a linear space of cocycle representatives
for Ext¹(T,S), form the block upper triangular modules,
and take their GL_d-translates. The fibers of this
parameterization have dimension at least two by
independent scalar changes of the two diagonal blocks,
accompanied by the induced scaling of the cocycle.
The other order has the corresponding bound d²+m−2.

The module X is periodic. By the density lemma, each
component through X therefore has dimension at most
d²+max(m,n)−2. Combining (3),(4) gives

    min(m,n) ≤ a+b−2.

This proves (1) with both refinements.

## From the pair bound to finiteness

Suppose there are infinitely many simple orbits and
choose pairwise different orbit representatives S_i
indexed by the positive integers. For i<j choose one
of the two orders in which the Euler pairing belongs
to {0,−1,−2}, possible by (1). Color the pair by this
choice of order and the value. The infinite Ramsey
theorem gives an infinite subsequence on which both
are fixed. Equivalently the elementary proof repeatedly
chooses an index and an infinite tail on which its
outgoing color is constant, then restricts the chosen
indices to one color.

On the first N terms of this subsequence consider the
matrix of Euler pairings and subtract the common value
from every entry. The result is triangular with strictly
positive diagonal, hence has rank N. But its rank is at
most rank K₀(Λ)+1 by bilinearity. This contradiction
proves there are only finitely many orbits, and each is
finite. The theorem follows.

## Application to products

First work over an algebraically closed field. Suppose
Λ=H⊗ₖK as in the consequence, with H wild. Under the
cluster tilting hypothesis the two independent twists
F,G of the [tensor formula](2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md)
are exact autoequivalences of B. In fact all its objects
are regular and stay modules under every independent
twist. Each fixed independent twist preserves boundedness
of the simultaneous twists, since it commutes with them
and acts by a fixed linear map on dimension vectors.
Exactness follows by applying the triangle functor to
short exact sequences with all three terms in B.

If B≠0, F must then permute a nonempty finite set of
simples. A periodic point for F restricts to a nonzero
regular H-module periodic under the hereditary inverse
shifted Serre functor. This is impossible by the
[wild growth calculation](2027-01-01-051419-graded-coherence-for-tensor-products-with-a-wild-hereditary-factor.md#a-numerical-bound-for-the-hereditary-heart),
which in arbitrary orientation gives positive scaled
average growth with rate greater than one for every
nonzero regular module.

We justify the arbitrary-field assertion, including imperfect
fields. Since the quivers are split over the prime field,
a 2-cluster tilting subcategory over k would yield one
over the algebraic closure of k. Indeed first ascend to
the compositum L with the algebraic closure k₀ of the
prime field by
[separable algebraic ascent](2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md).
Every object of the new category is rigid, hence is
isomorphic to the scalar extension of a k₀-module. To
see this, extend to an algebraic closure. A rigid module
has open orbit in its module variety by the infinitesimal
base change argument, and the components come from k₀.
The orbit meets the dense set of k₀-points on a component
it meets. Isomorphism then descends to L since L is
infinite and invertibility in the solution space of
intertwining matrices is an open condition.

Let C₀ consist of the k₀-modules whose extensions belong
to the category over L. The perpendicular equalities
descend by base change of Hom and Ext and the preceding
description. For the approximation assertion over k₀,
take an approximation of the extended tester over L.
Its source, for a right approximation, descends to
some C∈C₀. The map is a linear combination over L of
the extensions of a finite k₀-basis of maps from C
to the original tester. The single map from a sum of
copies of C using this basis is a right approximation
over k₀, since it is after extension, and dually for
left approximations. Thus C₀ is 2-cluster tilting, and
extending C₀ to L recovers the given category. By
[the dependence on transcendence degree](2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md),
it remains 2-cluster tilting after extending to the
algebraic closure of L, which has the same transcendence
degree over the perfect field k₀.

Finally a nonzero bounded sheaf over k stays such
over the algebraic closure. The twists are derived
bimodule tensors commuting with field extension here,
so eventual concentration and the dimensions are
preserved. This yields the same contradiction and
proves the consequence.
