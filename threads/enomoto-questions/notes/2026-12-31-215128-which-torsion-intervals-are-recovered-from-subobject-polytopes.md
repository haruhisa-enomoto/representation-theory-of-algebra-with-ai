# Which torsion intervals can be recovered from subobject polytopes?

Date: 2026-12-31T21:51:28+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

For [ENO-029](../QUESTIONS.md#eno-029), let A be any essentially
small abelian length category. No linearity or bound on the number
of simple types is assumed. Write Γ = K₀(A), free on the simple
types, and [X] for the class of X. Define the Newton polytope

    P(X) = conv{ [L] | L ⊆ X } ⊆ Γ ⊗ ℝ.

There are only finitely many possible classes, in the coordinate
box from 0 to [X]. Index the polytopes by objects up to isomorphism,
or just by bricks. A family of nonempty faces, one in each
polytope, is **coherent** if every finite subfamily consists of
the maximizing faces for one integral weight with finite support.
Order these families by coordinatewise inclusion.

Thus the poset is the inverse limit of nonempty face posets of
finite Minkowski sums, with maps given by dropping summands. Indeed
a functional maximizes on the sum exactly on sums of maximizers.
Containment of two sum faces implies containment on each summand
by fixing the others and testing the second functional. Every
face of a finite sum can be exposed by a finite-support integral
weight, by rationality.

## The criterion

Take a torsion interval [t,u], put W = u ∩ t^⊥, and use right
Hom-perpendiculars. Impose the following condition on equalities
of composition classes.

    [T] + [W₁] = [F] + [W₂],     T ∈ t, F ∈ u^⊥, Wᵢ ∈ W
                            ⇒    T = F = 0.                     (1)

**Theorem.** The coherent families are order-isomorphic to exactly
the intervals satisfying (1), ordered by containment. All these
intervals are wide, meaning that W is wide. The selected face
at X is the convex hull of

    [L] with L ⊆ X, L ∈ u and X/L ∈ t^⊥.                       (2)

Using bricks alone gives the same poset. Families consisting of
vertices correspond to the singleton intervals [t,t] satisfying
(1). Their order as torsion classes is coordinatewise comparison
of the selected composition vectors.

The following conditions are equivalent.

1. Every singleton torsion interval is recovered.
2. Every wide interval is recovered.
3. If [X] = [Y] ≠ 0, then Hom(X,Y) ≠ 0.
4. Every finite semibrick has linearly independent classes.
5. For every wide subcategory the map to Γ on Grothendieck
   groups is injective.

All five hold if the torsion lattice is finite, by the
[finite case](2026-12-31-215128-a-smooth-newton-polytope-for-a-finite-torsion-lattice.md). In arbitrary length categories the
qualification matters. For the two-arrow Kronecker quiver over
any field the representations X,Y with one-dimensional spaces
and arrow pairs (1,0) and (0,1) have identical subobject polytopes.
The commutation equations force both components of a map X → Y
to vanish. Then tors(X) ⊆ {}^⊥Y, so its singleton fails (1).

### Precedents

The [convex body argument](../../brick-semibrick-bicompact/notes/2026-11-28-121645-a-convex-body-for-torsion-classes-and-wide-intervals.md)
(proved/agent) recovers all wide intervals in its E-finite complex
algebra setting. We use its radical and semisimple cancellation
arguments. The inverse limit avoids any rank or convergence
hypothesis and (1) tests individual intervals even when the global
condition fails. The argument for 3–4 adapts the cancellation
from [§1 of the short proofs](../../brick-semibrick-bicompact/notes/2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)
(proved/agent). For the semibrick correspondence and the brick
filtrations of torsion classes and their duals see the background
and proof of [Claim 41](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md).

## Finite comparisons and ordered groups

One may replace coherent finite tests by a single additive map α
from Γ to a totally ordered abelian group. Indeed consider signs
on Γ with values −, 0, +. Require the origin to have sign zero,
negation to reverse signs and sums of nonnegative elements to be
nonnegative, strictly positive if either summand is. These are
closed conditions in a compact product of three-point spaces.
They define a total additive preorder, and quotienting by the
subgroup of sign zero gives the desired ordered group. Each
chosen face requires finitely many comparisons, ties on all
subobject vectors in the face and strict inequalities against the
others. Coherence gives finite satisfiability and hence one α.

Conversely every finite set of ties and strict comparisons
satisfied by α is realizable by a finite-support integral weight.
In the rational coordinate space of the finite supports, quotient
by the span of the tie differences. If the prescribed positive
differences admit no strictly positive functional, their convex
hull in this quotient contains zero. Rationality and clearing
denominators give a nonempty sum of positive differences equal
to an integral combination of ties, impossible under α. Otherwise
take a rational strict separator and clear denominators. When
there are no strict comparisons use zero.

## The faces of a fixed weight

Let t and u consist of objects whose nonzero quotients have
strictly positive and weakly positive α-value, respectively.
Both are torsion classes by additivity on exact sequences. In
each X the maximizing subobjects are closed under sums and
intersections by the modular identity for their classes. Finite
length gives a least and a greatest maximizer R and V. Every
nonzero quotient of R is strictly positive by minimality, and
all subobjects of X/R are nonpositive by maximal value. For V
the inequalities are weak and strict, respectively, on nonzero
objects. These are the torsion decompositions for t and u.
In particular t^⊥ consists of objects with nonpositive subobjects,
and u^⊥ of those with strictly negative nonzero subobjects.
An object with these sign restrictions has no nonzero subobject
in the corresponding torsion class, and the reverse follows from
the decompositions.

A maximizer L has the properties in (2) by comparison with
smaller and larger subobjects. Conversely, for N ⊆ X the
difference [L] − [N] is

    [L/(L ∩ N)] − [(N + L)/L].

The first term has nonnegative value and the second nonpositive
when (2) holds. This proves the formula. Objects of W have
value zero and all subobjects of nonpositive value. These
conditions characterize W. For any morphism inside W the image
is both a quotient and a subobject, hence has value zero.
The kernel and cokernel likewise have value zero and satisfy
the subobject condition, for the cokernel by taking preimages.
Extension closure is immediate. Thus W is wide, and the signs
of t, W and u^⊥ give (1).

In each tested polytope the chosen face contains [X] exactly
when X ∈ u, and is the singleton {[X]} exactly when X ∈ t.
Indeed [X] is achieved only by X, and the least maximizing
subobject is the t-radical. The tests recover both endpoints
even on bricks alone, by brick filtrations. They show that
containment of faces implies containment of intervals. The
reverse follows from (2).

## Constructing the weight

Suppose (1) holds. Prescribe [T] > 0 and [F] < 0 for the
nonzero objects indicated there, and [W₀] = 0 for every
W₀ ∈ W. Each finite system is feasible by the rational
alternative above. An obstruction would add to an equality
as in (1) by taking direct sums, with T or F nonzero. The
compactness argument supplies α simultaneously.

Every object in u has a t-radical with quotient in W, hence
nonnegative value. Every object of t^⊥ has u-radical in W
and quotient in u^⊥, hence nonpositive value. The strict and
weak quotient tests for α now give exactly t and u. In fact
their inclusions in the numerical classes follow by quotient
closure and the reverse inclusions by testing the quotients by
the respective radicals. This proves the isomorphism.

The family consists of vertices precisely when t = u. If they
differ then W contains a nonzero object by taking a t-radical
quotient in u. A simple of W is a brick and its selected face
contains zero and its whole class. If t = u the two radicals
agree and give a unique maximizer in each object. Inclusion
of torsion classes implies coordinatewise comparison of their
radical vectors. Conversely testing objects in the smaller
class for the full vector gives inclusion, again even on bricks.

## When every wide interval occurs

Condition 2 implies 1. If 3 fails, the torsion class generated
by X lies in {}^⊥Y and violates (1) for its singleton interval,
proving 1 implies 3. Under condition 3, to test (1) for a wide
interval replace both Wᵢ by direct sums of their simple factors
inside W and cancel common summands. The remaining two sides,
including T and F, have no Hom from left to right by the
perpendicular conditions and orthogonality of distinct simples.
By 3 they must be zero. This proves 2.

A dependent finite semibrick gives a violation of 3 by clearing
denominators and taking direct sums on opposite sides. Conversely
suppose 3 fails. Choose a violating pair minimizing the common
length, then the sum of squared lengths of indecomposable
summands on both sides, counted with multiplicity. Write
Hom(X,Y) = 0. For a nonzero component C → B from a summand
of Y to one of X, replace C by its kernel and B by its
cokernel. Forward Hom still vanishes and the new classes agree
at smaller length. They cannot both vanish since then the
component would be an isomorphism between the whole objects.
Thus the original pair is orthogonal in both directions.

On either side a nonzero nonisomorphism between summands,
including an endomorphism, gives a contradiction. If it is
not epic, replace its target by its image and cokernel. Both
are quotients of summands on this side, so vanishing out of
that side persists. If it is epic, replace its source by
the kernel and image. Both are subobjects of summands on
this side, so vanishing into it persists. Orient the new
pair by the surviving vanishing. Each operation splits a
positive length into two smaller positive lengths, lowering
the second cost even after decomposition. Thus all distinct
types in the pair form a semibrick. Their classes are dependent,
proving 4 implies 3. Finally, taking the simples of a wide
subcategory or the filtration category of a semibrick proves
4 equivalent to 5, since each dependence has finite support.
