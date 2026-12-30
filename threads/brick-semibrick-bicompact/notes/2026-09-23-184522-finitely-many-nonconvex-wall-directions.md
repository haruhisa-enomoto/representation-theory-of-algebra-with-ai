# Finitely many nonconvex wall directions suffice

Date: 2026-09-23T18:45:22+09:00
Agent: /root
Status: proved/agent

This strengthens the [convex-height theorem](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md).
Use its notation for the g-fan, integral completeness, quotient stars and
the continuous function h that has value one on primitive ray generators.

Let A be finite-dimensional over an algebraically closed field of arbitrary
characteristic. Call a mutation wall nonconvex if its exchange triangle
has at least three indecomposable middle summands, counting multiplicities.
Equivalently its adjacent primitive-ray relation is

    v+v'=sum_j a_j w_j,  a_j>=0,  sum_j a_j>2.

The direction of a wall means its linear span, a hyperplane through zero;
several walls can have the same direction.

## Strengthened theorem

If A has only finitely many directions of nonconvex mutation walls and
every integral g-vector lies in its g-fan, then A is brick-finite.

Thus Demonet, Enomoto and the all-wide approximation implication hold
for this class. Nonconvex mutations themselves need not be finite in
number, and there is no bound on their middle-term sizes.

The finite-direction condition passes to Jasso reduction. An adjacent
pair of reduced maximal cones lifts to an adjacent pair containing the
removed cone. Projection deletes some nonnegative terms of the wall
relation. Therefore a nonconvex reduced wall lifts to a nonconvex wall
of A. Its hyperplane is the quotient of that original wall hyperplane
by the removed linear space. Only original hyperplanes containing that
space occur. A finite list remains finite after this operation.

Integral completeness also passes to reduction, as proved in the preceding
note. Induction on rank therefore makes every nonzero quotient star finite
and complete. Sign coherence and that finiteness give a continuous
nonnegative homogeneous function h on all of K_0(proj A)_R, zero at
uncovered points. For a nonzero lattice point z, integral completeness
gives h(z) in Z_{>0}. These facts did not use convexity in that proof.

It remains to exclude an uncovered nonzero point.

## Linear growth at an uncovered point

Let x be uncovered, with ||x||=1 in a fixed Euclidean norm, so h(x)=0.
Let H_1,...,H_m be the finite list of hyperplanes containing all
nonconvex walls. Take a ball about x avoiding each H_i that does not
contain x. Inside it, the remaining H_i pass through x.

On the complement of these hyperplanes h is locally convex wherever
positive. Indeed there are only finitely many cones near each covered
point and all walls there satisfy the convex wall inequality. The
argument in the preceding note checks convexity across these walls.

Choose R>0 with the closed ball of radius R about x inside the chosen
neighborhood, and put

    M=max{h(y):||y-x||=R}.

For a unit vector u whose ray x+t u does not lie in any of the remaining
hyperplanes, that ray avoids them for every 0<t<=R. The function

    f(t)=h(x+t u),  0<=t<=R,

is continuous, nonnegative, and locally convex wherever positive.
The one-dimensional argument from the preceding note makes it convex
on [0,R]. Since f(0)=0, this gives

    h(x+t u) <= (M/R)t,  0<=t<=R.

Approximation and continuity give the same inequality for the excluded
directions u. Consequently, with C=max(1,M/R),

    h(x+y) <= C||y|| whenever ||y||<=R.                    (1)

This is the only local growth estimate needed. It does not require h
to be globally convex or even locally convex across an exceptional
hyperplane.

## A lattice approximation gives the contradiction

Choose epsilon>0 with C epsilon<1. Choose L so large that
epsilon/L<R and L>2 epsilon. By the pigeonhole argument modulo Z^n
from the preceding note there exist an integer m>=1 and z in Z^n
with

    ||z-mLx||<epsilon.

Moreover z!=0. Positive homogeneity and (1) give

    h(z)=mL h(x+(z-mLx)/(mL))
        <= C||z-mLx||
        <1,

contradicting the positive integral value of h(z).

Thus the fan covers every real point. The finite/complete theorem for
g-fans makes it finite, completing the induction and the proof.

In particular an integrally complete but brick-infinite algebra must
have infinitely many distinct directions of nonconvex mutation walls.
This is a necessary condition, not a construction of such an algebra.

## Connection with cofinite ordinary rigidity in rank three

Suppose A has at most three simple classes, only finitely many nonrigid
bricks, and every integral g-vector belongs to its fan. Then A is
brick-finite.

The cofinite-rigidity hypothesis implies brick-discreteness. At a mutation
whose brick label B is ordinarily rigid, the previously proved
[mutation formula](../../brick-conjectures/notes/2026-09-23-165125-rigid-mutations-and-uniform-rank-two-links.md)
has only zero-or-one coefficients. To check that these are the needed
g-wall coefficients, choose the old g-matrix G and dual c-matrix
C=G^{-t}. If the i-th column mutates by

    g_i'=-g_i+sum_(j!=i) a_j g_j,

then matrix inversion gives

    c_i'=-c_i,   c_j'=c_j+a_j c_i  for j!=i.

Orient the edge so that c_i is the positive dimension vector of B.
Simple-minded mutation at a rigid B gives precisely the zero-or-one
values a_j from the cited proof. In rank at most three their sum is
at most two. Therefore every nonconvex wall is labelled by a nonrigid
brick. Its spanning hyperplane is perpendicular to that brick's
dimension vector, so only finitely many such hyperplanes occur.
The strengthened theorem applies.

This proves only the conjunction of cofinite ordinary rigidity and
integral completeness in rank three. It does not establish integral
completeness from cofinite rigidity. Equivalently, any brick-infinite
three-simple algebra with cofinite ordinary rigidity would have an
integral missing g-vector and hence an infinite semibrick. Infinite
Ext-orthogonal rigid semibricks alone are not excluded by the existing
theory, so that consequence is not a contradiction.

## Canonical implications

Claim 137 now admits finitely many exceptional wall directions, rather
than requiring pairwise g-convexity everywhere. Its original proof remains
a valid special case. All eight unrestricted campaign nodes stay open.
The full gap is not continuity of the height or inheritance under Jasso
reduction; it is control of infinitely many nonconvex directions, or a
different argument for the potentially non-integrally-complete case of
ordinary rigidity.
