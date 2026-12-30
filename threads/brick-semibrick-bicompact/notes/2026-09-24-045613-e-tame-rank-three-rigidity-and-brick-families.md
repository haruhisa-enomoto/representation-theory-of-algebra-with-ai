# E-tame rank-three rigidity and fixed-dimension brick families

Date: 2026-09-24T04:56:13+09:00
Agent: /root
Status: proved/agent

Let A be finite-dimensional over an algebraically closed field k, in
arbitrary characteristic. A brick B is ordinarily rigid when
Ext^1_A(B,B)=0. We count modules up to isomorphism.

## Positive consequences of the wall theorem

Assume A is E-tame and the nonconvex mutation walls of its two-term
silting g-fan span only finitely many hyperplanes. Here a wall is
nonconvex when its exchange triangle has at least three indecomposable
middle summands, counting multiplicities. E-tameness means that the
generic two-presentation invariant E(gamma,gamma) is zero for every
integral projective Grothendieck class gamma; it does not mean that
every such class is rigid.

If A is brick-infinite, then:

1. A admits infinitely many pairwise Hom-orthogonal, ordinarily
   nonrigid bricks of a single dimension vector.
2. A admits a generic grain: an infinite-dimensional endofinite
   indecomposable pure-injective G with Ext^1_A(cogen G,G)=0.

In particular, brick BT2 and ordinary rigid-brick finiteness hold
for this class. The class includes the E-tame pairwise g-convex
algebras. A grain is not being asserted to have a division
endomorphism ring, so assertion 2 is not by itself a generic-brick
statement.

There is also a rank-three consequence with no wall condition in
its hypothesis:

**Corollary.** If A is E-tame, has at most three simple-module
isomorphism classes, and has only finitely many ordinarily nonrigid
bricks, then A is brick-finite.

No numerical bound on the number of bricks in rank three is claimed.
The unconditional two-simple bound remains the stronger quantitative
result in that smaller rank.

## Proof of the fixed-dimension and large-module assertions

The [finite-direction wall theorem](2026-09-23-184522-finitely-many-nonconvex-wall-directions.md)
states that integral completeness of the g-fan, together with the
finite-hyperplane hypothesis, forces brick finiteness. Its
contrapositive supplies an integral class gamma outside the fan when
A is brick-infinite. Thus gamma is nonrigid as a presentation class.

E-tameness makes gamma tame. Pfeifer's theorem, in the form checked in
the [fixed-dimension note](2026-09-23-210846-e-tame-generic-grains-yield-bounded-dimension-brick-families.md),
then supplies infinitely many pairwise Hom-orthogonal bricks of one
fixed dimension vector d. Only tameness of the chosen nonrigid class
is used at this step.

There are only finitely many ordinarily rigid modules of dimension
vector d. Indeed rigidity makes the orbit open in the representation
variety, by the tangent-space description of Ext^1. Each such orbit
is irreducible and its closure is an irreducible component. Distinct
open orbits cannot have the same component, since two nonempty open
subsets of an irreducible variety intersect. There are only finitely
many components. Removing these finitely many rigid members leaves
the infinite Hom-orthogonal family in assertion 1. This uses the
implication from rigidity to openness, without its invalid converse.

The [tame-presentation extraction theorem](2026-09-23-214309-tame-nonrigid-presentation-classes-produce-generic-grains.md)
applies to gamma and gives assertion 2. That argument constructs
finite modules with pairwise tau-inverse orthogonality and uniformly
bounded endolength, then extracts a generic grain in their Ziegler
boundary. It does not extract from an arbitrary cosilting boundary.

## Proof of the rank-three corollary

Suppose only finitely many bricks are nonrigid. The open-orbit
argument just given makes A brick-discrete: it has only finitely
many bricks of each fixed dimension.

In a brick-discrete algebra, mutation at an ordinarily rigid brick
has all its c-vector coefficients zero or one. The
[rank-three wall calculation](2026-09-23-184522-finitely-many-nonconvex-wall-directions.md)
identifies these with the nonnegative coefficients in the g-vector
wall relation. There are at most two other ray generators when A
has at most three simples, so their sum is at most two.

Consequently every nonconvex wall is labelled by one of the finitely
many nonrigid bricks. The wall spans the hyperplane perpendicular to
its label's dimension vector. There are only finitely many such
hyperplanes, and the theorem above applies. Brick infinitude would
produce infinitely many nonrigid bricks of one dimension, contradicting
the hypothesis. This proves the corollary.

## Exact remaining cases

In arbitrary rank, cofinite ordinary rigidity excludes every tame
nonrigid integral presentation class, by Pfeifer's construction and
the open-orbit argument. Thus each integral class outside the fan,
if any, has E(gamma,gamma)>0.

For a three-simple brick-infinite algebra with cofinite ordinary
rigidity, the wall theorem supplies at least one missing integral
class. Therefore such an algebra must fail E-tameness, and all its
missing integral classes must have strictly positive generic
self-E invariant. Neither exclusion of this remaining case nor
control of all nonconvex wall directions in higher rank is proved
here. These are restricted positive results and settle none of the
eight unrestricted campaign targets.

## Evidence audit

- The geometric input is the agent proof in the linked wall note and
  its [convex-height predecessor](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md).
  The reduction of integral completeness, finite complete quotient
  stars, continuity at uncovered points, and the local linear growth
  argument were reread for this application.
- Calvin Pfeifer, *Remarks on tau-tilted versions of the second
  Brauer--Thrall Conjecture*, [arXiv:2308.09576v1](https://arxiv.org/abs/2308.09576v1),
  `source/taubrauerthrall.tex`, lines 209--216 set the field and module
  conventions; lines 597--656 and 778--823 give the presentation and
  E-tame translations; lines 984--1092 give the fixed-dimension,
  pairwise Hom-orthogonal quotient construction. The last construction
  was reread. No characteristic-zero assumption is used.
- The grain-extraction input has its exact source and convention
  checks in the linked tame-presentation note. Its bounded family
  and extraction argument were reread; a generic grain is kept
  distinct from a generic brick.
- Kaveh Mousavand and Charles Paquette, *Geometric interactions between
  bricks and tau-rigidity*, arXiv:2311.14863v3,
  `source/Third_Version__Dec_2025_.tex`, lines 1277--1282 prove the
  E-tame result for cofinite tau-rigidity. This does not already supply
  the ordinary-rigidity corollary above. The present assertions are
  consequences of the indicated existing inputs, without a claim of
  independent novelty for Pfeifer's family construction.

## Canonical implications

Extend Claim 137 by the E-tame fixed-dimension and generic-grain
consequences and the ordinary-rigidity corollary in rank three.
The overview cites that claim rather than duplicating it in its
rank-two quantitative entry. The full positive-proof goal stays
active. There is no computation or data output.
