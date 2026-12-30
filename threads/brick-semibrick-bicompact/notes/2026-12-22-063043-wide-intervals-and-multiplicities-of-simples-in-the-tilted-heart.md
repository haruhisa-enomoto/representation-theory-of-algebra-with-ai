# Wide intervals and multiplicities of simples in the tilted heart

Date: 2026-12-22T06:30:43+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field. A wide interval [a,b] in
tors A has wide category W=b∩a^⊥. A coatom means a maximal
proper wide interval, allowing both endpoints to move. Call
[a,b] numerical if there is a real additive function θ on
ordinary finite modules such that a requires strictly positive
weight on all nonzero quotients and b requires nonnegative
weight on them. We include θ=0. Write h_t for the small
HRS heart t^⊥[1]∗t at t. We use the
[Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md),
so S_W⊆h_t consists of objects with both ordinary cohomologies
in W whenever a⊆t⊆b.

## The criterion

The following are equivalent for a wide interval [a,b].

1. It is numerical.
2. It is an intersection of coatoms, allowing the empty family.
3. For one t in the interval, every simple S of h_t outside S_W
   has **finite multiplicity**. This means that for every X∈h_t
   there is a finite bound, depending on X, on the number of
   factors isomorphic to S in finite filtrations of X.
4. For every such t and S, the injective envelope of S in the
   large HRS heart is itself in h_t. Equivalently one can require
   a projective cover in h_t instead.

One can use any t, including either endpoint, in 3. The smallest
numerical interval containing [a,b] corresponds in h_t to adjoining
to S_W all simples of unbounded multiplicity and taking Serre
closure. In particular there is a two-stage description of **every**
wide interval. First take an ordinary numerical interval, then
one with functorially finite endpoints in its wide category if
t was chosen at an endpoint of the original interval.

## Separation for coatoms

For every proper wide interval there is a nonzero θ with

    θ(b)≥0,        θ(a^⊥)≤0,          θ(W)=0.

Pass to real K₀ modulo the span of W. This space has positive
dimension by the rank bound and full semibrick uniqueness in
the Serre correspondence. Every finite list of classes [X],
−[Y] for nonzero X∈a, Y∈b^⊥ is strictly separable there
from zero. Otherwise a nontrivial nonnegative dependence lifts,
using rationality and clearing denominators, to

    [X]+[W₁] = [Y]+[W₂]      with X⊕Y≠0,   W₁,W₂∈W.

Here take sums on each side. By [equal-class Hom](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)
there is a nonzero map X⊕W₁→Y⊕W₂. Only W₁→W₂ can be nonzero.
Replace the W-terms by its kernel and cokernel. This preserves
the equality and the outside terms while decreasing dimension,
a contradiction. Compactness of the unit sphere gives the weak
signs simultaneously, using b=a∗W and a^⊥=W∗b^⊥.

For any t in the interval this θ is nonnegative on h_t using
the alternating class. Its kernel is a proper Serre subcategory
containing S_W. For a coatom the kernel therefore equals S_W.
It follows that θ is strictly positive on nonzero a and strictly
negative on nonzero b^⊥. These signs and θ(W)=0 give precisely
the claimed numerical description, by taking the torsion
decompositions at a and b. More generally any size nonnegative
on h_t gives its own numerical interval through t by the kernel
formula of the Serre correspondence. Indeed θ is nonnegative
on t and nonpositive on t^⊥. A module has all quotient weights
nonnegative iff its t-free quotient has weight zero. Likewise
all submodule weights are nonpositive iff its t-radical has
weight zero. The latter condition defines the right perpendicular
of the strict numerical torsion class, by maximizing weight and
choosing a shortest maximizing submodule. Thus sums of sizes at
a common t give intersections of the intervals. This proves 2⇒1.

## Multiplicity and envelopes

For any small simple S write m_S(X) for the supremum above
in ℕ∪{∞}. It is additive, by concatenating filtrations and
by refining through a subobject and the quotient. A simple
factor contributes on exactly one side. Thus if S survives a
nonnegative real additive size λ, then m_S(X)≤λ(X)/λ(S)
for all X. This proves 1⇒3 for every t.

For the envelope E of S in the large heart, Hom(X,E) is
nonzero exactly if S occurs as a subquotient of X. Indeed S
remains simple by local coherence. In the image of any nonzero
map to E, pull back S and take a map from a finitely presented
object to the preimage hitting S. Its image in X is finitely
presented by coherence. The converse uses injectivity. By taking
a filtration attaining a finite m_S(X), or arbitrary filtrations
if it is infinite, exactness gives

    dimₖ Hom(X,E) = (dimₖ End S) m_S(X)

with infinite values understood simply as ∞. When all these
values are finite, E has both cohomologies finite. In fact
Hom in the derived category from A[1] into E is the space of
H⁻¹E and equals Hom in the heart from (A/tA)[1]. Also Hom from
A into E, the space of H⁰E, injects into Hom from tA into E,
since Hom from A/tA is Ext¹ in the heart from (A/tA)[1] and
vanishes. Hence E∈h_t. Conversely h_t is Hom-finite. The
dual assertion follows by applying this argument to the opposite
finite heart, itself an HRS heart up to shift and k-duality.
A small injective envelope gives an envelope in the small heart,
and a small projective cover gives the multiplicity bound by
exact Hom. This proves the equivalences concerning 4. In fact
it suffices to test the two fixed objects tA and (A/tA)[1]
for each multiplicity.

## Which simples must be added?

By [the description of the injective spectrum](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md)
the Serre lattice of h_t is the open-set lattice of a finite
space after identifying indistinguishable points. The points
are the isolated points of small simples and the nonsingleton
classes of the original space. Each of the latter can be omitted
on its own, giving a coatom. An isolated point of S can be
omitted on its own iff S has finite multiplicity. For necessity
use the coatom separation and 1⇒3. For sufficiency, ker m_S
and Filt S are complementary Serre subcategories when m_S is
finite on each X. They intersect in zero and their join is
the whole category, by a filtration attaining the maximum on
each X. This proves the assertion since Filt S gives the
singleton open. Now 3 allows every omitted point of the open
for S_W to be omitted individually, proving 2. The smallest
numerical enlargement follows by intersecting all the available
coatoms, or equivalently taking the union with the forced
singleton opens.

Finally at t=b the subcategory S_W is a length category and
remains so on adjoining finitely many small simples, since
everything generated is still of finite length in h_b.
By the length criterion of the Serre correspondence, b restricts
to a functorially finite point of the larger wide category.
The same holds for a by the identical formula for the smallest
numerical interval at that endpoint. This proves the two-stage
description.

## Consequence for a maximal interval avoiding functorially finite classes

In particular every such interval I=[u,s] is a coatom by
[interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md).
Thus it admits a single θ zero on its W_I and strict on u
and s^⊥ in the indicated directions. This is useful for
working with the two endpoint lists of relative simple modules
even if individual points of I admit no strict separator.
