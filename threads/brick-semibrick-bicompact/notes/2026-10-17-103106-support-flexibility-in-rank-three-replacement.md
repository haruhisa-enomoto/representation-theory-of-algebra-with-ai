# Support flexibility in the rank-three replacement problem

Date: 2026-10-17T10:31:06+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Let A be basic finite-dimensional over an algebraically closed field of
arbitrary characteristic, with three simple classes, and assume U(A).
Use finite left modules and composition-multiplicity dimension vectors.
A module is sincere if every simple occurs as a composition factor.

## The remaining failing pairs are sincere on both sides

Every two-element semibrick with a nonsincere member is stable for a common
integral weight and is left and right finite. Consequently a two-element
semibrick failing these properties consists of two sincere nonsimple bricks.
This sharpens the working location of the obstruction; it is a consequence
of the existing rank-two and relative-instability results, not a resolution
of the finite-size target.

If a member is an ordinary simple, the assertion is already covered by
[relative instability](../../brick-conjectures/notes/2026-09-29-055805-relative-instability-and-large-semibricks.md).
Suppose instead that B is nonsimple and nonsincere. A brick supported at
only one vertex is ordinary simple, so its support I has exactly two vertices.
Let C be the other member, and let j be the omitted vertex.

The support quotient A_I=A/Ae_jA inherits U. The rank-two theorem makes B
stable for an integral weight eta on I. C cannot also be supported on I:
otherwise {B,C} would be a two-element semibrick over A_I other than its
ordinary simples. Thus d_j(C)>0.

Extend eta to an integral weight on A by setting

    theta_i=d_j(C) eta_i     (i in I),
    theta_j=-sum_(i in I) eta_i d_i(C).

Then theta(B)=theta(C)=0, and B remains theta-stable because its submodules
are supported on I. If C were not theta-stable, relative instability would
produce bricks X subset C and C ->> Y such that {B,X,Y} is a semibrick.
It contains the nonsimple B, contradicting U. Hence C is theta-stable too.
The pair is maximal under U, so the inherited maximal-semibrick criterion
gives left and right finiteness.

For comparison, there is also a finiteness-only route. Modules supported on
I form an extension-closed Serre subcategory. Their torsion and torsion-free
closures are unchanged by inflation from A_I. Finite generators and
cogenerators supplied by the rank-two theorem consequently remain finite
in A. The existing (n-1)-element theorem then applies to the singleton {B}.
This transport uses the support quotient, not an arbitrary annihilator
quotient; extension closure would need a separate check for the latter.

## A useful numerical obstruction for the sincere case

Let {B_1,B_2} be a two-element semibrick of nonsimple modules under U.
It is maximal. Its combined top and socle supports are disjoint: an overlap
would give a nonzero map through that ordinary simple, either between the
two members or a nonscalar endomorphism of one nonsimple member. Together
these supports cover all vertices, since an omitted ordinary simple would
be a third Hom-orthogonal member.

Thus one side of the top--socle partition has one vertex and the other has
two. By duality, consider the common-top case, with that top vertex labelled
1 and the combined socle support {2,3}. Write

    dimvec B_i=(a_i,b_i,c_i),      a_i>0.

Any common stability weight must have theta_2<0 and theta_3<0, because each
of S_2,S_3 embeds in at least one member. Put x=-theta_2>0, y=-theta_3>0.
The two zero-weight equations imply

    (b_1/a_1-b_2/a_2)x+(c_1/a_1-c_2/a_2)y=0.              (1)

There is a positive solution x,y precisely when the two displayed
differences have opposite signs or both vanish. In particular strict
componentwise dominance of the normalized old dimensions, including an
inequality in just one coordinate, rules out a common stability weight.
This is only a necessary condition: satisfying (1) does not check the other
proper submodules.

The nonsincere case above is already resolved without assuming (1): U and
relative instability force the resulting common weight, and hence impose
the necessary signs automatically. The unresolved case consists of sincere
members, where there is no unused coordinate on which to adjust a weight.
No inequality (1) for that case has yet been deduced from U.

## Dependencies and canonical implications

Dependencies are Claims 58 and 65 at their recorded proved/agent levels:
quotient descent, the rank-two stability theorem, relative instability
preserving stable members, and the maximal-semibrick stability criterion.
No independent audit is performed here.

Use this support reduction with the [two-layer endpoint discriminator](2026-10-17-102325-two-layer-endpoint-homs-and-semibrick-replacement.md).
A rank-three failing pair must be sincere on both sides; in a genuine
two-layer cut its nonzero endpoint maps must also avoid the aligned pattern
that would produce an infinite semibrick. These are restrictions on possible
failures, not proofs that the remaining configurations are impossible.
The implication from all-wide approximation to brick-finiteness is separately
open even if the remaining rank-three replacement problem were solved.
