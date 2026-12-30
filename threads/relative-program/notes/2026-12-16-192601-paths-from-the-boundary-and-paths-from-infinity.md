# Paths from the boundary and paths from infinity

Date: 2026-12-16T19:26:01+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Two natural boundaries

Use the [finite graded mesh data](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#1-the-two-different-tests)
without strict inequalities. For a set T with complement D write

    G_D = K_DD⁻¹,     L_D = −K_TD G_D,     R_D = −G_D K_DT.

There are now two versions of the problem.

* Use Q,S,H for closure by factorization from the original
  projectives P, to the original injectives I, and both.
  This is the problem of [exact TQ-OP](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md).
* Use Q∞,S∞,H∞ for the analogous closures using just the
  signs G_D,L_D ≥ 0 and G_D,R_D ≥ 0. On the height lift
  these are precisely the left and right greedy tests on
  the omissions D by [the two sign implications](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#4-the-two-sign-tests-give-the-two-sorted-words).
  That argument uses only finite intervals.

We prove that the second pair really are closures and give
a new description of the distinction. In the path category
on D, with just the surviving mesh relations, we have

    x outside Q(T)  ⇔  some nonzero path from P ends at x,
    x outside Q∞(T) ⇔  such a path exists or paths of arbitrarily
                        high degree end at x.                          (1)

Dually use I and paths starting at x. A nonzero path means
its class modulo relations is nonzero. At valuations use the
[cyclic copies](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#6-valuations) throughout, with x
standing for its fibre.

For H use a nonzero path **through x** from P to I. For H∞
the criterion that x remain outside is the following.

    For every n there is a nonzero path through x. Before x
    it starts at P or has degree at least n. After x it ends
    at I or has degree at least n.                                    (2)

Use a specified visit to x in these measurements. It is the
whole composite that must survive.

For finite arrow data the following are equivalent.

1. The data admit a finite Hom realization.
2. The two left closures agree on every subset.
3. The two right closures agree on every subset.
4. The common hulls agree on every subset.
5. Every nonempty periodic omission mask of period one sorted
   both ways meets P. Equivalently one can use I.

Here period one means one full copy of the label set in the
given grading. In particular, existence of a categorical
realization is a property of a sorting problem with two
distinguished boundaries.

## 2. Finite witnesses and windows

The finite versions of (1) are the definitions. The assertion
for H follows from
[the boundary-path theorem](2026-12-16-151337-universal-boundary-paths-separate-the-hulls.md#4-from-the-inverse-to-the-actual-subspaces).
Indeed its only use of strictness in separating comparable hulls
is the nonvanishing of the two rectangular blocks at the new
boundaries, now proved for all meshes by
[boundary detection](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#4-why-no-new-projective-can-be-invisible).
The ordinary boundary quotient M(P,I)/[T](P,I) is the path
space between the original boundaries after deleting T. A
nonzero composite there through x is equivalent to a nonzero
path through x since the relations are homogeneous and the
ideal of factorizations is spanned by paths through the labels.
The same argument applies to any finite triangular matrix with
the pair rule. For example grade by distance in a linear order.
All strict inequalities in that case can also be obtained by
using rapidly increasing or decreasing weights.

Here is the finite-window argument for the other versions.
On the whole integer lift, allow arbitrary sets of omissions
temporarily. The sign tests are equivalent to their restrictions
on all finite height intervals, since the entries of a triangular
inverse between two positions use only their interval. In each
window passing either test means the same as closure of the
complement using the boundaries **of that window**. Thus the
allowed sets of omissions for either test or for both are closed
under arbitrary unions. They include the empty set. This proves
that the three closures exist, on the whole lift and also for
periodic data.

Fix the imposed T. In a finite interval J take the largest
allowed omission set contained in the copies of D there, using
any one of the three tests. As the intervals grow, these sets
can only shrink on overlaps of nested intervals. Their pointwise
limit is the largest allowed omission set in the whole lift.
Indeed the limit passes every finite test by eventual agreement
on each finite interval. Every admissible set is contained in
it by restriction. The construction is translation invariant,
so for periodic T the answer is the lift of the answer downstairs.

Apply the finite statements to a copy of x at height zero in
windows growing in both directions. At the left a projective
of the window is either original or lacks a predecessor because
that occurrence is too early. In the latter case its distance
in height from the left end is bounded by the largest pair
degree. The same holds at the right for the injectives. This
proves the necessity of arbitrarily long extensions in (1) and
(2) if the original boundaries are missing.

Conversely take a path supplied by the stated test, long enough
on any side needing it. Lift it with the indicated visit to x at
zero and keep the portion in the window. If the left end was cut,
the new first vertex is a window projective. Indeed if paired,
its predecessor would be strictly before the lost arrow's start,
by mesh rotation. The right end is dual. The retained subpath
is nonzero since the whole composite is nonzero, and the path
spaces between occurrences in the window are unchanged there.
This proves sufficiency. The reasoning also covers an arbitrarily
long single arrow, necessarily of type I to P if longer than
all pair degrees.

## 3. Reading finite realization from masks

For a finite Hom realization, the
[strict inequalities](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md#1-which-numerical-inputs-come-from-finite-categories)
show that the sign tests already imply detection at the
boundaries. Thus 1 implies all the other conditions. Equality
of the left closures alone implies the assertion about P in 5.
Equality of the hulls also implies it, since no label can remain
outside the finite hull if all projectives have been included.
The dual implications hold as well.

If 1 fails, after deleting P the homogeneous path category has
unbounded degrees by [the same criterion](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md).
In the valued case it suffices to use the cyclic copies. To see
this directly, if the paths on the copies after deleting P were
bounded, the positive-profile argument of
[§3 there](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md#3-recovering-all-the-inequalities-from-a-finite-mesh)
applied to the last-arrow inequalities on those copies, and
summed over each fibre, would give the strict inequalities.
Empty marks do not affect the inequalities when both ends
are positive.

Take nonzero paths of unbounded degree in the remaining mesh.
Arrow degrees are bounded. Choose intermediate vertices with
both distances to the ends going to infinity and pass to a
subsequence with one label x. This proves (2) for T = P, so
there is a nonempty omission mask passing both sign tests and
avoiding P. Likewise after deleting I. This proves all the
equivalences.

More generally, when the path category on D has bounded degrees,
the alternatives in (1),(2) disappear for T and **every larger
set**. Indeed further deletions only take quotients. When T
passes either sign test, the path dimensions on D are G_D by
finite triangular inversion on every window. In this statement
at valuations every window satisfying the signs passes the
boundary test and hence has nonnegative inverse on the copies
before compression. Consequently boundedness in this case is
exactly polynomiality of G_D.

## 4. The determinant and the full hull

Two elementary properties of the ordinary recursion will be useful.

* For arbitrary input allowed by [the mesh theorem](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md),
  if it carries left omissions D to right omissions E, then

      det K_DD(z) = det K_EE(z).                                      (3)

  These are formal series, possibly with infinite support.
* If J is a finite order-convex set of occurrences, retain only
  matches with both ends in J. Their starts and ends are left
  and right greedy there with equal products.

For (3) remove the common U, the complement of the prescribed
hull. Both determinants acquire the same factor det K_UU by
block elimination. On the remaining omissions we have simply
the smaller problem on a principal matrix and its translate.
Translation changes the matrix by diagonal conjugation over
Laurent series by [rotation twice](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#6-why-the-recursion-is-reversible).
Induct. There is nothing to compare at an empty boundary.
For the second assertion use
[the product identity](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#5-a-matching-with-a-product-identity-on-every-interval)
and [its greedy strengthening](2026-12-16-120751-the-coxeter-length-difference-counts-moving-defects.md#2-a-finite-strengthening-of-the-matching-identity).
These use the restriction and pair rules, positivity of the
three blocks at the chosen hulls and the recursive matching.
The same proof applies to any sequence of steps with those
properties.

Here is the key additional constraint in the second problem.
For a Q∞-closed T,

    H∞(T) = V   ⇔   I ⊆ T  and  det K_DD(z) = 1.                     (4)

Indeed if some i in I remains, the test at i in (1) already
gives (2). Otherwise K_DD is polynomial as no row in I
remains. If the paths on D have unbounded degrees then they
have intermediate points far from both ends, as in §3,
contradicting fullness. Conversely boundedness precludes (2)
in the absence of I. Finally G_D counts paths in this case,
and it is polynomial exactly when the determinant is 1,
by taking determinants and using the adjugate. This proves
(4). Dually use P for the right test.

Thus a full hull for the sign problem has to clear an additional
obstruction, completely measured by a polynomial.

## 5. A bijection for all the signs

Take a Q∞-closed T and form B = H∞(T), U = V ∖ B.
Restrict to B by the Schur complement C of K_UU. It is again
mesh data by [two-endpoint rigidity](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient)
through its equation (5). All the sign tests restrict exactly
by [block inversion](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#6-why-the-recursion-is-reversible),
so we are left with the full sign hull in C.

Use (4). We must keep I_B and must require determinant 1
on the omissions F ⊆ X = B ∖ I_B. Delete the compulsory
labels. In this principal matrix the sign test is unchanged,
as before. It is equivalent **under the determinant condition**
to the ordinary left test, by §3. Run the ordinary recursion
there, transport its answer by the successors from X to
B ∖ P_B, and add back P_B to the kept set. The determinant
condition is preserved by (3) and diagonal conjugation, so
this is exactly the right family of (4), with inverse obtained
by transposition. There is no circularity even if I_B is empty.
In that case every column is paired, so boundedness and the
sign test give F empty by (1).

Finally reinsert U as common omissions. This defines the sign
bijection, proves (3) also for it, and gives the matching of §4,
fixing U pointwise and advancing the other endpoints as usual.
Both its common hull and its whole construction are determined
by the sign tests, with the bounded subproblem evaluated by
the ordinary recursion. In particular the sign version of the
recursion for the generating polynomial sums over sign hulls
and uses the ordinary principal subproblem **restricted to
determinant 1** in each summand.

On ordinary closed input the two matchings agree exactly
when H(T) = H∞(T). Sufficiency follows from the construction.
Necessity follows since exactly the omissions outside the
chosen hull are stationary in the integer lift. All others
advance by at least one successor. Equality of the resulting
label sets alone would give less information.

## 6. The two bijections really differ

Use four vertices p₁,p₂,i₁,i₂ with pairs p_j to i_j of degree
two. The arrows of degree one are

    p₁ ↔ p₂,   i₁ ↔ i₂,   p₁ → i₂,   p₂ → i₁.

Rotation holds. The two strict inequalities contradict one
another when added. Set D = P = {p₁,p₂} and T = I = {i₁,i₂}.
This is an ordinary Q-closed set with full ordinary hull.
Deleting I, the next problem has no pairs. The ordinary
matching therefore sends each p_j to i_j.

But with J the two-by-two transposition matrix,

    G_D = (1 − zJ)⁻¹,      L_D = 0,       R_D = zJ.

Thus T is already closed both ways in the sign problem. That
matching fixes D. This would not even give an ordinary right
output since no injective remains. The distinction occurs
with no periodic translation chain at all. The difference
comes from the long paths on the two projectives.

## Canonical implications

This identifies the categorical finiteness threshold by
periodic masks, explains the extra witnesses in the two
greedy tests, and separates two equidistribution theorems
even on some meshes with no cyclic translation orbit.
