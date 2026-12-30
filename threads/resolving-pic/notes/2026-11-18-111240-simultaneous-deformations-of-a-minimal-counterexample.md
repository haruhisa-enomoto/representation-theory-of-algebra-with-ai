# Simultaneous deformations on the two sides of a core

Date: 2026-11-18T11:12:40+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ. Write Law(a) for the affine scheme of associative algebra
structures on a fixed a-dimensional space with a prescribed nonzero unit.
Let T generate the core of a finite complete hereditary pair over A and
put B=End_A(T)^op. The laws of A and B have a common pointed scheme of
finite type whose two projections are smooth at the given point. On
an open neighborhood in this scheme the displayed bimodule generates
a complete core on the left with the original counting defect. Its dual
generates a complete core on the other side with the opposite defect.

If PIC fails there is a pair of basic connected algebras A,B with the
following property. In the **full** law space of each algebra there is an
open neighborhood consisting entirely of basic connected geometric fibers
with the same number of simples as that algebra and a pair with the same
nonzero defect as on that side. The two neighborhoods are images of the
same smooth correspondence. In particular every one-parameter deformation
of either algebra stays basic and connected on the geometric generic fiber
and preserves its simple count. The simple quotient of the universal
algebra over each reduced neighborhood is a finite étale algebra.

## The scheme of commuting actions

Fix the spaces of A, B, and T. In addition to the two unital laws,
parametrize commuting unital actions of A on the left and of B on the
right of T. This is an affine scheme of finite type given by matrix
equations. At our point both actions identify their algebras with
the opposite action's full commutant, by the faithful balance of a
[good Wakamatsu module](2026-10-08-195746-good-wakamatsu-equivalences.md).
Both actions are self-orthogonal (use T as a right B-module, or its
dual as a left B-module). Shrink around the point so that the actions
are injective on fibers and both centralizer dimensions are at most their
initial values. Such a neighborhood exists by rank minors. Commutation
then gives equality on all geometric fibers.

Here are details of smoothness of the projection to Law(dim A).
Consider a small extension S' → S of local Artin ℂ-algebras with common
residue ℂ, having kernel I killed by the maximal ideal. Suppose the
commuting actions and laws are given over S with the stated special point,
and a lift of the A-law to S' is prescribed. The usual multiplication
error for a unital lift of the left action on the fixed free T-space
is a bar 2-cocycle for Ext_A²(T,T) tensor I. Correcting the action by
a 1-cochain kills the error because this Ext group vanishes; this is the
[special-module obstruction calculation](2026-11-18-103931-lifting-complete-pairs-in-algebra-deformations.md#lifting-a-special-approximation-over-a-prescribed-lattice)
with coefficients I.

Endomorphisms of the S-module with its algebra action lift across the
extension too. Given a matrix lifting an intertwiner, its commutation
error is a bar 1-cocycle with coefficients End_ℂ(T) tensor I. It is a
coboundary since Ext_A¹(T,T)=0. The kernel of centralizer reduction is
End_A(T) tensor I, since a matrix with entries in I only sees the
special action. Induction over small extensions therefore gives a free
centralizer of rank dim B: lifts of a special basis span (lift through
each small extension, including its basis times I), and the computed
kernel gives precisely the length of the corresponding free module.
In particular the right action over S identifies B_S^op with the
centralizer there, by reduction and equality of free ranks. Lift its
frame to the centralizer over S', keeping the unit fixed, and transport
the opposite multiplication to the fixed B-space. This lifts the full
diagram. Exchanging the two actions gives the same lifting test for the
projection to Law(dim B). Both projections are smooth at the original
point by the [pointwise infinitesimal lifting criterion](https://stacks.math.columbia.edu/tag/02HY).
Restrict to the common smooth locus.

## Keeping the specified bimodule as core

Fix an integer δ. In the commuting-action scheme above require that the
geometric fiber of T generate the core of a complete hereditary finite
pair over the left algebra and that s(B)−s(A)=δ. Here s counts simple
isoclasses. This locus is open.

First, it is a union of constructible subsets. Use the [finite certificate](2026-10-21-031616-finite-completeness-certificates.md)
with the specified module T as core generator, allowing multiplicities
or recording reciprocal additive membership with a basic generator.
When the simple quotient is unmarked, also specify a basis for a
nilpotent two-sided ideal and an isomorphism from the quotient onto a
product of full matrix algebras. This determines the radical and supplies
the complete list of simple modules via the defining column representations.
Specify such quotient types on both sides to test δ. For fixed sizes all
conditions are rank tests or polynomial identities in finitely many
entries, so projection gives a constructible image. Existence is
unchanged by further algebraically closed scalar extension.

Second, the locus is stable under generization. As in the
[trait argument for certificate loci](2026-11-18-104142-open-locus-of-positive-counting-defects.md#passing-to-generizations),
it suffices to pass across codimension one along an integral subvariety.
Use the completed normalized trait and extend its residue coefficient
field to its algebraic closure. Apply [defect invariance](2026-11-18-105144-deformation-invariance-of-the-counting-defect.md)
over this algebraically closed characteristic-zero residue field. The
proof there uses a split special fiber, ramification to split the generic
fibers, and the lattice and localization arguments, all valid over this
field. The T-family already on the trait is the required rigid lift:
Ext¹(T,T)=0 identifies any two lifts at each order by successive
conjugations, also for a core with repeated summands. Its geometric
generic fiber thus generates a complete core with the same defect.
The centralizer identifications ensure that the count of core summand
types is s(B) on both fibers. Descent of the constructible witness gives
the assertion over the geometric function field of the chosen subvariety.

A generization-stable union of constructible subsets of this Noetherian
scheme is open: in each component of the closure of its complement, a
constructible subset containing the generic point would contain a dense
open, contradicting density of the complement there. The complement is
specialization stable and hence contains the whole component. This proves
the assertion. The good-module counterpart gives the stated core on the
right by vector-space duality. Denote by O the resulting common smooth
open neighborhood for the initial defect.

## Minimization on both sides at once

Assume a nonzero defect occurs. First pass to a basic algebra and a basic
core, minimizing dim A + dim B over all basic counter-pairs. Subject to
this minimum, maximize s(A)+s(B), which is bounded by that dimension sum.
The construction is symmetric because the counterpart reverses the sign.
The two algebras are connected: for a block product the pair decomposes
using direct summands and the core decomposes with it. Faithful balance
identifies the other block product via the endomorphisms. A nonzero total
defect leaves a nonzero block defect, strictly decreasing the sum if
there are several blocks.

Every closed point of O still gives a counter-pair with the original
two dimensions. Passing to basic representatives on both sides can only
lower them. More explicitly, Morita transport on the left preserves the
endomorphism algebra of the transported T. Removing repeated summands
of that module replaces its endomorphism algebra by its basic corner.
A nonbasic algebra strictly decreases in dimension on passing to its
basic corner. Thus both algebras at the new point were basic, by
minimality. Block decomposition likewise gives connectedness at each
closed point. These conclusions extend to geometric fibers: nonbasicness
is constructible by quotient types, and a nontrivial central idempotent
is an existential matrix condition, so either failure would occur at
a closed complex point.

For a basic complex algebra D the rank of the trace pairing
(x,y) ↦ Tr(L_xy on D) equals s(D). The radical lies in its kernel, and
on the split semisimple quotient the form is diagonal with strictly
positive integer entries: filter the regular representation by its simple
constituents, all of which occur. This works over every algebraically
closed field of characteristic zero. Nonvanishing minors thus allow us
to shrink O around the given point so that neither simple count drops.
Maximality of their sum prevents either from increasing at a closed
point, hence at any geometric point by constructibility. The two smooth
projections are open maps, and their images give the asserted full
law-space neighborhoods. For a geometric point of an image, a witness
on an algebraically closed extension descends by the same finite
certificate. Every trait centered at the given law has its generic
point in its neighborhood.

Over either reduced image the trace form has constant rank. Its kernel
is therefore a subbundle J and on geometric fibers it is the radical.
The ideal identities, uniform nilpotence of J, and commutativity of the
quotient follow fiberwise since the base is reduced and the bundles
are locally free. The quotient is finite locally free with geometrically
étale fibers, hence finite étale. Étale locally, its simple characters
can consequently be labeled throughout the neighborhood.

## A direct exclusion at each vertex

Write J for the radical of either extremal basic algebra and e for any
primitive idempotent. Then

    { z ∈ eJe : Jz=zJ=0 } ⊆ J².

Indeed take a violating z in a full primitive idempotent system containing
e. Choose a cornerwise vector-space complement to kz in J containing J².
Its sum with the span of the vertex idempotents is a unital subalgebra D.
Now deform only z² from zero to tz, keeping the products with D through
the character at e. In the free algebra family on D[[t]] ⊕ k[[t]]z,
associativity follows from that character. On the generic fiber z/t is
a central idempotent, giving D((t)) × k((t)). This contradicts the
connected-neighborhood property on that side.

The reduction leaves the basic connected components where both simple
quotients persist. A deformation breaking one of these conditions rules
out an extremal counterexample; no such deformation has been constructed
for every remaining pair.
