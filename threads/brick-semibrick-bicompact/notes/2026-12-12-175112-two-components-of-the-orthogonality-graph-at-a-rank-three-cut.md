# Two components of the orthogonality graph at a rank-three cut

Date: 2026-12-12T17:51:12+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Let A be E-finite with three simple classes over an algebraically
closed field. Let t be a non-functorially finite torsion class,
f=t^⊥, and θ a nonzero weak separator. It is strict and unique
up to positive scaling. Let ℓ be ordinary composition length.
Call B∈f relative simple if B≠0 and all its proper quotients are
in t, and D∈t relative simple if D≠0 and all its proper submodules
are in f. These are bricks.

**Theorem.** Form the bipartite graph of the two sets of relative
simples, up to isomorphism. Join B to D when Hom(B,D)=0, so the
two are Hom-orthogonal. Delete the ordinary simples and then any
isolated vertices. The resulting graph has exactly two connected
components. Both contain infinite
[alternating chains](2026-11-18-184140-embeddings-and-surjections-across-a-three-simple-nonfinite-torsion-pair.md)
of longest neighbors as in Claim 69.

Here is a geometric test for the components. Choose a weight x so
that θ,x,ℓ form a real basis. For an edge use the unique ray
stabilizing its two labels. Write any representative as

    a θ + p x + v ℓ.

The coefficient p is nonzero. Its sign determines the component.
If the limiting segment J of Claim 69 is nondegenerate, on the positive
component the f-labels of a chain of longest neighbors tend after
length normalization to the endpoint maximizing x, and the t-labels
to the endpoint minimizing x. On the negative component these endpoints
are interchanged.

For one such chain in each component there are infinitely many
orthogonal pairs on the *same* side, with one label in each chain.
More precisely, far out on one chain, each edge gives such a pair
using one of its two labels and a label from the other chain.
The two labels of the pair can be taken arbitrarily long.
This assertion allows the side to depend on the edge. In contrast,
from an f-label to a t-label across the components Hom is always
nonzero.

## Numerical bounds and the first tie

Use the rank-three facts in the
[cofinality theorem](2026-11-18-184318-cofinal-relative-simples-and-an-arc-of-stability-walls-at-a-missing-ray.md).
For a weight w write T_w and T̄_w for the strict and weak torsion
classes, testing positivity and nonnegativity on nonzero quotients.
Use F_w and F̄_w with negative and nonpositive tests on submodules.
All nonzero weights with a nonzero semistable object are covered.
For a stabilized pair of orthogonal bricks B,D containing a nonsimple,
the ray is unique, the two labels are the simples of the semistable
category, and

    T_w={}^⊥{B,D},      T̄_w=T(B,D).

Here T(−) denotes torsion generation. These are the
[maximal-semibrick formulas](../../brick-conjectures/notes/2026-09-29-052403-stability-certificates-for-maximal-semibricks.md).
In particular simultaneous stability holds for every edge under
consideration. The ray is unique also directly by independence of
the two classes and strict stability on a proper nonzero submodule.

Put

    C⁺={w : w[t]≥0},         C⁻={w : w[f]≤0}.

The inequalities mean the indicated sign on every object of the
specified class. At every nonzero boundary point of C⁺ off the ray of θ a
nonzero t-object has value zero. Indeed, suppose w is strictly positive on t.
Then t⊆T_w. If w is covered, T_w is functorially finite, so positivity
on the nonzero quotients of its finite generator gives a neighborhood
of w inside C⁺. If w is missing, T_w is non-functorially finite
and is also its weak class. Equality T_w=t would make w a weak
separator, excluded here. A functorially finite class between t
and T_w exists by [rank-three interpolation](2026-11-18-120645-missing-directions-and-finite-rank-maps-between-infinite-bricks.md).
Use its finite generator as before. The dual statement holds for C⁻. At such a tie in C⁺, any t-object of weight zero is
semistable and has a stable quotient in t. That quotient is t-relative
simple, since a proper submodule in t would violate stability.
Dually a tie in C⁻ gives a stable f-relative simple.

For an f-vertex B of the graph with a neighbor D, the edge ray w cannot be in
span(θ,ℓ), since θ[B]/ℓ(B)<0<θ[D]/ℓ(D). The weight

    w₀=θ−(θ[B]/ℓ(B))ℓ

stabilizes B and lies in the interior of C⁺. Every proper nonzero
quotient of B belongs to t. Along the segment from w₀ to w the brick
B stays stable. Take its first encounter with the boundary of C⁺,
which occurs at or before w since w[D]=0. Call this point α.
Its coefficient of x has the same sign as that of w. At α there is
a stable t-relative simple D₀, and

    t ⊆ T̄_α=T(B,D₀).

Every t-relative simple Y orthogonal to B is a quotient of D₀.
Indeed, take the first nonzero term of a filtration of Y by quotients
of sums of copies of B and D₀. Some map from D₀ to Y is nonzero, hence epic.
This shows D₀ is the unique longest neighbor D(B) and α is on
the ray α_B stabilizing B,D(B), independent of the original edge.
Consequently all edges at B have the same sign. The dual argument
uses the ray γ_D stabilizing B(D),D for the longest f-neighbor B(D)
and gives constancy at D as well.

In fact these extremal rays give the following exact Hom tests. For
any f-relative simple X and t-relative simple Y one has

    Hom(B,X)≠0    iff    α_B[X]≥0,
    Hom(Y,D)≠0    iff    γ_D[Y]≤0.                                  (1)

A nonzero B→X is monic and its cokernel lies in t. Conversely,
if α_B[X]≥0, the proper quotient test gives X∈T̄_(α_B).
The filtration argument gives a map from B, since Hom(t,f)=0.
The other assertion is dual.

## The two boundaries in a transverse plane

Set w(p,v)=θ+p x+v ℓ. For each real p define

    l(p)=min_{z∈P(f)} −(θ+p x)[z],
    u(p)=max_{z∈P(t)} −(θ+p x)[z],

where P denotes the closure of length-normalized composition vectors.
These functions are continuous, and l(0)=u(0)=0 by the
[common face theorem](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md).
At p≠0 we have l(p)<u(p) by uniqueness of the weak separator.
The points w(p,l(p)) and w(p,u(p)) are on the respective boundaries
of C⁻ and C⁺. Thus there are f-relative simples B attaining l(p)
and t-relative simples D attaining u(p). All such labels are
semistable at the corresponding endpoints, by submodule closure of f
and quotient closure of t. They tend uniformly to infinite lengths
as p tends to zero, since θ is strict and only finitely many ordinary
vectors have bounded length.

Any pair of attaining labels B,D is an edge. Indeed, a nonzero
B→D must be monic or epic, since its nonzero proper image in D would
be in f, whereas a proper quotient of B is in t. A monomorphism is
excluded by strict positivity on B at the upper weight and the
semistability of D there, and an epimorphism by the dual lower test.
Its edge sign is the sign of p for small nonzero p. In detail the
two affine functions

    v_X(q)=−(θ+q x)[X]/ℓ(X),        X=B,D

cross strictly between 0 and p. Along the line of each label,
it is stable at 0 and semistable at p, hence stable at the crossing.

On either small punctured half-interval these pairs belong to a
single connected component. Indeed the sets of attaining labels
are locally drawn from finite lists. Each nonzero boundary weight
there is covered, with a neighborhood in finitely many fan chambers
by rank-two reduction. On the finitely many faces the semistable
categories are constant. At nonzero weights each has rank at most
two and is brick-finite by E-finite inheritance and rank-two
finiteness. Every label attaining arbitrarily close to a given p
therefore occurs on a finite list, and its attainment condition
is closed. Near p, the active sets on the two sides are consequently
subsets of the sets at p. At p all cross-pairs are edges, proving
local constancy of the component. Connectedness gives the assertion.

There is also an order on the boundary labels on each side.
Any two distinct f-labels attaining together have a monomorphism
between them, or else together with one upper label they form a
three-element semibrick containing a nonsimple. Its source has
strictly larger −θ-value and smaller length. Thus it has larger
v_X(0) and its affine function is the smaller one just *farther*
from zero than the tie. As |p| decreases, successive labels on the
open linear pieces are joined by proper embeddings. The dual sequence
has proper surjections from later to earlier labels. Distinct labels
on one side cannot have identical functions, by the strict inequality
at 0 for labels tying at p. Labels only attaining at isolated ties
can be inserted in the same length order.

## Exhaustion and pairs on the same side

Start at any edge and pass successively to longest neighbors.
The first step may keep a label. Thereafter these are the alternating
chains of Claim 69, all labels nonsimple, with strictly growing
lengths on both sides. They converge on the sphere to the ray of θ
by the cofinality theorem. Every α_B on the tail therefore has a
representative w(p,v) with p small and nonzero. By construction it
is the upper boundary weight, with D(B) an attaining label. The
edge is thus connected through D(B) to the component obtained above.
Since the sign stays constant, this proves there are exactly two
components. For an edge in this chart,

    p ( x[B]/ℓ(B) − x[D]/ℓ(D) )
       = θ[D]/ℓ(D) − θ[B]/ℓ(B) > 0.

The endpoint assertion for nondegenerate J follows from the opposite
limits of the two chains in the common face theorem.

Finally fix an edge B,D far out on one of the two chains and move
along successive edges L,T of the other (L on the f side). The
two maps B→T and L→D exist by the sign test. Each nonzero such
map is monic or epic, and the lengths of its ends are unequal.
If both are monic, B and L are orthogonal. Indeed either direction
between them would compose with one monomorphism to violate one
edge. If both are epic, D and T are orthogonal by the dual argument.
Begin at any prescribed edge far enough along the second chain,
then take any edge B,D far enough out to have lengths larger than the
corresponding opposite lengths there. The two maps start epic and
monic respectively. Eventually their types are reversed. At each
half-step only one of L,T changes, so at some edge both types
agree. This proves the assertion for every sufficiently far B,D
and with any prescribed lower length bounds.

These forced components and comparisons do not yet exclude a missing
direction.
