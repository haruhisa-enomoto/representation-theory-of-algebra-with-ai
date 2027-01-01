# The exact separability condition for marked examples of infinite cluster tilting

Date: 2027-01-01T05:30:23+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use the algebra Γ over an infinite rational function field F
of finite transcendence degree from the [marked construction](2027-01-01-024349-infinite-two-cluster-tilting-over-rational-function-fields.md).
Then for **every** field extension k/F,

    mod Γ_k has a 2-cluster tilting subcategory
          ⇔ k/F is separable algebraic.

Whenever one exists, every such subcategory is infinite.
This adds the missing inseparable case in characteristic p>0.
In particular the change from a separable closure to an
algebraic closure can destroy existence. In the other direction
the same examples over the algebraic closure of a finite field
in [Claim 107](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md)
use a different ground algebra. No assertion about all algebras
over an imperfect field or its algebraic closure is intended.

We also obtain rigid objects with prescribed finite simple
field extensions of F as residue division algebras. The key
is to use the whole closed point on restriction to F, including
its inseparable scheme structure, and just the rational point
over its own residue field.

## The object and the tests over F

Use X, the h marked lines with graded charts in the marked
construction, h≥7. The periodic category there has period
m>h+1 and is equivalent to the stable category of Γ. These
facts apply over every field under consideration. Work first
with ordinary coherent sheaves. Their degree-zero and degree-one
maps to one another are unchanged on folding by the dimension
bound and the period.

Take a finite simple extension E=F(a) with minimal polynomial f.
We can translate the generator to avoid the finitely many marks.
Choose c∈F finite and unmarked in all positions. Use the closed
point

    x₁=a,          x₂=⋯=x_h=c

in the open scheme of X away from the marks. Denote its residue
sheaf over F by Q. There is a rigid sheaf U on X given near this
point by sums of restrictions of lines on divisors. Its local
summands include one copy on each of

    x₂ = f(x₁)+c,           x_j = c             (2≤j≤h).             (1)

Their equations form a regular system of parameters in the local
ring at this **closed point**. In particular the pullbacks along
maps U→Q jointly detect Ext¹(Q,Q), even if f′=0. Indeed this
Ext group is the E-dual of the maximal ideal modulo its square.
A fiber map from a divisor line evaluates the functional on
the defining equation by the two-term resolution. All these
maps can be taken globally since the target is supported at
the closed point.

To construct U use the [divisor and control argument](2027-01-01-024349-infinite-two-cluster-tilting-over-rational-function-fields.md#imposing-conditions-on-divisors).
Request only the verticals of value c in the indicated positions
in the final phase. In phase 2 also include the graph of
f+c with output x₂ and input x₁ for one pair of the auxiliary
coordinates. The proof for a polynomial graph uses 2 deg f+1
distinct interpolation inputs in F, with the inputs and their
images away from the marks. This works for f+c regardless
of separability. No root of f is requested in phase 3. The
verticals there use linear polynomials. All tests and controls
are therefore defined over F. Every control has at least two
marked coordinates and so misses this closed point. The kernel
sequences defining U locally add precisely the original divisor
lines and sums of earlier ones there. This proves the required
local description, including depth at least h−1, and the cited
rigidity argument applies over F.

## A rigid kernel

Use the evaluation exact sequence

    0 → T → P=U⊗_F Hom_X(U,Q) → Q → 0.

It is onto by a fiber map. We have Ext¹(P,P)=0. The groups
Extⁱ(Q,P) vanish for i=0,1,2 by depth. Moreover

    Ext¹(Q,Q) → Ext¹(P,Q)

is injective by the tests. Hence every map T→Q extends to P
and lifts along P→Q, by universal evaluation. Applying Hom(T,−)
to the sequence and using Ext¹(T,P)=0 gives Ext¹(T,T)=0.

Every endomorphism of T induces an endomorphism of Q since its
composite to P extends uniquely to P by the first two depth
vanishings. This gives a unital surjection End(T)→E. Indeed
the E-action by postcomposition on the multiplicity in P
induces every scalar on Q and preserves T. Thus some
indecomposable summand of T has residue division algebra E,
by passing to the semisimple quotient.

This last conclusion also gives a rigid indecomposable module
with that residue division algebra. Use the stable equivalence
with the periodic category, take a representative with no
projective summands, and note that the ideal of projective
factorizations lies in the radical on such an indecomposable.
Its orbit under W from the marked construction is rigid since
T is a rigid sheaf. Thus a 2-cluster tilting subcategory can
even be chosen containing this particular module by the
[individual criterion](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md).
Here F is countable, all W-orbits are finite and the marked
construction proves individual presentability over F. We make
this choice separately for each E.

## Over E the kernel moves

Write q for the rational point of X_E with the displayed
coordinates. Use the exact sequence over E

    0 → Y → P′=U_E⊗_E Hom_{X_E}(U_E,k(q)) → k(q) → 0.

Its restriction to F is the sequence defining T by adjunction.
Suppose E/F is inseparable. Then f′=0, so a↦1 defines an
F-derivation of E. At q the tangent vector moving a with
velocity one and fixing the other coordinates is nonzero. It
annihilates the differential of **every** F-equation through
that point by applying this derivation to the value of the
equation. Thus the corresponding nonzero element of

    Ext¹(k(q),k(q))

maps to zero in Ext¹(P′,k(q)), using the local divisor-line
description of U and the same two-term calculation. Hence some
map Y→k(q) does not extend across P′. Such a map cannot lift
to P′ either, since Ext¹(k(q),P′)=0 makes every map Y→P′
extend across P′. The connecting homomorphism gives a nonzero
element of Ext¹(Y,Y).

## Exclusion over every further extension

Fold Y and T into the periodic categories. The [restriction
obstruction](2027-01-01-052902-cluster-tilting-under-algebraic-scalar-extension-and-a-test-for-failure.md#restriction-kills-all-extensions)
works verbatim in these categories. For clarity, identify them
with the homotopy categories of periodic complexes in add of
the split tilting bundle as in the marked construction. Scalar
extension and finite restriction correspond to the termwise
operations. Indeed these are exact on sheaves and act on those
complexes, and finite restriction preserves the prescribed
additive class. The Hom complexes give flat base change and
both adjunctions with finite restriction. The [descent of rigid
complexes](2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md#descent-of-rigid-complexes)
gives models over the algebraic closure of F inside any larger
algebraically closed field. For a model over a finite extension
the local factor filtration used in the restriction obstruction
gives triangles, since the sequences of complexes are split in
each degree. Hence the summand argument applies as well.

It follows that over every k/E the folded Y_k cannot be the
third term in a triangle whose first two terms are rigid.
This precludes 2-cluster tilting by taking a right approximation
of a representative over Γ_k and using its kernel. This argument
needs no compatibility of the stable equivalences for different
fields. Every algebraic extension which is not separable contains
such a finite simple E. The other two cases, separable algebraic
and transcendental, are exactly those proved in the marked
construction.
