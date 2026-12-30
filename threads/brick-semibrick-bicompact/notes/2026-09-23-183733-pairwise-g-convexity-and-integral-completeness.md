# Pairwise g-convexity turns integral completeness into finiteness

Date: 2026-09-23T18:37:33+09:00
Agent: /root
Status: proved/agent

Let A be a finite-dimensional algebra over an algebraically closed field
of arbitrary characteristic. Write L=K_0(proj A), V=L tensor_Z R and
Sigma(A) for its two-term silting g-fan. Integral completeness means
L is contained in the support of Sigma(A); equivalently every rational
point is contained in that support.

Call A pairwise g-convex if the middle term in each exchange triangle
between adjacent two-term silting objects has at most two indecomposable
summands, counting multiplicities. This is the definition of
Aoki--Higashitani--Iyama--Kase--Mizuno.

## Result and scope

**Theorem.** If A is pairwise g-convex and integrally complete, then A
is tau-tilting finite, equivalently brick-finite.

Consequently Demonet's integral-point conjecture holds for pairwise
g-convex algebras. Combining this with Asai's construction of an infinite
semibrick from an integral point outside the fan proves Enomoto's
conjecture, and therefore the all-wide approximation implication, in
this class too.

The extra mutation bound is essential to the argument below and has
not been deduced for general algebras satisfying any campaign hypothesis.
This does not settle a full campaign node. The geometric proof and
integral-completeness implication themselves work over arbitrary fields;
the stated scope suffices for the campaign.

## Integral completeness passes to Jasso reduction

Fix a nonzero basic two-term presilting object U and let B be its Jasso
reduction algebra. Its rank is rank(A)-|U|. The quotient of the g-fan
at C(U) is isomorphic, as a lattice fan, to Sigma(B).

Here is a check of the less immediate completeness assertion. Use Asai's
open cone N_U of weights whose numerical torsion pairs lie in the
interval prescribed by U. It contains C^+(U), the relative interior
of C(U), and there is a rational surjective linear map

    pi:V -> K_0(proj B)_R

with kernel R C(U). Inside N_U, two weights are TF-equivalent exactly
when their images are TF-equivalent. Here TF-equivalent means that their
two numerical torsion classes agree. Each C^+(W), for W presilting, is
one entire TF-equivalence class.

Take a rational vector beta in the target, choose a rational lift v,
and take a sufficiently small positive rational epsilon. Then

    theta=[U]+epsilon v belongs to N_U.

If A is integrally complete, theta lies in C^+(W) for some W.
The cone N_U is specified by finitely many strict homogeneous linear
inequalities. Thus theta+t[U] lies in N_U for every t>=0 and has the
same pi-image as theta. It is TF-equivalent to theta and therefore
lies in C^+(W). Taking a rescaled limit as t tends to infinity gives

    [U] belongs to C(W).

Since [U] is in C^+(U), the fan intersection property forces C(U)
to be a face of C(W). Thus W contains U as a direct summand.
The reduction correspondence now gives

    epsilon beta=pi(theta) belongs to the support of Sigma(B).

This proves integral completeness of B. No assertion that a rationally
complete fan is already complete over R has been used.

Pairwise g-convexity also passes to B. Indeed an adjacent pair of maximal
cones of Sigma(B) lifts to an adjacent pair of maximal cones containing
C(U). In a primitive lattice basis their wall relation is

    v+v'=sum_j a_j w_j,   a_j nonnegative integers,
    sum_j a_j <= 2.                                      (1)

Projecting to L/(L intersect R C(U)) deletes the terms belonging to U.
The remaining ray vectors are primitive, since they are part of a
quotient lattice basis. Their coefficients still have sum at most two.
This is precisely pairwise convexity of the reduced fan.

## A geometric lemma

Let Sigma be a nonsingular, pure n-dimensional lattice fan such that:

1. Each cone is contained in a coordinate orthant.
2. Each nonzero cone has a finite complete quotient star.
3. For adjacent maximal cones the primitive ray generators satisfy (1).

Suppose its support contains every lattice point. Then Sigma is finite.

Define h on the support to be linear on each cone, with value one on
each primitive ray generator. Thus, if x=sum_i b_i v_i in a cone,
with b_i>=0, set

    h(x)=sum_i b_i.

This is well-defined on common faces. Put h(x)=0 outside the support.
Sign coherence gives the useful global estimate

    ||x||_1=sum_i b_i ||v_i||_1,   0<=h(x)<=||x||_1.        (2)

For a nonzero covered lattice point z, nonsingularity gives nonnegative
integral coordinates b_i in a maximal cone, and hence

    h(z) is a positive integer.                           (3)

### Continuity at the missing directions

The finite complete quotient star of a nonzero face sigma makes the
finite union of cones containing sigma a neighborhood of each point
of C^+(sigma). To see this directly, write such a point with strictly
positive coefficients on the rays of sigma. Nearby transverse vectors
belong to some cone of the complete quotient fan; because that fan is
finite, their lifts have coefficients bounded by a fixed multiple of
their norm. The residual component parallel to sigma is small and
preserves the original positive coefficients. Hence h is locally a
finite piecewise-linear function at every nonzero covered point.

Now let x_m be covered points tending to an uncovered point x, and
choose maximal cones sigma_m containing x_m. The least norm of a
primitive ray of sigma_m tends to infinity. Otherwise a subsequence
uses one fixed ray, since bounded sets contain only finitely many
lattice vectors. That ray has only finitely many containing cones by
hypothesis 2. A finite union of their closed cones would contain x,
a contradiction.

By sign coherence,

    h(x_m) <= ||x_m||_1 /
              min{||v||_1:v a primitive ray of sigma_m},

which tends to zero. This proves continuity at uncovered points.
Estimate (2) proves continuity at zero as well.

### Convexity of the extension

On a neighborhood of a nonzero covered point there are finitely many
linear pieces. At an adjacent pair, let f be the linear form taking
value one on the generators of the first cone. Relation (1) gives

    f(v')=sum_j a_j-1 <= 1=h(v').

Thus the function bends convexly across each wall. A generic line
segment in the neighborhood crosses only codimension-one walls,
so its slopes are nondecreasing. Approximation handles segments through
lower-dimensional faces. Hence h is locally convex wherever h>0.

A continuous nonnegative function that is locally convex wherever it
is positive is convex on all of R^n. For completeness, restrict to any
compact line segment and subtract the affine interpolation of the two
endpoint values. If the resulting function were positive somewhere,
a component of its positive set would have zero values at its two
endpoints. On that component the original function is positive
(the affine interpolation is nonnegative), so the difference is locally
convex, hence convex on the interval. Its zero endpoint values exclude
positivity in between. This contradiction proves the assertion.

Therefore h is globally convex and positively homogeneous.

### The unit sublevel is bounded

The closed convex set K={x:h(x)<=1} contains a neighborhood of zero,
by (2). It contains no nonzero lattice point in its interior, by (3).
Indeed if h(z)=1 and z!=0, the points (1+epsilon)z leave K while
approaching z; thus any interior lattice point would have h(z)<1.

Suppose K were unbounded. Choose x_m in K with norms tending to
infinity and pass to a subsequence with x_m/||x_m|| tending to a
unit vector u. Closedness and convexity show that t u belongs to K
for every t>=0. If an open ball of radius 2 delta about zero lies in
K, midpoint convexity gives

    t u + open_ball(delta) contained in K   for every t>=0.

There is a nonzero lattice point within distance delta of this ray.
For an elementary proof choose L>2 delta, and apply the pigeonhole
principle to sufficiently many points j L u modulo Z^n in a partition
into cubes of diameter less than delta. Subtract two points in one
cube. This gives ||m L u-z||<delta for an integer m>=1 and a lattice
point z. The choice of L ensures z!=0. This point lies in the displayed
open ball, hence in the interior of K, a contradiction.

Thus K is bounded. Every primitive ray generator v lies in K,
since h(v)=1. There are only finitely many such lattice vectors,
and therefore only finitely many cones. This proves the lemma.

## Induction proving the theorem

Induct on the number n of simple classes. Rank zero is immediate.
Suppose A satisfies pairwise g-convexity and integral completeness.
For every nonzero presilting U, its reduction B has smaller rank and
both properties, by the first part of the proof. By induction B is
tau-tilting finite, so its fan is finite and complete.

Thus Sigma(A) has a finite complete quotient star at every nonzero
cone. The other two hypotheses of the geometric lemma are sign
coherence of g-vectors and pairwise g-convexity. The lemma makes
Sigma(A) finite, completing the induction.

The induction does not presume that completeness passes to arbitrary
wide subcategories, nor that every functorially finite wide category
is a Jasso reduction. Only the indicated presilting reductions are used.

## Source and boundary audit

- Sota Asai, *The wall-chamber structures of the real Grothendieck
  groups*, [arXiv:1905.02180v2](https://arxiv.org/abs/1905.02180v2),
  source `chamber_structure_arXiv2.tex`: lines 2013--2143 establish
  that C^+(U) is a TF class; lines 2525--2597 give N_U, its openness,
  pi and TF compatibility; lines 2662--2716 give the reduction diagram.
- Toshitaka Aoki, Akihiro Higashitani, Osamu Iyama, Ryoichi Kase and
  Yuya Mizuno, *Fans and polytopes in tilting theory I: Foundations*,
  [arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4),
  source `arxiv-source.tex`: lines 1650--1665 give nonsingularity,
  purity and the finite/complete equivalence; lines 2149--2178 give
  Jasso reduction as a lattice fan quotient; lines 2256--2276 give
  sign coherence; lines 3018--3082 give the wall relation and pairwise
  g-convexity.
- The implication from an integral missing point to an infinite
  semibrick, and from an infinite semibrick to failure of all-wide
  approximation, is the previously audited implication used in
  [Claim 7](../CLAIMS.md#7-a-minimal-enomoto-counterexample-lies-in-the-faithful-irrational-accumulation-regime).
  The new assertion here is the finiteness implication proved above.
- The published finite-fan convexity criterion is not used to assume
  finiteness: its finite/complete hypothesis is supplied here by the
  induction and geometric argument. For infinite fans one must keep
  the original union of simplices distinct from its closure.
- A mutation can have three or more middle summands, even in
  brick-finite algebras. Pairwise g-convexity is an extra condition,
  not a consequence of brick finiteness or of the general conjectural
  hypotheses. No such inference enters the proof.

## Canonical implications

This supplies a global proof mechanism for Demonet and Enomoto under
an explicit mutation bound, beyond the earlier rank-two local results.
All eight unrestricted campaign targets remain unresolved. To extend
this route, one must control the nonconvex wall relations; another
verification inside the pairwise g-convex class does not remove that gap.
