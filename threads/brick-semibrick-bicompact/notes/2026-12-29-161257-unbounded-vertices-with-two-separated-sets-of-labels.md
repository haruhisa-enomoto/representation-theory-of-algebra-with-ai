# Unbounded vertices with two separated sets of labels

Date: 2026-12-29T16:12:57+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Work in the [minimum model](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
over an algebraically closed field. Use the rank n algebra B, the
strict pair (t,f), the separator θ, and the functorially finite K
of Claim 71. Fix a strictly positive integral additive length d.
A positive label means a nonzero P in t with every proper
submodule in f. A negative label means a nonzero U in f with
every proper quotient in t. Each side is filtered by its labels.
Write weights as linear forms on composition vectors.

Consider the closed convex set

    C(d) = {z : z[T]≥0 for T∈t and z[V]≤d(V) for V∈f}.

Thus it suffices to test the positive and negative labels,
respectively. Call a label active when its inequality is equality.

## The vertices

C(d) has vertices of arbitrarily large norm with active labels
of both signs. At any point with both signs active only finitely
many labels are active and these alone cut out C(d) locally. In
particular the active classes span at each such vertex. Every
sequence of these vertices going to infinity has shortest active
length tending to infinity, so all active labels eventually lie
in K. Every limit of directions is a strict separator.

The positive active labels are semistable at z and the negative
ones are semistable at z−d. Equivalently their slopes for z/d
are 0 and 1. They have zero Hom in both directions **across**
the two lists. Indeed the slope order kills the map from the
negative to the positive, and the cut kills the other one.
Semistability follows since t is quotient closed and f is
submodule closed. We do not conclude that the individual lists
are semibricks. For example if one active positive is a proper
quotient of another the kernel belongs to f and is semistable
at z, without being active for the negative inequality.

## Local finiteness

Fix z in C(d) with active labels P and U of opposite signs.
For every sufficiently long positive label Y,

    hom(U,Y)≥c_U d(Y)

for a fixed c_U>0 by the [growth theorem](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
applied to U[1]. The sum L of images of these maps has dimension
at least hom(U,Y)/dim U. It is a quotient of copies of U,
so z[L]≥d(L) by semistability. Since Y/L∈t we have
z[Y]≥z[L]≥c'_U d(Y) with c'_U>0 independent of Y.
Dually use the common quotient of a long negative V by the
intersection of the kernels of all maps to P. This quotient
embeds in copies of P so has z-value at most zero. The opposite
growth theorem and the f condition on the kernel give
(d−z)[V]≥c'_P d(V). These inequalities persist with halved
constants on a neighborhood. There are finitely many labels at
bounded length by the [tail properties](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
This proves local finiteness.

## Obtaining points with both signs active

For a real g put

    m(g)=inf_{0≠T∈t} g[T]/d(T),       M(g)=sup_{0≠V∈f} g[V]/d(V).

These functions are continuous by uniform boundedness of the
normalized composition vectors. Both vanish at θ by strictness
and the two sequences of arbitrarily long labels with absolute
θ-values tending to zero. For rational g sufficiently close to θ,
both extrema are attained and rational.

Indeed for T∈t the last Harder–Narasimhan factor at slope g/d
is in t and has slope at most g[T]/d(T). Dually for V∈f the
first factor lies in f. It is enough to consider slopes a near
zero. There are only finitely many nonzero semistable categories
for g−a d in a fixed small closed segment around θ on this line.
To see this, the minimum model gives integral coverage in an
open cone about θ. Bound the segment by rational endpoints still
inside the cone, and apply [bilateral mediant descent](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md)
to their closed sector, taking integral multiples of the endpoints.
It uses only coverage in that sector. Each open fan face has a
constant semistable category, which when nonzero can occur at only
one parameter on the line since d is strictly positive. The slopes
are rational by definition.

For these g, m(g)<M(g). Otherwise subtract a rational multiple of d
between the extrema to get a nonzero rational weak separator,
which is impossible. Indeed any such separator is strict and
covered by the minimum model, making t functorially finite.
Consequently

    z(g)=(g−m(g)d)/(M(g)−m(g))

belongs to C(d) with active labels of both signs by attainment
and filtration. Its norm tends to infinity as g tends rationally
to θ.

## Passing to vertices

At any such point choose one active positive P and one active
negative U. The face cut out by these two equalities is compact.
Indeed an escaping sequence on this face, divided by its norm,
would have a subsequence tending to a nonzero weak separator
vanishing on P and U. This contradicts strictness at every nonzero
weak separator in the minimum model. Maximize the squared Euclidean
norm over this compact face. Every maximizer is extreme and has
norm at least that of the starting point. Local finiteness already
proved implies that the active classes there span. On any sequence
going to infinity, the same normalization argument shows that
a fixed label cannot remain active, proving the remaining assertions.


## Varying the length and the two semibricks at the endpoints

For rational lengths use rescaling. At arbitrarily large vertices
we can also require d to range in any prescribed nonempty open set
of strictly positive lengths and to have coordinates linearly
independent over ℚ. Indeed for fixed d₀ and one vertex z₀ as
above choose n independent active classes. The sum of the resulting
n nonnegative slacks, viewed as an affine function of z, has a
strict minimum at z₀ on C(d₀). Minimize this same function over
C(d) intersected with a small closed ball about z₀. The intersection
is nonempty for all sufficiently close d because points of the
open segment from z₀ to d₀/2 satisfy the inequalities with
uniform positive slack per unit length. The estimates for long
labels persist under small simultaneous perturbations of z₀,d₀.
Thus only the original active constraints can be tight, for a
small enough ball. By compactness all minimizers approach z₀.
An extreme minimizer gives a nearby vertex of C(d). Both signs
remain active since neither old list alone spans. Here we start
sufficiently far out that z₀ is neither 0 nor d₀. This argument
also gives the unbounded sequence for a residual set of lengths
by intersecting the dense open sets obtained for the separate
norm bounds.

Take any vertex with both signs active, and write W₀,W₁ for
the Serre subcategories in the semistable categories at 0 and 1
for z/d generated by the corresponding active lists. Equivalently
their simple objects are the stable factors of the active modules.
The classes of each list span, even integrally, the classes of
its stable factors. For a positive active module take a
Jordan–Hölder filtration in the semistable category. Every
successive quotient of the original module by a term in the
filtration belongs to t and has z-value zero, so is filtered by
positive active labels. Subtract consecutive classes. The dual
argument uses submodules for the negative list.

At vertices tending to infinity with d bounded, all stable factors
in these two subcategories also become long. In fact a bounded
composition vector with semistability along a subsequence would
give a finite nonzero semistable at a limiting strict separator,
by passing to a fixed set of submodule vectors among finitely
many possibilities. This is impossible by the torsion decomposition.
Moreover they lie in K for d in a compact set of positive lengths.
Indeed the limiting strict separator is negative on each nonzero
submodule of the fixed N in K={}^⊥N, hence so are the two
normalized endpoint weights eventually. There can then be no
nonzero map from an endpoint semistable to N.

For such large vertices the two stable lists are semibricks
in K, so have independent classes within each list by the
[minimum model](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
For d with ℚ-linearly independent coordinates the two spans
are complementary. Their intersection is rational and is
annihilated by z and z−d, and hence by d, so it is zero.
Thus the lists total exactly n. At least one nonzero map
from a stable of W₀ to a stable of W₁ is necessary, since
otherwise they form a semibrick of size n of long bricks in K.
This last test uses the stable factors, where the automatic
vanishing from t to f is no longer available.
