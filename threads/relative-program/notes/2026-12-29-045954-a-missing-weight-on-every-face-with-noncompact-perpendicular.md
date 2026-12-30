# A missing weight on every face with noncompact perpendicular

Date: 2026-12-29T04:59:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## The theorem

Let A be a finite-dimensional algebra over any field, W a sincere
finite module and

    K(W) = {x : x[N] ≤ 0 for every submodule N of W}.

Use ordinary composition coordinates. A module is x-semistable
if its weight is zero and all submodule weights are nonpositive.
Write J(x) for this category, T_x and t_x for the weak and strict
positive-quotient classes, respectively. In the strict condition
one tests nonzero quotients.

For a nonzero face D of K(W), let V_D be the torsion class of
modules X with

    Hom(X,W/L)=0   for every L ⊆ W tight throughout D.

Here tight means of weight zero. This is the
[perpendicular attached to the face](2026-12-29-011905-the-perpendicular-attached-to-a-face-of-the-submodule-inequalities.md).

**Theorem.** If V_D is not generated as a torsion class by a finite
module, then D contains a nonzero rational weight x outside the
two-term silting fan such that

    v[L]=0 for x-tight L ⊆ W and v[Y]≥0 for all Y in J(x)
                     imply v ∈ ℝx.                                  (1)

This holds in every rank. In particular for D=K(W) the hypothesis
is exactly noncompactness of the left Hom-perpendicular of W.
Indeed the only submodule tight throughout this cone is zero,
as one sees by taking negative ordinary length.

## 1. What is needed from the minimal reduction

Call the asserted weight a solution. Suppose a failure exists and
minimize the dimension of the face across all finite-dimensional
algebras and all sincere finite tests. By the
[reduction to a common cone](2026-12-29-013440-reduction-to-the-common-stability-cone-of-a-semibrick.md)
and the face result we may use the following data.

* We have W=S, the sum of a finite semibrick with independent
  classes, and D is the whole common semistability cone of the
  summands Sᵢ. Its span is cut out by the equations v[Sᵢ]=0.
  The Sᵢ are stable in its relative interior. The cone is pointed
  rational polyhedral of dimension at least three.
* Put V={}^⊥S for the left Hom-perpendicular. For nonzero y in D
  use M(y)=V ∩ T_y. Every M(y) lies in a maximal such class.
  A point giving a maximal class belongs to the relative interior
  of D. A functorially finite torsion class in V making all Sᵢ[1]
  simple in its tilt cannot be contained in t_y for such a point.
  These are [the maximality statements](2026-12-29-022409-maximal-weak-quotient-conditions-on-a-common-cone.md).
* For each nonzero proper face G of D take the sum B of the
  distinct stable factors of S on its relative interior. Write
  J=Filt B. The lower bound of
  [§2 of the maximality argument](2026-12-29-022409-maximal-weak-quotient-conditions-on-a-common-cone.md#2-all-proper-faces-have-finite-upper-and-lower-bounds)
  is

      L_G = A_G ∗ B_G,
      A_G = (Filt Fac B) ∩ {}^⊥B,
      B_G = (Filt Fac_J S) ∩ {}^⊥_J S.

  The first factor is the subobject in this extension notation.
  A_G is functorially finite by
  [left finite deletion](2026-12-29-010334-deleting-a-left-finite-part-of-the-test-semibrick.md#1-the-smaller-tilt)
  since Filt Fac B is functorially finite by the common-cone
  reduction. L_G is a functorially finite torsion class contained
  in V making all Sᵢ[1] simple in its tilt.

Here and below the tilted heart at a torsion class U is
U^⊥[1] ∗ U. The use of **both** factors in L_G will allow us
to test only A_G when cutting out open sets.

## 2. Removing finitely many open sets

Use a compact rational section P of D, for example the level one
of a rational functional strictly positive on D off zero. Define

    O_G = {y in P : y is strictly positive on nonzero A_G},
    E = P ∖ ⋃_G O_G,

using all nonzero proper faces G. Each O_G is defined by finitely
many strict rational linear inequalities. In fact A_G is generated
under quotients of sums by one finite module, by functorial
finiteness. Test the finitely many classes of its nonzero quotients.
A quotient of a sum has a filtration by quotients of individual
summands, as seen by taking successive images. This also works
with no inequalities for a zero class.

**The relative boundary of P is removed.** At a point y in the
relative interior of G all the summands of B are y-stable. Every
member of Filt Fac B has a filtration by individual quotients of
these summands. Thus y is nonnegative there, with equality only
on Filt B. A nonzero member of the latter admits a nonzero map to B.
This proves strict positivity on nonzero A_G.

**Every point giving a maximal class survives.** Let x be such
a point, necessarily in the relative interior of D. Every nonzero
member of B_G has strictly positive x-weight. Indeed it is filtered
by quotients in J of the Sᵢ, which are ordinary quotients since
J is wide. Stability of the Sᵢ at x shows that weight zero would
require a filtration by whole Sᵢ, impossible by the perpendicular.
If x belonged to O_G, it would thus be positive on all nonzero
L_G by addition, so L_G ⊆ t_x by quotient closure. This contradicts
§1. It follows in particular that E is nonempty.

## 3. An extreme point is maximal and unique for its class

The set E is a finite union of compact rational polytopes by
distributing the finitely many weak inequalities in the complements
of the O_G. Choose an extreme point x of its convex hull. This is
a point of E and is rational, since the hull is the convex hull of
the finite union of the vertex lists.

Take any z in P giving a maximal class with M(x) ⊆ M(z). Then
z belongs to E. We claim that

    x' = x + ε(x−z)  belongs to E for all sufficiently small ε>0.     (2)

It stays in P since x is a relative-interior point. For each G,
if some member of A_G has negative x-weight, that same test stays
negative at x' for small ε. Otherwise A_G ⊆ M(x), since A_G is a
torsion class contained in V. We have x outside O_G, so there is
a nonzero Y in A_G with x[Y]=0. It belongs to M(z) and therefore

    x'[Y] = −ε z[Y] ≤ 0.

In either case x' stays out of O_G. There are only finitely many
faces, proving (2).

If z differed from x, the expression x=(x'+εz)/(1+ε) would violate
extremality. Thus x gives a maximal class, and no other point of
P gives that same class. This argument does not require a simplex
or any incidence condition on the facets.

## 4. Applying one-sided perturbation

Let v satisfy the antecedent of (1) at x. It vanishes on the Sᵢ
and so lies in the span of D. For small ε>0 we have x+εv in D.
Since x is rational, [uniform one-sided perturbation](2026-12-29-044957-uniform-one-sided-perturbation-at-a-rational-weight.md)
gives T_x ⊆ T_{x+εv}, hence M(x) ⊆ M(x+εv). By §3, normalizing
x+εv into P gives x. This proves (1).

Finally x must be outside the fan. At a covered weight the simple
classes of J(x) are independent in the ambient class space by
the [covered-weight criterion](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md).
The Sᵢ are among the simples, and x-tight submodules of S are
subobjects of S in J(x), hence sums of the Sᵢ. If there is another
simple, a functional taking value one on it and zero on all other
simples violates (1). If there is none, every functional in the
span of D satisfies the antecedent, again impossible since its
dimension exceeds one. This proves missingness. We have obtained
a solution in the supposed failure, a contradiction.

## Canonical implications

Combined with [the splitting theorem over arbitrary fields and
the central reduction](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md),
this removes the numerical hypothesis for **every** sincere test
with noncompact left perpendicular. The conclusion about a face
locates a solution somewhere on it. In particular a face minimal
under inclusion among those with noncompact perpendicular has a
solution in its relative interior by §4 of the face result.
