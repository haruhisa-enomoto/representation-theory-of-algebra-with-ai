# The perpendicular attached to a face of the submodule inequalities

Date: 2026-12-29T01:19:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra of rank n over a field, W a
sincere right module, and write

    K = {x : x[L] ≤ 0 for all L ⊆ W}.

Use the ordinary composition coordinates and the
[missing-weight test](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md).
A solution is a nonzero rational x in K missing from the two-term
silting fan for which

    v[L]=0 on all x-tight L ⊆ W and v[Y]≥0 on J(x) imply v ∈ ℝx.       (1)

Here J(x) consists of the modules of weight zero with submodule
weights nonpositive. Tight means of weight zero.

Take a nonzero face D of K of dimension d, allowing K itself.
Use x in the relative interior of D. Define

    L_D = largest x-tight submodule of W,
    S_D = sum of one copy of each simple type of J(x) occurring in L_D,
    N_D = S_D ⊕ W/L_D,                V_D = {}^⊥N_D

with perpendiculars for Hom in mod A. This is a finite test. We show
that **V_D noncompact implies a solution in D if d≤2**, with no
condition on n. The construction in larger dimension gives a
reduction to d vertices with the stronger test of claim 128.

## 1. The finite module and the presentations

Tight submodules are precisely J(x)-subobjects of L_D. Indeed sums
of tight submodules are tight by modularity. The quotient of one
tight submodule by another included in it is semistable. The list
of tight submodules is constant on the relative interior of D,
by the face property. Taking a maximal chain gives the same
semistable factors throughout this relative interior. The classes
of S_D's summands span the annihilator of D, of dimension n−d,
since they are differences of tight rows and every tight row is
a sum of their classes.

There is an equality

    V_D = {X : Hom(X,W/L)=0 for every x-tight L ⊆ W}.                (2)

In fact W/L is an extension of W/L_D by a semistable filtered by the
summands of S_D. Conversely each of these summands embeds into some
W/L by a composition series. This proves (2). Thus V_D is contained
in {}^⊥W, and it increases under inclusion of faces. For the full
cone it equals {}^⊥W. If W is the
[minimal semibrick sum for its cone](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#6-retaining-only-the-submodule-cone),
then it also equals {}^⊥W on the facet for any whole summand.

The module N_D is sincere and x belongs to K(N_D). Moreover

    D = {y in K(N_D) : y[B]=0 for every summand B of S_D}.           (3)

For y in D each tight submodule stays tight. Thus each B stays
semistable and submodules of W/L_D have nonpositive y-weight by
lifting through the quotient. Conversely such a y is nonpositive
on submodules of W by filtrations and is zero on all x-tight
submodules. This proves (3). In particular any v passing the
antecedent of (1) at y in D also vanishes on all y-tight submodules
of N_D. For a submodule of B use inverse images between two x-tight
submodules of W. For W/L_D use inverse images in W. For a direct
sum intersect and project, observing that equality forces equality
on each term.

For rational x the objects of V_D are exactly the quotients of
degree-zero modules of two-term projective complexes in the
injectivity category for W with class a positive multiple of x.
Indeed every such complex evaluates acyclically on the tight
submodules of W and has injective evaluation on W. The long exact
sequence gives injective evaluation on every W/L in (2). Conversely
for X in V_D use [the marked quotient criterion, §1](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md).
All tight rows have right side zero and on all the other rows a
large common multiple suffices, as the positive slacks have a
positive minimum and the Hom dimensions are bounded.

## 2. A flag of faces supplies a tilt

**Lemma.** If D contains no solution, the summands of S_D have
independent classes and there is a functorially finite torsion class
U ⊆ V_D for which each of these summands becomes simple after
shifting in the heart U^⊥[1] ∗ U.

Argue by induction on d. Take any extreme ray p of D, necessarily
extreme in K. If missing it is already a solution. Otherwise it
is a silting fan ray and J(p) has rank n−1, with the largest
p-tight submodule W_p sincere there by
[the semistable lifting result](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md).
Write t_p for the torsion class defined by strict positivity on
nonzero quotients. For a covered p it is functorially finite.

If d=1 then S_D is the sum of all simple types of J(p), with
independent classes. They shift to simples in the tilt at t_p
by the two-term completion. In fact V_D=t_p. Indeed t_p has no
maps to W/L for any tight L by the weight signs. For mixed p
there is an ordinary simple in the tilted heart since t_p is
nonzero and closed under heart subobjects. Thus all shifted
simples are already accounted for by J(p)[1]. For a member of
V_D, if its t_p-free quotient is nonzero, shifting and taking
a simple heart quotient gives a nonzero ordinary map to S_D,
a contradiction. The case of no positive coordinate is a
negative coordinate ray. Then all modules in V_D are zero
because W/L_D has a simple submodule at the omitted vertex
and the other simples are already in S_D. In detail W/L_D is
nonzero by sincerity and every simple submodule must be at
that vertex by maximality of L_D.

Suppose d>1. Inside K(W_p) in J(p) take the face D′ cut out by
the x-tight rows of W. These are precisely the tight rows on W_p
for the restriction of x, since a row tight at a relative-interior
point of D is also tight at p. Thus the restriction lies in
the relative interior of D′, which has dimension d−1 by the rank
of the rows. The corresponding internal test module N_{D′} is

    S_D ⊕ W_p/L_D.

Indeed the same maximal chain of tight subobjects computes the
simple factors. No solution occurs in D′. The semistable lifting
result would give one in D, since every lift used there agrees
on J(p) with the chosen weight, so annihilates the x-tight rows.

By induction the summands of S_D have independent classes internally,
hence also in mod A by the class space injection. Take the internal
torsion class U′ of the lemma and put

    U = t_p ∗ U′.

This is a functorially finite torsion class. Explicitly it is the
intersection of the weak positive-quotient class at p with the
left perpendicular of the internal torsion-free class (U′)^⊥.
Inside the weak class the quotient by the t_p-radical belongs to
J(p). Dually U^⊥ consists of extensions of objects of the strict
negative-submodule class at p by objects of the internal (U′)^⊥,
by taking the largest p-tight submodule. These descriptions give
finite generators on both sides under the respective closures, so
[bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md)
applies, as in [claim 128, §4](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md#4-obtaining-a-shifted-simple).

We have U ⊆ V_D. The t_p part has no maps to N_D by p-weights.
For the U′ part, every image into N_D must belong to the largest
p-tight submodule of N_D, namely N_{D′}. This precludes a nonzero
image by the choice of U′.

Each B[1] for B in S_D is simple in H=U^⊥[1] ∗ U. Indeed any nonzero
heart quotient is Y[1] with Y in U^⊥, and the induced ordinary
nonzero map B→Y has cokernel in U. Its image has nonnegative
p-weight by semistability of B. The same holds for the cokernel
by definition of U. Since Y belongs to t_p^⊥ it follows that Y
has weight zero, so Y and the cokernel belong to J(p). Thus this
is an internal map B→Y with cokernel in U′ and Y in the internal
(U′)^⊥. It gives a nonzero quotient of B[1] in the internal
tilt. Indeed the tilted cokernel is the shift of the torsion-free
quotient of the ordinary cokernel. By simplicity there the map
is an isomorphism. This proves the lemma.

## 3. Deleting all the stable factors at once

Assume that V_D is noncompact and D contains no solution.
We have d≥2 by §2. Apply [the tilted deletion argument, §§1–3](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md)
to N_D and U, deleting the shifted simples for S_D. This use does
not require that W/L_D itself be a semibrick. The only orthogonality
needed there is Hom(S_D,W/L_D)=0. It holds since S_D is x-semistable
while every nonzero submodule of W/L_D has strictly negative weight.
The induced test is the restriction of

    (W/L_D)[1] ⊕ t_U I

to the corner deleting those vertices, with I an ordinary injective
cogenerator. It has noncompact perpendicular if V_D does. The rank
is now d since the classes of the deleted simples form a basis of
the annihilator of D. If d=2 the stronger test of claim 128 gives
a solution upstairs for N_D, annihilating S_D. By (3) and the observation
following it, this is a solution for W in D, a contradiction.
The case S_D=0
uses the same argument with the identity corner or just the
rank-two theorem.

More generally, for any d, the lemma and this operation reduce the
search to rank d in the absence of an earlier solution. A missing
weight satisfying the stronger test
(2) of claim 128 in that rank then suffices. The induced module is
sincere. Indeed the cone downstairs injects into D by (3) and
therefore contains no lines. Its image consists exactly of the
y in D nonnegative on U. This is necessary by the tilted deletion
argument. Conversely write y=−z E on the heart lattice where E
is corner restriction. This is possible by vanishing on S_D.
For any subobject of the displayed test object its negative
ordinary cohomology embeds in W/L_D and its degree zero belongs
to U. Thus its restriction has nonpositive z-weight. All submodules
downstairs lift by generating up, proving sufficiency.

## 4. Compactness excludes a solution in the relative interior

Suppose V_D is compact. It is functorially finite by bicompactness.
In the finite module heart H=V_D^⊥[1] ∗ V_D all the B[1] for
summands B of S_D are simple. Indeed a nonzero quotient Y[1]
corresponds to a nonzero B→Y with Y in V_D^⊥ and cokernel in V_D.
Some map Y→N_D is nonzero by definition of V_D, and cannot kill
the image of B. Its restriction B→N_D is split monic, by the
semibrick property and Hom(B,W/L_D)=0. Hence B[1]→Y[1] is also
split monic and the quotient is an isomorphism.

Choose an integral size on H giving weight zero to these shifted
simples and one to all other simples. Regard this as an ordinary
weight v by the Grothendieck group identification. It is positive
on every nonzero member of V_D. Indeed such an object has no
subobject among the selected shifted simples, by the two degrees.
It vanishes on all x-tight submodules of W. Also every simple of
J(x) outside S_D belongs to V_D, since maps to W/L_D vanish by
the weight signs and maps to S_D vanish by simplicity. Thus v is
nonnegative on all of J(x). If x is missing there are infinitely
many simple types there by [stability at the prescribed weight](../../brick-semibrick-bicompact/CLAIMS.md#23-stability-at-the-prescribed-rational-weight),
so v is positive on some x-semistable. This violates (1).

In particular, if D is minimal under face inclusion with V_D
noncompact, a solution in D has to lie in its relative interior.
For d≤2 such a solution exists by §§2–3.

## Canonical implications

It suffices in any rank that (2) be noncompact on a face of dimension
one or two. This includes every noncompact perpendicular of rank
three by choosing a facet of a minimal semibrick, and can be tested
on the given W without any semibrick replacement. The remaining
case can have noncompactness only on faces of dimension at least
three if there is no missing solution.
