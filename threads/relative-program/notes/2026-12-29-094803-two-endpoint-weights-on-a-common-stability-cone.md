# Two endpoint weights on a common stability cone

Date: 2026-12-29T09:48:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This gives the [weight needed for Lemma 2](2026-12-29-093740-arbitrary-powers-from-one-quotient-over-the-function-field.md#one-operator).
The induction constructs two weights. One controls the boundary
and the other controls the modules supported there. We need only
the usual heart at a weight and the local lemma in the Asai proof.
There is no composition of tilts and no estimate on Ext¹.
Over an algebraically closed field one can use [equality of
composition vectors](2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md#producing-a-pencil-with-the-prescribed-class)
for both applications of induction. This uses just the estimate,
boundary and vertex arguments of the present note.

Use finite modules over a finite-dimensional algebra over a field.
For a weight x on the composition lattice let tₓ,Tₓ mean strict,
respectively weak, positivity on nonzero quotients and put

    Fₓ = tₓ^⊥,       J(x) = Tₓ ∩ Fₓ,      Hₓ = Fₓ[1] ∗ tₓ.

Thus Fₓ tests nonpositivity on submodules, J(x) is the semistable
category and Hₓ the HRS tilt. Perpendiculars are for Hom. A stable
module is a simple in J(x). Write Filt for extension closure and
Fac for quotients of sums.

Let S=⊕Sᵢ be a sincere finite sum of pairwise Hom-orthogonal bricks,
stable summand by summand on the relative interior of its cone
D={x:S∈J(x)}. Say a nonzero rational ray x of D passes the test if

    v in the span of the smallest face containing x,
    v[J(x)]≥0                         imply v∈ℝx.                    (1)

**Theorem.** If Hₓ has finite length on every passing ray, there
are rational weights u,p in the relative interior of D, both with
length tilts, such that

    tᵤ = {}^⊥S,       Tₚ = Filt Fac S,       J(u)=J(p)=Filt S.

**Consequence.** Let W be sincere with {}^⊥W not functorially finite.
There is a passing ray with infinite-length tilt in {x:W∈Fₓ}.
Here the span condition means v vanishes on all x-tight submodules
of W. Indeed use the [elementary face reduction](2026-12-29-090404-choosing-the-weight-using-finite-length-tilts.md#reduction-to-simultaneous-stability)
to get such a D as a face, with each Sᵢ a submodule of W.
If all passing rays have length tilts, the theorem gives

    {}^⊥W ⊆ {}^⊥S = tᵤ ⊆ {}^⊥W.

The last inclusion uses W∈Fᵤ. The middle class is functorially
finite by the next paragraph, a contradiction.

## The estimate in a length tilt

In a length tilt the subquotients of sums of tₓI ⊕ (P/tₓP)[1],
for an ordinary injective cogenerator I and projective generator P,
form a finite module category by the [Asai local lemma](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md#2-finite-subquotients-and-the-change-of-heart).
It contains tₓ and Fₓ[1] by embedding in or taking quotients of
these sums, hence all simples. Their classes form a basis by
alternating cohomology. Ordinary H⁰ of a projective generator
generates tₓ by quotients of sums, so tₓ is functorially finite.
The Serre category J(x)[1] is itself a finite module category.

In this local category **length is bounded by a constant times
socle length, and also by a constant times top length**, using
injective envelopes and projective covers. Thus x is uniformly
positive on tₓ and uniformly negative on Tₓ^⊥. Uniform means
with a fixed margin per unit of ordinary length. Indeed neither
tₓ nor Tₓ^⊥[1] has a simple subobject in J(x)[1], the zero part
for x. Ordinary length on pure objects is bounded in turn by a
constant times heart length using the simple classes. Consequently
a small positive multiple of ordinary length added to x gives
a positive size on H(Tₓ)=Tₓ^⊥[1] ∗ Tₓ since x≥0 on Tₓ. It can
be taken rational for rational x. This proves invariance of the length hypothesis
under duality and sign reversal. Indeed H(Tₓ) corresponds under
duality and a shift to the opposite tilt at −x, and we can repeat
the argument on the other side. The test (1) also corresponds
since semistability dualizes.

## Induction

Prove the theorem by induction on dim D. In dimension zero S
consists of all ordinary simples. Otherwise by duality it suffices
to find u. Indeed an upper endpoint on the opposite side gives
Tₚ^⊥=S^⊥ after dualizing back. Thus Tₚ=Filt Fac S, the smallest
torsion class containing S. The cone is pointed by sincerity. Its passing rays
are precisely its extreme rays. Indeed at a passing x the stable
classes are independent, being shifted simple classes of Hₓ.
They span the hyperplane of x by (1), and every stable type occurs
in S. Otherwise a functional positive on an absent type and zero
on the others kills all tight rows and violates (1). The tight
submodule classes of S therefore span that hyperplane. The converse is immediate.

For any proper nonzero face G let B list the distinct stable factors
of S on its relative interior. Their common cone is G. Indeed the tight
submodules are filtered by B, and each factor occurs between two
tight submodules and stays semistable throughout G. Induction
on G gives its lower endpoint p, so

    Tₚ=Filt Fac B,        J=J(p)=Filt B.

Restriction of weights to J is onto with kernel span G by the
independent classes of B and the tight rows. Inside J the common
cone of S therefore has dimension dim D−dim G, since in either
category its span is cut out by the Sᵢ by strict stability.
Induction inside J gives an upper endpoint q for S there.

A shorter check uses [pencils of extensions](2026-12-29-095710-infinite-length-and-pencils-of-semistable-extensions.md#lifting-through-a-semistable-category).
Over an algebraically closed field an internal failure gives a
two-dimensional space of extensions with positive-weight quotient,
each nonzero class having semistable middle. Include all these middle
terms among the tests in the next construction. There are finitely
many inequalities since their class is fixed. The resulting lift
with nonzero restriction retains the pencil, hence its tilt still
fails to have finite length, a contradiction. This replaces the
choice of additional tests for old extreme rays below.

Here is the [check for this second induction](2026-12-29-092400-one-filtration-at-a-face-of-the-weight-cone.md#reduction-and-induction).
If an internal passing ray w has infinite-length tilt, choose
finitely many w-semistables testing (1) by compactness modulo ℝw.
For each old extreme ray a restricting to w up to positive scale,
add a w-semistable failing a-semistability. Such a module exists.
Otherwise the derived inclusion followed by tilted H⁰ at a and
quotient by J(a)[1] inverts the denominators of the internal
quotient at w. It sends the unique simple there to a nonzero
object, using a representative of positive w-weight in t_w whose
a-torsion part is therefore nonzero of positive weight. This is
impossible by the [infinite endomorphism ring criterion](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md#when-only-one-simple-survives)
and Hom-finiteness at a. A one-sign w would have a length tilt,
since t_w is zero for w≤0 and for w≥0 every nonzero member
has top supported on positive vertices, giving a uniform margin
by projective covers. Subtract a smaller multiple of length to
get a positive size on its tilt.

Impose these finitely many semistability conditions on D and
restrict to the inverse image of the closed ray of w. A lift exists
by adding a large multiple of p, since p-tight submodules of objects
of J lie in J. Take an extreme ray with nonzero restriction. A v
as in (1) restricts to a multiple of w by the tests. Hence it kills
all listed modules and their tight submodules by the signs on the
latter and their quotients. The active equations then force
proportionality. This passing ray had to be an old extreme ray,
excluded by construction.

## Excluding the boundary

On a compact rational section P of D put V={}^⊥S and M(x)=V ∩ Tₓ.
Every M(x) is contained in a maximal one by compactness, since
membership for each fixed module is closed.

For a maximal M(x), it suffices to find any weight in D uniformly
positive on M(x). Perturb it to a rational interior u preserving
the margin. Then M(x)⊆tᵤ⊆M(u), so equality holds. Subtracting a
smaller multiple of ordinary length from u gives a positive integral
size after scaling on Hᵤ, so Hᵤ has finite length. If tᵤ≠V, take
a nonzero object of V ∩ Fᵤ by torsion decomposition. A simple quotient
of its shift has form C[1] outside the Sᵢ[1]. Thus C∈V by simplicity and every
proper quotient of C belongs to tᵤ, since otherwise its nonzero
Fᵤ-quotient gives a proper heart quotient after shifting. Give C[1] and all Sᵢ[1] size
zero and other simples size one. This gives a nonzero weight in D
since a positive ordinary simple has an unshifted simple subobject.
Its M contains tᵤ and C, a contradiction. Hence V=tᵤ, forcing
J(u)=Filt S since any additional stable type would lie in V.

For each G as above take the open region O_G on P of strict
positivity on nonzero tₚ. It is given by finitely many rational
tests on quotients of a generator, since every quotient of a sum
is filtered by quotients of one copy. It contains the relative
interior of G since every member of tₚ is filtered by quotients
of individual Bᵢ and cannot be filtered just by whole Bᵢ unless zero.

**Extend q to be uniformly positive on V ∩ Fₚ.** Give the simple
classes in Hₚ outside J[1] the same sufficiently negative value.
For R∈V ∩ Fₚ take the largest quotient Q[1] of R[1] in J[1].
Then Q∈V ∩ J=t_q inside J by the vanishing of Hom into S[1].
Thus q is uniformly negative on Q[1]. The kernel has no simple
quotient in J[1], since otherwise Q[1] could be enlarged.
The kernel lies in the local category as a subobject of R[1].
The top estimate bounds its length by a constant times the number
of factors outside J[1]. Thus the fixed negative value can ensure
uniform negativity on all these kernels too. This proves the assertion.

For x∈O_G, the weight x+εq for small ε>0 is uniformly positive
on M(x). Take the tₚ-radical. On it x already has a uniform
margin by the finite tests. On the remaining quotient x is
nonnegative and q has the uniform margin just proved. Moreover
x+εq belongs to D. Each x-tight quotient of Sᵢ belongs to J,
since it is in Tₚ and its tₚ-radical must vanish by the two signs.
Thus q is nonnegative there. The remaining finitely many quotient
inequalities have slack.

## A vertex

If no maximal M has the desired margin, all maximal points lie
in E=P ∖ ⋃ O_G, a finite union of rational polytopes in the
relative interior of P. Take a vertex x of its convex hull and
z with M(z) maximal containing M(x). Then x+ε(x−z) stays in E
for small ε>0. For each G a negative test persists, or tₚ⊆M(x)
and a zero test has nonnegative value at z. Thus z=x, uniquely
even among all points whose M contains M(x). For v in (1),
normalizing x+εv gives such a point by [one-sided perturbation](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md#perturbation).
So x passes. Since x is interior, every stable type occurs already
among Sᵢ. Hence M(x)=tₓ by torsion decomposition and x itself
has the required margin, a contradiction.
