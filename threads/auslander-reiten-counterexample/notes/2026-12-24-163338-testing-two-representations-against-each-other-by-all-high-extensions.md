# Testing two representations against each other by all high extensions

Date: 2026-12-24T16:33:38+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

An enumerable list of invertibility tests can be imposed on
a **pair** of representations. We make the list govern exactly
when all high Ext groups from one to the other vanish. Moreover
one can make these the only possible sources of counterexamples
to generalized Auslander–Reiten on the whole output algebra,
including a symmetric version. This allows the tests to see
which field conjugates can occur together.

## 1. Statement

Use finite left modules over a field k. Start with a finitely
presented associative unital algebra L with finitely many
letters x₁,…,x_h. For a pair of L-modules U,V use operations
on Homₖ(U,V) of the form

    φ ↦ x_i(V) φ,                   φ ↦ φ x_i(U).

A test is invertibility of a finite square matrix of polynomials
in these operations. Thus a test on a field extension uses
**linear maps over the working field**, without requiring
intertwining. Allow a computably enumerable list of tests
with coefficients generated as a ring by a fixed finite
list of constants in k and the integers. They are specified
by expressions, so the program itself need not decide equality
in k. Over a finitely generated subfield arbitrary computable
coefficients are possible by clearing scalar denominators.
Say U,V pass if they pass all tests in the indicated order.

There is a split finite-dimensional algebra C, with radical
sixth power zero, and a full exact embedding T of finite
L-modules in C-mod. The image is cut out by finitely many
isomorphism tests on projectives and vanishing at specified
vertices. For bounded finite C-complexes X,Y with cohomology
in this image, write H^iX=T(U_i), H^jY=T(V_j). Then

    Hom(X,Y[n])=0 for n≫0     ⇔     U_i,V_j pass for all i,j.            (1)

Maps are taken in the derived category. For X=T(U), Y=T(V)
which pass, Extⁿ_C(X,Y)=0 already for n>2.

There are connected ordinary B and symmetric R over k with

    GARC fails   ⇔   some nonzero finite L-module U passes with itself   (2)

on both algebras. All assertions, including exclusion of
other witnesses, hold on the very same tables after any field
extension. GARC means that if Extⁱ(M,M⊕regular)=0 for i>n
then pd M≤n. Equivalently failure requires infinite pd and
eventual vanishing, since a finite resolution ending in
positive degree gives nonzero Ext into the regular there.
The witnesses supplied by (2) pass this vanishing already
above degree two. We make no claim of a similar finite
detection criterion for *testing* those vanishing groups.

## 2. Two layers of arrows for L

Use three copies of a vertex in successive layers, with
a link a and the letters along each step. Impose commutation
of the letters with the links. Use auxiliary letters for
subproducts to reduce the finitely many equations to degree
at most two, and impose them, padded by links, between the
extreme layers. Call this algebra D. Its radical has cube
zero, it is split and it has global dimension at most two.
Indeed the projective kernel of the first arrow step in a
simple resolution is supported on the last layer. On inverting
the links the modules are exactly the finite L-modules.
Write jU for the diagram with links identities.

Use α₀,α₁,…,α_h for the first step link and original arrows
of D. We may add a fixed finite list of multiples of the link
for the constants of §1. The following observation will
prevent different cohomology degrees from cancelling in (1).
Take just the first-step diagram, forgetting the last layer.
This is an exact functor into representations of a Kronecker
quiver with several arrows. In its derived category every
bounded object splits as the sum of its shifted cohomologies.
Indeed the quiver algebra has global dimension at most one
and the successive truncation triangles split by this bound.
Thus **any exact functor out of that first-step diagram
category** takes such a complex into the derived sum of its
values on cohomology. The assertion holds also with auxiliary
arrows or fixed multiples of the link.

## 3. A middle algebra and two exact functors

We construct an algebra H and bimodules

    {}_H P_D,                   {}_D Q_H

projective on the D-sides. They depend on the two presentations
and on the program of §1. The two functors

    P⊗_D−,                    Hom_D(Q,−)

to left H-modules will factor exactly through the first-step
diagram of §2, with

    Extⁿ_H(P⊗_D jU, Hom_D(Q,jV))=0 for n≫0
                          ⇔ U,V pass.                                 (3)

In the passing case the vanishing holds for n>0.

First linearize the tests by successive intermediate entries,
as in [the linearization of the return test](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#5-making-the-list-depend-on-a-parameter).
The new variables have triangular equations with identity
diagonal, so elimination recovers the original tests.
An identity block may be added at will. Equivalently the
tests are tuples giving maps on rectangular matrices

    φ ↦ ∑_i A_i(V) φ Z_i(U),                                          (4)

where φ has a finite list of columns of maps U→V, the A_i
are drawn from the arrows α_i (including identity) evaluated
on jV, and Z_i are square block matrices of polynomials in
the letters of U and the constants. A row of maps φ here
means a map from U^l to V. Right composition reads blocks
in the usual matrix order. The A_i act on the output V.
In particular linearization in the V variables suffices.
A reordering of words accounts for precomposition being
an opposite action.

Use [the polynomial matrix tape](2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md#4-one-tape-over-ℤ)
with the letters of U present at the start as additional
registers. They act on a factor U, tensored with identities
on the tape, and are retained by tensoring with each fresh
identity. The constant registers can be obtained in the
same way. At output times the machine can form **polynomial**
entries on U. To do so multiply an accumulator by the letter
registers in a prescribed word, use a binary matrix unit for
the desired block, and sum, taking signed repetitions. These
registers are disjoint from the controls. Use repeated prints
of every desired test interleaved effectively, with the
identity test during preparation. Stop at no final time.
As in [reading every printed map](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#4-reading-every-printed-map),
pad to powers of two by the identity test and repeat by
tensoring with identities on unused factors. Thus (4) on
the current space is a sum of copies of the desired test
and identities. The identity at time zero is harmless.
All these registers are obtained from one fixed matrix
polynomial substitution σ growing the space by a fixed
integer b per step, starting with a tuple on k^c⊗U whose
entries are linear combinations of the original x_i(U)
and the identity. The starting coefficient c is fixed.

Take for H the **two**-vertex algebra of
[the one-syzygy substitution](../../representation-at-infinity/notes/2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#2-the-algebra),
without adjoining a source. It has radical cube zero.
Write z,x₁,…,x_a for its parallel arrows, using x_i now
as machine labels, and I for its square-zero coefficient.
Let M_n be the tuple space after n steps. Write X(M₀)
for the module of [the kernel calculation](../../representation-at-infinity/notes/2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#3-the-module-and-its-kernel).
Use P⊗_D jU=X(M₀). This is literally the value of a
bimodule on jU, with a well-defined exact functor on
arbitrary first-step diagrams. To see this, its spaces
at 0,1 in H in the notation of that calculation are

    M₀^b,              M₀^a ⊕ ⊕_{t,w} c_{t,w} M₀.

Use the **first** diagram vertex for the factor U in M₀^a,
the **second** for all other occurrences. Only the actions
of u_{t,w} on M₀^a go between them. On column i these
are c_{t,w x_i} times the identity minus c_{t,w} times
the initial register x_i(M₀). Use α₀ for the identity and
first-step arrows for the registers, with their fixed
coefficients. The H relations still hold. In particular
the images of z and x_i stay in the c-part, the ideal I
squares to zero and all required actions of c_{t,w}
are zero. The terms are sums of vertex evaluation functors,
so the resulting P is right D-projective.

For Q use the right H-diagram of
[the printed row](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#4-reading-every-printed-map)
in **left** D-projectives. More explicitly let E=D e₁
and F=D e₀ for the second and first diagram vertices.
The indicated arrows give maps A_i:E→F whose precomposition
on jV gives A_i(V), with zero for unused registers.
Set

    Q₁=E^a,                    Q₀=F ⊕ E^{a²−1}.

Kill I. On an array y_{i,j} in E, the sum of the right
actions of the arrows x_i on the respective rows gives

    0 in F,          y_{i,j} for i≠j,          y_{i,i}−y_{1,1} for i≥2.

Let z send a row y to −∑ A_i y_i in F and zero elsewhere.
This defines Q and gives the other exact functor of §2.

To check (3), resolve X(M₀) using the successive kernels
X(M_n). On tensoring with Q all differential entries in
I disappear. Between degrees n+1 and n the remaining block
has columns

    x_i ⊗ 1 − z ⊗ x_i(M_{n+1}).

Indeed the term at degree n is induced on the two vertices
from M_{n+1} and M_n^a, respectively. The arrows act
between the second summand at n+1 and the first at n.
Thus distinct blocks occupy **disjoint** summands, leaving
only an unpaired summand at zero. Eliminate the off-diagonal
and difference outputs of Q, leaving the common entries.
The resulting map is ∑ A_i⊗x_i(M_{n+1}) on them. Applying
Hom_D(−,jV) computes exactly (4) at step n+1. This computes
the cochains of (3) by tensor-Hom adjunction. Every failed
test repeats in arbitrarily large degrees, each on its
own two-term summand. If all pass there is no positive
cohomology at all. This proves (3).

## 4. Putting the two inputs in one module

Take the triangular algebra with consecutive diagonal blocks
D,H,D. The arrows from the first to middle and middle to
last are P,Q respectively, with composite zero. From first
directly to last use the regular D-bimodule. This is C.
The radical power bound follows from the diagonal bounds
and the vanishing of every product using two cross-block
arrows. Impose the following selection conditions.

* The middle block is zero.
* The direct regular arrow is invertible.
* The links in the D diagrams are invertible.

The direct condition is just one invertible map on each
vertex using the diagonal idempotents in the regular
arrow bimodule. Thus these are the asserted finite tests.
The resulting module T(U) has jU in both D blocks with
direct arrow the identity.

Write i₀,i₁,i₂ for extension by zero from each diagonal
block. For bounded D-complexes L,N there is an isomorphism

    RHom_C(i₀L,i₂N) ≃ RHom_D(L,N)[−1]
      ⊕ RHom_H(P⊗_D L, Hom_D(Q,N))[−2].                                (5)

Indeed induction from the first block maps onto i₀L
with kernel the direct sum of i₁(P⊗_D L) and i₂L,
using the zero composite. The induction uses no higher
tensor since P is right D-projective. Maps from the
induction to i₂N vanish by adjunction. For the i₁ term
use derived induction from H. The triangle has first
term i₂(Q⊗ᴸ_H(P⊗_D L)), middle term the induction and
last term i₁(P⊗_D L), by restriction to the blocks.
This gives the second summand by adjunction since Q
is left D-projective. The same triangles give the usual
derived maps between two i₀ objects, and i₂ is fully
faithful by induction. Maps from i₂ to i₀ are zero.

Every selected complex has a triangle from its last
component extended by zero to itself to its first
component extended by zero. The middle component is
acyclic, so take the last component as subcomplex and
project the quotient to the first. In all sufficiently
high degrees maps from X to Y are therefore exactly
those in (5) with L the first component of X and N
the last of Y. This follows by the long exact sequences
since gl.dim D≤2. On the second summand of (5) we can
split both inputs by §2, precisely because both functors
in §3 factor through the first-step diagrams. Now (3)
proves (1), without imposing any formality assumption
on the original complexes.

For T(U),T(V) themselves with all tests passing there is
one detail in degree three. When replacing the first
components by the whole modules the direct arrow is an
identity. In the triangle for T(V), the connecting map
from Hom_D(jU,jV[i]) into the first summand of (5) in
degree i+1 is the identity up to sign. Indeed this triangle
is the pushout of the induction sequence by projection
to the direct summand i₂(jV). Thus maps from i₀(jU)
to T(V) are the second summand of (5) alone. Maps from
i₂(jU) to T(V) are the usual derived maps in D. Both
groups vanish in degrees above two by (3). Applying
the triangle for T(U) proves the asserted bound.

## 5. Excluding other counterexamples

Apply [selection](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#1-statements)
to the listed finite tests, with no added shifts. On the
ordinary output B, take a high enough syzygy of any GARC
witness to have zero positive regular Ext. It is still
nonprojective and has eventual vanishing of self-Ext by
dimension shifting in both variables. It gives a nonzero
bounded complex with selected cohomology and eventual
vanishing of self-maps. On the symmetric output R,
exponential growth rules out every object outside the
stable pairs of that construction. For a pair (X,ξ),
high extensions agree with those of X. This follows
from the [stable map sequence](../../representation-at-infinity/notes/2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#3-all-stable-objects-with-a0)
since both negative map spaces eventually vanish.
Thus again there is a nonzero bounded complex satisfying
(1) with Y=X. Any nonzero cohomology gives a U passing
with itself. Conversely T(U) for such U inflates to a
witness on both algebras, with the asserted bound and
infinite pd. On B its whole derived regular dual is zero.
On R the stable section detects the nonzero object.

The field assertions use the split C and the same choice
of the isolated simple over the prime field as in
[the field construction](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#3-realizing-root-conditions).
The proof of (1) and all finite selection conditions work
unchanged after extension. This proves (2).
