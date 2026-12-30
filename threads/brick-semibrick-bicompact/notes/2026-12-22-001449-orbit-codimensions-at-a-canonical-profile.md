# Orbit codimensions at a canonical profile

Date: 2026-12-22T00:14:49+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra over an algebraically
closed field. Use two-term presentations d on disjoint projective
terms. Write g_d=[P⁰]−[P⁻], s_d=‖g_d‖₁, c_d(Z)=hom(coker d,Z),
and e(d)=dim Hom_K(d,d[1]). This last integer is the orbit
codimension. Indeed the stabilizer in the changes of bases is
open in the linear space of endomorphisms of the map and its
dimension is the kernel dimension of the orbit differential.

For a real class x put H_x(Z)=max_{U⊆Z} x[U]. Allow nets of
presentations with positive scales t tending to infinity and

    g_d/t → x,        c_d(Z)/t → H_x(Z)   for every fixed Z.     (1)

These are exactly the canonical limits, including the shifted
tests by the Euler identity. Define I(x) to be the set of all
possible limits of e(d)/t² with (1). No genericity of the
presentations in (1) is required.

## Three cases

For every real x, I(x) is a nonempty compact interval with left
endpoint the [stabilized pairing](2026-12-22-001014-integrality-of-the-stable-e-pairing-and-descent-of-tameness.md)
E∞(x,x). It scales quadratically. For integral g it satisfies
the following trichotomy.

| Type | I(g) |
| --- | --- |
| Rigid | {0} |
| Tame but nonrigid | [0,b] for some b≥1 |
| Wild | a closed interval contained in [1,∞) |

The second row exhibits information lost in pointwise convergence
at infinity. There are two approximating nets at the **same**
weight, one with vanishing normalized codimension and the other
with a strictly positive limit. The former converges uniformly
on module tests divided by their own dimension. The latter does
not. No change of algebra or of the composition vector of the
terms is needed, apart from common scaling.

It follows that E-tameness says that **some** approximation
with (1) has subquadratic orbit codimension at each integral
weight. E-finiteness says that **every** such approximation
does. One may use every real weight in place of every integral
weight in either statement.

## Realizing the minimum

For integral g the generic minimum of e(d)/m² on class mg tends
to E∞(g,g). It is bounded below by E(mg,mg)/m². For the reverse
bound fix p≥1 and use r independent general summands of class
pg. There are r(r−1) off-diagonal blocks of dimension E(pg,pg).
The r diagonal blocks are bounded independently of r. For
m=rp+s with 0≤s<p add any presentation of class sg, at cost
O_p(r+1). Divide by m² and take first the upper limit in m,
then the limit in p. This proves the assertion. Simultaneously
impose optimality on any given finite list of fixed modules.
The sets are dense open and the
[saturation argument](2026-12-22-001350-uniform-tests-for-generic-presentations-and-stabilized-e.md#fixed-module-saturation)
gives (1). One can even choose a sequence using the uniform
bounded-dimensional tests of that note and increasing the
bound by stages.

Rescale to rational x and approximate an arbitrary real x by
such rational weights. Pick scales large enough for the
self-dimension error and for the bounded-dimensional test errors
through dimension j to be at most 1/j after scaling on the j-th
approximation. The bounds on H_x are uniform after dividing by
test dimension. Continuity of E∞ gives the desired sequence
at x. Every other limit is at least E∞(x,x) by the mixed lower
bound and continuity.

## Why it is an interval

All possible limits lie in a compact interval by the quadratic
bound on the space of differentials. They form a closed set.
Explicitly intersect the closures of the possible values as
one imposes successively finer neighborhoods of x, finer
tolerances on increasing finite lists of tests and larger lower
bounds on t. Conversely a point of this intersection gives a
net with those constraints and limiting self dimension.

To interpolate between two limits put the two approximating
families on a common directed set. Pass to a subnet where the
sum of the two mixed dimensions divided by the product of the
scales has a limit c. If some coordinate of x vanishes, remove
all projectives at that coordinate from both families by taking
the maps on the remaining blocks. The number removed is
o(t) in each family. This changes fixed tests by o(t) and
self dimensions by o(t²), and changes the mixed dimensions by
little-o of the product of the scales. For the last two facts
use the orbit matrix, deleting its Hom blocks incident to removed
terms. The retained rows and columns give precisely the smaller
matrix and the number lost satisfies those bounds. Now all
summands have the same projective sign pattern eventually.

Take direct sums with positive integral repetitions such that
the two total scales have limiting fractions λ and 1−λ in their
sum. Such repetitions exist by rational approximation. These
presentations satisfy (1), and for the two starting limits a,b
their normalized self dimension tends to

    λ²a + λ(1−λ)c + (1−λ)²b.

The intermediate value theorem gives every value between a,b.
This also covers x=0 separately by the trivial quadratic bound.

## Rigidity and tameness

If x is in a presilting cone, write x=Σ a_i[P_i] in terms of
its distinct indecomposables. The
[simple functor tests](2026-12-21-234111-finite-presilting-summands-and-the-quotient-without-simples.md#detecting-individual-complexes)
are available without E-finiteness. The value of s_{P_i} on
d is its ordinary multiplicity of P_i, since the residue field
is k. Each such value divided by t converges to a_i by (1),
the triangle computation on coherent functors and additivity
of the canonical size on this cone. They account for all but
o(t) of the copies in the two terms, because
‖x‖₁=Σ a_i ‖[P_i]‖₁. There are no contractible summands.
The sum of these types is presilting, so the self dimension
is o(t²). This proves the first line, including for arbitrary
real points on the ordinary fan.

If g is integral tame but nonrigid, for every finite list of
module tests there is a general map d on the **original terms**
for g on which c_d agrees with H_g on the whole list. This is
(3) of the saturation note and dominance of repeated general
maps for a tame weight. Require simultaneously that e(d) have
its generic value a. It is at least one by nonrigidity.
Take t identical copies of this single map, with t an integer
going to infinity and the finite lists increasing. The limit
in (1) is canonical and e(d^{⊕t})/t²=a. On the other hand the
left endpoint is zero by tameness. The discrepancy inequalities
of the [generic test theorem](2026-12-22-001350-uniform-tests-for-generic-presentations-and-stabilized-e.md)
give the two assertions about uniform convergence. For wild
classes the integral gap supplies the last line.

For the real versions of the algebra-wide statements use
continuity of the left endpoint for E-tameness. For E-finiteness
use [Claim 143](2026-12-21-233610-testing-rigidity-in-the-limit-by-fixed-modules.md).
When x≠0 the scales there and here differ asymptotically by a
fixed positive factor. All integral tests are already included
in the real version.

## The two-arrow quiver

For two arrows from 1 to 2 take g=[P₁]−[P₂] in the forward
representation convention. A nonzero column of two scalars
presents the representation of dimensions (1,1) obtained by
killing its line in the two-dimensional space at 2. For two
such maps the image in the degree-one quotient calculation
is the span of their two columns, since both endomorphism
corners are k. Thus the mixed dimension for distinct lines
is zero, the self dimension for a nonzero column is one and
the zero column has self dimension two. This gives the middle
row. The method of identical repetitions is essential here.
Repeating independent general lines instead gives normalized
self dimension tending to zero.
