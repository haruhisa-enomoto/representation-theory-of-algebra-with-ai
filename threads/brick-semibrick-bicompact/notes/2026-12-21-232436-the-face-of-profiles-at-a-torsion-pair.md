# The face of profiles at a torsion pair

Date: 2026-12-21T23:24:36+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over k, of rank n. Write |X|
for k-dimension and hom for dimension of Hom. Use finite left modules
and the [compact space of profiles](../../representation-at-infinity/notes/2026-12-20-145434-translation-on-limits-of-hom-dimensions.md)
C(A), the pointwise closure of

    h_X(M) = hom(M,X)/|X|       (X≠0).

Write hᵒ(M) for the outgoing coordinate, given on h_X by hom(X,M)/|X|.
It is continuous affine by taking an injective copresentation of M,
dualizing the Hom calculation and using the corresponding map of
projectives. More generally any coherent evaluation divided by |X|
extends continuously and affinely, by a presentation by representables.
This includes fixed Ext tests in both directions. We use nets throughout.
C(A) is compact by the coordinate bounds and convex by taking sums
with multiplicities. Write v(h) for the continuous extension of
[X]/|X|, read off from the indecomposable projectives with division
ring factors included.

For a torsion pair (t,f) define its face

    C_t = {h : h(T)=hᵒ(F)=0 for all T∈t, F∈f} ⊆ C(A).

This is a closed face by nonnegativity. The same tests on actual
arbitrary modules define the [definable core](../../large-torsion-fibers/LEDGER.md).
Here the tests are normalized and every approximating module is finite.
Write h≤h' for coordinatewise comparison on all incoming Hom tests.
This is equivalent to comparison on all outgoing tests. Indeed the
projective coordinates in such a comparison agree since their
weighted sum is one. Hence v agrees. In the copresentation formula
the two projective terms cancel on taking differences, leaving one
incoming Hom difference. Use duality for the converse. In particular
this is an antisymmetric order.

## Results for E-finite A

1. The face is nonempty precisely when t is not functorially finite.
   In that case it contains limits of bricks of each sign from the
   [label construction](2026-12-21-232232-filtrations-and-moving-hom-at-any-strictly-separated-pair.md).
   This first assertion needs no separator.
2. Suppose θ strictly separates (t,f). Then C_t is exposed by the
   normalized deficit of the submodule polytope in the following sense.
   The nonnegative functional exposing it is

       w_θ(X) = (2 max_{U⊆X} θ[U] − θ[X])/|X|.

   This is the sum of the two deficits from 0 and [X] to the
   supporting hyperplane, expressed in weight units. It is not
   the difference of the maximum and minimum of θ. For any
   approximating nets X,Y tending to this face,

       hom(X,Y) / (|X||Y|) → 0.

   Either the same or independently varying indices are allowed.
   Over algebraically closed k the same holds for Ext¹.
   Thus C_t lies in the zero set Z(A) of the
   [least limiting endomorphism density](../../representation-at-infinity/notes/2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md).
   In fact every approximation there has vanishing density.
3. At a nonempty strictly separated face there is a canonical finite
   set E_t of at most 2n−2 points. Its members are exactly the
   extreme points of C_t maximal for ≤. Each is a limit of positive
   labels and also a limit of negative labels, in both cases of
   growing dimension. Every h∈C_t satisfies

       h ≤ Σ_{e∈E_t} λ_e e,       λ_e ≥ 0,     Σ λ_e = 1.

   In particular the maximum of *every* continuous increasing convex
   function on C_t is attained on this same list. The normalized
   composition vectors form the polytope conv v(E_t). The assertion
   concerns domination. It leaves room for other extreme points of C_t.

## Finite approximations and exposure

If t=Fac M with f=Sub N for finite M,N, then for every X

    |tX| ≤ |M| hom(M,X),        |X/tX| ≤ |N| hom(X,N).

Use evaluation on the torsion subobject and coevaluation on the
quotient. This excludes C_t. If t is not functorially finite, the
positive labels are unbounded in dimension. Otherwise there are
finitely many by Claim 10, and they generate t by ordinary filtrations,
contradicting functorial finiteness of compact torsion classes.
Likewise for negative labels. Along positive labels growing in
dimension the two tests eventually vanish for each fixed T,F by
epicity and orthogonality. Dualize for negative labels and take
cluster profiles. Their limits are on the indecomposable boundary.

Now assume strict separation. The maximizing submodule in w_θ
is tX. Indeed every nonzero quotient of tX has positive weight,
and every nonzero submodule of X/tX has negative weight. Thus
w_θ(X)=(p(tX)+p(X/tX))/|X| with p=|θ|.
For continuity first take integral projective weights g. Let M_g
be the cokernel of a presilting differential of class g, available
by E-finiteness. Then

    max_{U⊆X} g[U] = hom(M_g,X).

The projective pairing bounds the left by the right. For equality
take the trace of M_g in X, which receives all the maps and has
zero Hom to the translated module including any injective decoration.
See the [all-field support formula, §5](2026-11-27-031433-rigid-modules-in-shrinking-torsion-intervals-over-every-field.md).
Rational rescaling and uniform approximation of θ give a continuous
affine functional, since the normalized submodule vectors are bounded.
The same argument gives the normalized support function for *any*
real weight.

For fixed T∈t, all nonzero quotients have weight per dimension at
least some δ>0. This bound persists on sums of their images and
hence on the trace of T in X. The trace is inside tX with torsion
quotient. Therefore

    hom(T,X) ≤ |T| p(tX)/δ.

The dual bound uses F∈f. Hence zero deficit implies the face tests.

Conversely fix r>0 and take the endpoints L,V with partners G,F
of the [filtration theorem](2026-12-21-232232-filtrations-and-moving-hom-at-any-strictly-separated-pair.md).
For any net tending to C_t we have

    |LX| + |X/VX| = o(|X|).

Indeed use finite generators for L and cogenerators for F as above.
Here tending to a face means that every cluster profile belongs to
the face, equivalently all its defining vanishing tests tend to zero.
Replace X by VX/LX∈V∩G. All fixed normalized Hom coordinates change
by o(1), even uniformly over tests divided by their own dimension.
For a submodule or quotient change of size d, the long exact sequences
bound the change in either Hom dimension against Z by C d |Z| for a
constant depending only on A. Use a free cover for first extensions.
For Ext¹ the same bound follows by going one term further.
Changing the normalizing denominator makes another o(1) error.
On V∩G the deficit is at most r by the ordinary label filtrations
of the two parts. This proves exposure by letting r decrease.
The same replacements in *both* arguments and the two moving
estimates of the filtration theorem prove assertion 2.

In particular C_t is the intersection over r of the closures of
the profiles of V∩G. For the reverse inclusion every fixed T∈t
eventually belongs to L and every fixed F₀∈f eventually belongs to F.
For a nonempty face the two endpoint estimates also give, for
arbitrary nonzero X,Y and suitable constants depending on r,

    hom(X,Y)/(|X||Y|) ≤ 1/m(r) + |X/VX|/|X| + |LY|/|Y|.

This follows by restriction to VX and projection modulo LY.
The two errors are bounded by constant multiples of individual
outgoing and incoming coordinates, respectively.

## A finite list of maximal profiles

For r decreasing to zero let B₁(r),…,B_s(r) be the two lists in
the filtration theorem taken together. They are separately semibricks,
and none of their members is an ordinary simple for r small.
Thus s≤2n−2 by uniqueness of the n-element semibrick. Pass to
a subnet with constant s and convergent profiles in every position.
Write e₁,…,e_s for the limits. All are in C_t by cofinality.

Every h∈C_t is dominated by a convex combination of this list.
In fact for each fixed r, ordinary Hom is subadditive along
filtrations, so each profile in V∩G is dominated by a mixture of
the h_{B_i(r)} with coefficients given by total dimension fractions.
By closedness of the order and compactness of the finite simplex,
the same holds for h. Pass to a subnet of coefficients along the
chosen r. All comparisons hold simultaneously on every coordinate.

Choose an inclusion-minimal sublist with this domination property
and remove repetitions. Each entry e is maximal. Otherwise a point
strictly above e is itself dominated by a mixture. Move the e-term
to the left and divide by its missing coefficient, which is positive.
Then e can be omitted. Each entry is extreme in the entire face.
Indeed in a proper convex decomposition of e, replace both terms
by dominating mixtures. Equality holds by maximality. Minimality
forces both mixtures to be concentrated at e and hence both terms
to equal e. Conversely every maximal extreme point must occur,
by applying the domination property to it. This proves canonicity
and shows that every choice of a convergent tuple contains E_t.

## Both signs give every member of E_t

Suppose a member e occurs as a limit of positive labels. For each
fixed r, every sufficiently long such label D is retained and
surjects onto some positive generator P at r. Its kernel is in f
of weight magnitude ≤r. The kernel is filtered by retained negative
labels, and |P| is bounded at fixed r. Hence e is dominated by
a point in the closed convex hull of the profiles of negative
labels of p≤r, by taking cluster points of their dimension-weighted
mixtures. As r decreases any cluster point of these dominators
belongs to C_t and thus equals e by maximality.

For precision, e belongs to the closed convex hull of the cluster
profiles of growing negative labels. A continuous linear functional
separating it from this hull would have the same strict upper bound
on all sufficiently small-p negative labels by compactness, which
is impossible. Since e is extreme, it belongs to the compact set of
cluster profiles itself. Here is an elementary justification. Otherwise
cover that compact set by finitely many coordinate half-spaces each
with closure excluding e. In approximating finite mixtures group
the points by the first half-space containing them. Pass to limits
of the total coefficients and of the normalized group mixtures.
Every group of positive limiting weight gives a point different
from e, contrary to extremality. Dualize to go from negative to
positive. This proves assertion 3.

## A finite-dimensional projection

For real weights u the normalized submodule support is increasing
for ≤ by its realization as an incoming Hom test and uniform limits.
Consequently every point on the face has a normalized limiting
submodule polytope contained in a Minkowski combination of those
at E_t with the same full vector. Here polytope at a limit is
understood as a compact convex body, possibly nonpolyhedral.
The support functions converge uniformly on compact sets by their
common Lipschitz bound, so this description is intrinsic.
The same coefficients work simultaneously for every direction
and for every incoming and outgoing Hom test.
