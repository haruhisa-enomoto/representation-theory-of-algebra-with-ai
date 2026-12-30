# Rational planes and zero-dimensional missing directions

Date: 2026-11-10T23:55:50+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be finite-dimensional over an algebraically closed field of arbitrary
characteristic and E-finite. Coordinates on K_0(proj A) are taken in the
indecomposable-projective basis. Let Sigma be the actual two-term silting fan.

## Rational planes containing a nonnegative vector

Every rational linear subspace V of dimension at most two that contains a
nonzero nonnegative vector is covered by finitely many cones of Sigma.
There is no restriction on the number of simples of A.

For dimension one, the subspace is rational and both ray directions are
covered by E-finiteness. For dimension two, choose a nonzero integral
h>=0 in V and an integral v in V independent of h. Such h exists even if
the initially given nonnegative vector is real: the intersection of a
rational subspace with the nonnegative orthant is a rational polyhedral
cone. Let P_h be the projective object of class h, and choose rigid
two-term objects Z_+,Z_- of classes v,-v, using E-finiteness.

For either Z in {Z_+,Z_-}, the degree bounds give

    Hom(P_h,Z[1])=0,        Hom(Z,P_h[2])=0.

The bisection finite-cover theorem applied to (P_h,Z) covers
cone(h,[Z]). Applied to (Z,P_h[1]) it covers cone([Z],-h).
These four sectors cover V. Each has a finite cover by actual fan cones,
so their union gives a finite cover of V. No rigidity of P_h direct-sum Z
is assumed: only the displayed one-sided vanishing is used.

This uses the corrected finite-cover conclusion of Claim 164, not the
unjustified claim about all ambient cones meeting a sector. In rank three,
Claim 166 further makes the set of ambient cones meeting V away from zero
finite, by its finite nonzero stars and the same finite-face argument.

## Pairwise irrationality in rank three

Assume now that A has three simples. If a nonzero real vector x satisfies
x_i=q x_j for distinct i,j and q in Q, then it lies in the rational plane

    V={y: y_i=q y_j}.

This plane contains the remaining coordinate vector e_k>=0. Thus x is
covered by the preceding result. Coordinate-zero vectors are covered by
taking q=0. Therefore every missing direction has all three coordinates
nonzero and every ratio x_i/x_j, i!=j, irrational. Unlike the prior
same-sign restriction, this includes opposite-sign coordinate pairs.

A further equivalent restriction for missing x with dim_Q span{x_1,x_2,x_3}=2
is useful. Its unique rational relation c_1x_1+c_2x_2+c_3x_3=0 must have
all c_i nonzero and of the same sign. Otherwise its rational plane has a
nonzero nonnegative vector, contradicting coverage. This restriction is
not imposed on vectors with three Q-linearly independent coordinates.

## The missing set is zero-dimensional

By Claim 166, the missing set K on S^2 is closed and nowhere dense. It
avoids all coordinate great circles, so its intersection with each open
orthant is both open and closed in K; there are only finitely many such
pieces. On one orthant, the coordinate map

    x -> (x_2/x_1,x_3/x_1)

is a homeomorphism onto its image. The image of the missing set is a
subspace of (R minus Q)^2 by pairwise irrationality. The irrational line
has a clopen basis, obtained by intersecting intervals with rational
endpoints with R minus Q. Products and subspaces inherit a clopen basis.
Thus each orthant piece, and hence K, is zero-dimensional. In particular,
K is totally disconnected and contains no nonconstant continuous path.

This does not assert that K is finite, countable, or empty. A compact
zero-dimensional set can be infinite. It also does not infer finite fan
support from the density of rational points.

## Consequence for the campaign

If K is empty, the finite-neighbourhood compactness argument of Claim 166
proves brick-finiteness. The current remaining problem in rank three is
therefore to exclude a nonempty compact zero-dimensional missing set with
the arithmetic restrictions above. This is a structural reduction, not
a resolution of rank-three or unrestricted Demonet.

Dependencies: Claim 164's audited finite-cover result; Claim 166 for
finite stars and closedness. The rational-plane argument itself works in
arbitrary rank and does not depend on the finite-star deduction.
