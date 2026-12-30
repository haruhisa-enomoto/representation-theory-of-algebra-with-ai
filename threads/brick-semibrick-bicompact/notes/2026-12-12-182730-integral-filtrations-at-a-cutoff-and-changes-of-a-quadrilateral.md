# Integral filtrations at a cutoff and changes of a quadrilateral

Date: 2026-12-12T18:27:30+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the notation and hypotheses of the
[length cutoff](2026-12-12-181957-sign-cones-for-a-length-cutoff-and-the-first-surviving-modules.md).
Thus θ strictly separates (t,f), the retained relative simples are
all those through one length d≥1 and possibly some of the next length,
and P,N are the two sets of maxima. Let L and F be their torsion and
torsion-free closures.

## An integral strengthening in every rank

Every retained t-label and every shift by one of a retained f-label
is filtered by

    { P : P∈P } ∪ { N[1] : N∈N }                                  (1)

in the heart f[1]*t. In fact the same holds in the heart of any
torsion pair (u,v) with L⊆u and F⊆v. The extension closure of (1)
is exactly F[1]*L and is closed under images in every such heart.

For the first assertion use induction over the finite set of values
of the additive function θ on the signed retained labels. It is
strictly positive. A nonmaximal t-label D is a quotient of some P
by a nonzero shorter K in f. The sequence

    0 → P → D → K[1] → 0

is exact in every indicated heart. K is filtered in f by shorter
retained f-labels, and P and all the shifts of those factors have
strictly smaller θ-value than D. The argument for a nonmaximal
f-label uses its embedding in a negative maximum. This proves the
induction. All quotients of positive maxima have retained t-relative
filtrations, including at a partial tied length. All submodules of
negative maxima have the dual property. By generation this gives
the assertion on the extension closure, since F[1]*L is itself
extension closed by ordinary cohomology. The image assertion follows
because the degree −1 cohomology of the image is a submodule of that
of the target and its degree zero cohomology a quotient of that of the
source.

Consequently the signed classes [P],−[N] generate the integral
composition lattice as a group, since the ordinary simples are
retained. Every vector of an object in F[1]*L is a nonnegative
integral combination. In particular whenever the cone has n facets
the classes form a unimodular basis. This removes the unimodularity
hypothesis for every triangular step of the rank-three calculation.

There is an integral test for any first omitted label X admitting maps

    N → X → P,           N∈N, P∈P,

both nonzero. The two vectors [P]−[X] and [X]−[N] are nonzero sums
from (1), by the signs of the kernel and cokernel in the cutoff
theorem. They split the vector [P]−[N] in the semigroup. If this
last vector has only its indicated expression, then [X]=[P]+[N].
Indeed the other assignment gives [X]=0. In this case X actually
is an extension of P by N. The kernel of X→P is in f with class
[N]. The equal-class Hom property gives a nonzero map from N to
the kernel, necessarily an isomorphism.

## The four-facet case

In rank three a quadrilateral has two maxima of each sign. They can
be named P,Q on the positive side and B,N on the negative side so
that the unique primitive integral relation is

    a x + b h = c y + e z,                                        (2)

where x=[P], h=−[B], y=[Q], z=−[N] and all four coefficients are
strictly positive. Indeed all four generate extreme rays of a
pointed three-dimensional cone, so a relation must have two nonzero
terms on each side. A relation separating the positive from the
negative labels is impossible by ordinary length. Moreover there
are maps B→P and N→Q, both nonzero. Apply the equal-class Hom property
in both directions to Pᵃ⊕Nᵉ and Qᶜ⊕Bᵇ, using the two semibricks and
Hom(t,f)=0.

Every first omitted X admits such maps through it for some pair of
maxima, by the cutoff theorem. If the pair is P,N or Q,B, the
integral test always forces the ordinary extension. Indeed (2) and
its multiples cannot be applied to the indicated sum x+z or y+h
while leaving all coefficients nonnegative. For P,B it likewise
forces an extension unless a=b=1. The same holds for Q,N unless
c=e=1. Thus, unless one side of (2) has both coefficients one,
every step adds a label which is an extension of two current maxima.
If a=b=1, for maps B→X→P, either X is an extension of P by B or

    [X]=[P]−i[Q]+j[N],        0≤i≤c,   0≤j≤e,                     (3)

with integral i,j. These are the ways to split c y+e z, the only
other possible expression for x+h. The rule for c=e=1 is symmetric.

Here are restrictions on evolution through quadrilaterals. At an
extension step X of P by N using the pair x,z, if X is positive,
P is removed. If the result is still a quadrilateral, the new
relation has coefficient e−a in place of e. Indeed substitute
x=[X]+z in (2). The new coefficient must be positive because
all four remaining generators are extreme. It is already a primitive
relation since subtraction does not change the common divisor.
If X is negative, replace a by a−e by the same argument. The
pair Q,B gives the analogous subtractions. In (3), if X is positive
and a quadrilateral remains, the new coefficients on the right are
c−i,e−j. If X is negative and a quadrilateral remains, they are
i,j. Each decreases the sum of the coefficients strictly, since
the end assignments [X]=[P] and [X]=[B] are excluded by length.

The only remaining steps preserving the quadrilateral are ordinary
extensions between the two members of one side of (2), i.e. of
P by B or of Q by N. For the former a positive update replaces b
by b+a and a negative update replaces a by a+b. Throughout such
updates on either side the two rational planes spanned respectively
by x,h and y,z stay fixed. In particular no infinite tail consists
only of these updates, as we show next.

## Obstruction to two independent sequences of additions

Suppose such an infinite tail exists at a non-functorially finite
rank-three cut. All four positions grow without bound. Indeed every
fixed f-label embeds in every sufficiently long f-relative simple,
by the [cofinality argument](2026-12-12-180544-the-order-on-relative-simples-and-filtrations-at-the-two-components.md).
The t-side is dual. Both sides have unbounded labels. Thus no fixed
label can stay maximal indefinitely.

The planes spanned by the two pairs are distinct and rational.
Each meets the plane annihilated by θ in a line. The lines are
distinct because θ has rationally independent coordinates. By the
[common face theorem](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md)
the normalized classes of the two positions of each pair tend to the
same point of J. These are distinct points for the two pairs and
the only possible limits of all the relative simples. They must be
the two endpoints of J, since the normalized classes in each of t
and f are convex combinations of relative-simple classes, with the
contribution of any bounded lengths vanishing on approaching J.

Two relative simples on the two different planes of this tail with
comparable and sufficiently large lengths are Hom-orthogonal. More
precisely take any fixed factor C≥1 bounding both ratios of lengths.
Otherwise take a sequence and pass to a subsequence with a fixed
map type. For a monomorphism the normalized class of the larger
object is a convex combination of that of the smaller and that
of its cokernel. The smaller contributes at least 1/C. If the
remainder fraction tends to zero, this already contradicts the two
distinct limits. Otherwise its limit after a further subsequence
is in J, since the cokernel is in t and its normalized θ-value tends
to zero. This contradicts extremality. The epimorphism case uses
the kernel in f instead. Here a nonzero map of relative simples is
always monic or epic. In the cross case a proper nonzero image
of both types would be in t and f.

On one plane take a late step replacing the shorter member of its
pair by an extension of the two members. Such steps occur infinitely
often since both positions grow without bound. The resulting lengths
are in [R,2R] for R the larger old length. On the other plane there
is a label of length in [R,2R], since its successive maxima grow by
at most a factor of two. This one label is orthogonal to both members
of the first pair. All further labels on the first plane are obtained
by iterated extensions of the pair and remain orthogonal to that
fixed label. This contradicts cofinality on its own torsion side.

Thus an infinite tail of quadrilaterals needs infinitely many strict
decreases of the coefficient sum of (2), and also infinitely many
increases. These constraints do not show that the procedure stops.
