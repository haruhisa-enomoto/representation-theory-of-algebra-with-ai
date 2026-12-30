# All but one facet at a maximal class

Date: 2026-12-29T04:49:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [minimal failure on a common stability cone](2026-12-29-013440-reduction-to-the-common-stability-cone-of-a-semibrick.md).
We have a sincere sum S of a semibrick with independent classes
over a finite-dimensional algebra. The pointed common semistability
cone D has dimension d≥3. Write

    V = {}^⊥S,      M(x) = V ∩ T_x,

where T_x means nonnegative weight on every quotient. For each
facet G let L_G be the lower torsion class from the
[maximality theorem, §2](2026-12-29-022409-maximal-weak-quotient-conditions-on-a-common-cone.md#2-all-proper-faces-have-finite-upper-and-lower-bounds).

**Theorem.** For every facet F,

    ⋂_{G≠F} {y in D : L_G ⊆ M(y)} = {0}.                             (1)

Here the intersection runs over the other facets. In particular D
cannot have a section which is a pyramid, including a simplex.
Indeed every y in G satisfies L_G ⊆ M(y). For a pyramid, the ray
over the apex belongs to all facets other than its base.

## 1. A tight module for each containment

Choose a rational linear functional strictly positive on D off
zero and use its level-one section P. For any x in P giving a
maximal M(x), the maximality theorem puts x in the relative
interior. If L_G ⊆ M(x) there is a nonzero module T_G in L_G with

    x[T_G]=0,        u[T_G]≥0  for every u in G.                     (2)

In fact L_G is functorially finite in V in the sense used there,
namely a functorially finite torsion class of the ambient module
category contained in V. All Sᵢ[1] are simple in its tilt. It
cannot be contained in the strict positive-quotient class of x
by §3 of the maximality theorem, and it is closed under quotients.
The second inequality follows from the lower bound throughout G.

For any finite list of these modules there is a point w in P with

    w[T_G]>0  simultaneously.

Indeed all the modules belong to M(x). Use
[strict separation for finite lists](2026-12-29-020045-equal-classes-at-one-semistable-weight.md#3-the-minimal-face-version-and-tilted-deletion)
on their sum, then normalize. The modules are also x-semistable,
since x vanishes and is nonnegative on all their quotients.

## 2. A strict minimum

Suppose the intersection in (1) is nonzero and normalize a point
to P. Take a maximal M(x) containing its class as in §1 of the
maximality theorem. Choose T_G as above for every G≠F, and use
the simultaneous w. Let h be a linear functional nonnegative on D
cutting out exactly F by equality.

We claim that if z in P satisfies z[T_G]≥0 for all G≠F and z≠x,
then h(z)>h(x). Otherwise take an interior point

    x₀ = x − ε(w−x)

for sufficiently small ε>0. It has x₀[T_G]<0 for all the selected
modules. Start at x₀ and move along the nonzero vector x−z in
the section plane. All the displayed strict negative signs persist
and h stays positive. At the first exit point from the compact
polytope we are therefore on none of its facets, by (2) and the
definition of h. This is impossible.

Thus x is the unique minimum of h on the rational polytope in P
defined by the finitely many inequalities z[T_G]≥0. In particular
x is rational. Moreover x is the **only** point in P giving its
class M(x). Indeed any other such point z satisfies these
inequalities, and is itself maximal with all the same containments.
The argument starting from z would give h(x)>h(z), a contradiction.

## 3. Perturbation

Take a weight v zero on the x-tight submodules of S and nonnegative
on all x-semistable modules. Then v kills the Sᵢ classes, so it lies
in the linear span of D. For small positive ε, x+εv belongs to D
and by [uniform one-sided perturbation](2026-12-29-044957-uniform-one-sided-perturbation-at-a-rational-weight.md)
we have M(x) ⊆ M(x+εv). By maximality and the uniqueness in §2 the
weights are proportional. This gives the test of claim 118 at x.

Finally x cannot be covered by the two-term silting fan. For example
[the limit at a maximal class](2026-12-29-035704-a-limiting-class-in-the-span-of-the-test-semibrick.md)
excludes the entire silting support. Equivalently, at a covered
weight the semistable category has finite rank with independent
simple classes, and the test would force it to have just the Sᵢ as
simple types. Their span has codimension d≥3, violating the test.
Thus x is a solution, contrary to minimal failure.

## Canonical implications

The failure considered here is the one of **least face dimension
across all tests**, in its common-cone form. Every such example
has at least d+1 facets and at least d+1 extreme rays. In dimension
three the compact section would have to be a polygon with at least
four sides. Condition (1) restricts the torsion classes even in the
nonsimplicial case.
