# A symmetric failure can be isolated in two parameters at cutoff one

Date: 2026-12-24T17:24:10+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let a symmetric family be a finite free algebra over
a polynomial ring with a perfect symmetric associative
pairing. At cutoff n failure means a nonprojective
finite module with Extⁱ(M,M)=0 for i>n. At zero this
is failure of Tachikawa II. Ask for the locus where
**some** such module exists. For necessity use geometric
points in all algebraically closed extensions. Our
examples will give the indicated answers at arbitrary
field-valued points.

Here is a distinction between all three ranges of n.

| Cutoff | Maximum number of parameters in which failure can be confined to the origin |
| --- | --- |
| 0 | 1 |
| 1 | 2 |
| ≥2 | Unbounded |

The first row is [the trace determinant theorem](2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md),
the last [the marked step construction](2026-12-24-170931-a-uniform-classification-for-all-cutoffs-from-two-onwards.md#4-consequences).
We prove the middle row. More generally, every irreducible
component of a closed geometric failure locus at cutoff one
has codimension at most two. Conversely **every rank-drop
locus of a polynomial matrix with one more row than columns**
occurs. At such a drop by h≥1 there is a nonprojective
with precisely h independent positive self-extensions,
all in degree one. Off this locus every ordered pair
of nonprojectives has exponentially growing high Ext.
The constructions used below have status proved/agent.

## 1. Four terms attached to an unobstructed module

Over an algebraically closed field F suppose there is a
failure at the origin of a three-parameter family. Work
over U=F[[x,y,z]] with the completed algebra B, and let
M be a witness there on the residue field. Since
Ext²(M,M)=0 the [matrix lifting argument](2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md#3-the-determinant-on-a-symmetric-family)
lifts M to a B-module L free of finite rank over U. It
corrects the product defect one order at a time by a
bar coboundary. It needs no rigidity in degree one.

Consider the ordinary bar cochains for self-maps of L.
They are finite free in each degree. From degree two
onwards the complex is split exact and remains so under
any base change. Indeed exactness in a residue degree
gives unit minors on both adjacent arrows with ranks
adding up to the middle size. Splitting off their
identity blocks and using the zero composite gives
the assertion. In particular the kernel E in degree
one of the differential into degree two is free and
commutes with base change. Write P=End_U(L), the term
in degree zero, and d:P→E. Use D for U-duality. There
is a complex

    DE ──Dd──→ DP ──Φ──→ P ──d──→ E.                                  (1)

In fact DP identifies with DL⊗_U L, and symmetry gives
DL≃Hom_B(L,B). The map Φ sends φ⊗v to the map
w↦φ(w)v. It gives intertwiners, so dΦ=0. The image of
Dd is the span of the relations for tensoring over B
since the dual of the first bar differential imposes
exactly those relations, and E is split in cochains.
Thus Φ Dd=0.

At a field fibre the image of Φ is precisely the space
of endomorphisms factoring through projectives. On any
projective fibre (1) is exact everywhere. Indeed d is
onto by vanishing of Ext¹, Φ maps onto its kernel, and
the remaining exactness follows by duality of dimensions
of the terms and the complex identity. Conversely if
the identity belongs to the image of Φ, the module is
projective. Notice that no assumption on the dimension
of its endomorphism space was needed.

## 2. The identity cannot disappear on a punctured three-space

Suppose there is no other failure, even after restricting
to a Zariski neighborhood of the origin, and using
geometric points. Then every fibre over a nonmaximal
prime of U is projective for the lift L. Indeed it has
the vanishing above degree one and the three parameters
are not all zero. Every polynomial nonzero at the origin
is a unit in U. One may extend the residue field to an
algebraic closure for this argument, since projectivity
descends by the equations for a splitting.

By (1) the complex is exact over U_x,U_y,U_z and their
pairwise and triple intersections. For example exactness
in the fields gives local split exactness by the same
unit-minor argument. Choose elements a_x,a_y,a_z of DP
over these respective rings mapping by Φ to the identity.
On an overlap write

    a_i − a_j = Dd(b_{ij}).

Here b_{ij} in DE over the intersection is unique by
injectivity. The resulting differences satisfy the
cocycle identity.

On this cover every such cocycle of a free module is
a difference b_{ij}=b_i−b_j with b_i over U_i. To see
this in a basis, expand in Laurent series in three
variables with a common lower bound on exponents.
Terms with two negative exponents can occur on only one
of the three pairwise overlaps and hence vanish by
the cocycle identity. Terms with one negative exponent
can be assigned to the series on the corresponding
one-variable localization, with the two signs dictated
by the identity. Terms with no negative exponents
are ordinary differences, obtained by choosing one
of the three components zero. This proves the claim.

The elements a_i−Dd(b_i) therefore agree on overlaps.
Their common value is in DP over U, since an element
in all three one-variable localizations has no negative
exponents. It maps by Φ to the identity. Reduction at
the origin contradicts nonprojectivity. This proves
the obstruction.

More generally, suppose the full failure locus is
closed in an affine space of dimension r and has a
component of dimension s≤r−3, working over an
algebraic closure. Take its generic point, with values
in an algebraic closure F of its function field. Fix s
coordinates forming a transcendence basis, and all but
three of the remaining coordinates, at their values
at this point. This three-space meets the component
in a finite set: each remaining coordinate is algebraic
over the fixed independent ones by an equation with
leading coefficient still nonzero there. Every other
component can be removed by an open neighborhood of
the point. Remove the other finitely many points of
intersection as well, translate to the origin and
apply the obstruction. This proves the codimension
bound for every component.

## 3. A connective algebra for a rectangular matrix

Work over the polynomial ring over ℤ on the entries
of an (s+1)-by-s matrix U, s≥1. Write R for this
base. We will substitute the desired polynomials
only at the end. Use the dg algebra D in degrees
−2,−1,0 with underlying complex

    R^s ──U──→ R^{s+1} ──δ──→ R,           δ(v)=det[U | v].

The unit is 1. For v,w in degree −1 take their
product to have i-th entry

    det[U with column i replaced by w | v].

All other products in strictly negative degrees
vanish. These formulas define an associative dg
algebra. Associativity on three negative degrees
is immediate. For the differential rule use

    U(vw)=δ(v)w−δ(w)v,

by expanding w in the columns of [U | v] when
invertible and then using the polynomial identity.
In a product involving a degree −2 element z one
needs v(Uz)=δ(v)z, directly by the replacement
formula, with the opposite sign for (Uz)v.
The remaining rules follow at once. The polynomial
identity argument over the integral polynomial ring
allows every characteristic.

On a field at full column rank this complex is exact.
At a rank drop h=s−rank U≥1 its cohomology dimensions
in degrees −2,−1,0 are

    h,               h+1,              1.                              (2)

At s=1 this is just the two-parameter Koszul algebra
up to the choice of basis. In general give the matrix
entries weight one, the generators in degree −1
weight s, those in degree −2 weight s+1, and the unit
weight zero. Both the differential and multiplication
preserve this auxiliary grading.

## 4. Retaining exactly these self-maps

Take the fixed integral algebra K and one-dimensional
left simple S of [the integral input](2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md#3-the-fixed-integral-example),
using K' there. Over every field it is injective
of infinite grade. Put

    Q = R × (K⊗_ℤ D).

Use [ordinary realization on the left](2026-12-24-125944-keeping-the-whole-category-of-infinite-grade-in-an-ordinary-realization.md#1-ordinary-realization)
in a family, with K and S of weight zero. It gives
a finite free R-algebra A. Here are details of the
uniform assertions. In each of the two steps choose
homogeneous generators of the uppermost cohomology
of the base dual and shift the copies of the extra
projective in auxiliary weight as in [shortening in
families](2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md#2-ordinary-free-tables).
The last cokernel commutes with specialization. The
generators need only span in the fibres, since that
is what gives surjectivity on the uppermost Hom and
the amplitude bound. The grading gives freeness of
the final table by lifting a homogeneous basis at the
zero matrix over ℤ as in that proof. Use the left
orientation in the first cited calculation. Its
infinite grade and full faithfulness arguments use
only inflation, adjunction and the generator triangle,
so apply also for spanning sets with redundant terms.
Off the rank drop every proper Q-module is perfect
since Q projects quasi-isomorphically to the field.
The same shortening argument gives finite global
dimension of A there.

At a rank drop use in the second block of Q the
object S⊗D, with field fibres understood. Its
derived regular dual is zero and its graded self-maps
are H*(D) as vector spaces. Indeed tensor a resolution
of S with the regular D, and use its finite range
to compute maps. The self-maps of S have cohomology
just the field in degree zero. Therefore after the
ordinary realization we have a nonzero bounded object
X with zero derived regular dual and the same graded
self-maps (2). They are still the self-maps in the
singularity category: projection is fully faithful
on objects giving zero maps to all perfects, by the
triangle on any denominator with perfect cone.

## 5. Symmetry recovers degree −2 in degree one

Use [the one extra vertex construction](../../representation-at-infinity/notes/2026-12-24-142656-one-extra-vertex-for-the-four-tests-of-total-acyclicity.md#2-adding-one-vertex)
over A with W=0. Recall that it takes the triangular
extension with row the dual of A and a new vertex
with two loops of radical square zero, then the
trivial extension by the dual and finally enough
loops paired at the new socle. These are free finite
tables over R, and the trace pairing is unimodular:
the last loops add an identity matrix to the pairing
of the trivial extension. The number of loops can
use the constant ranks. Call the connected symmetric
output B.

Away from the rank drop A has finite global dimension.
Both one-sided growth coefficients of every
nonprojective are positive by [the one-sided tests](../../representation-at-infinity/notes/2026-12-24-142656-one-extra-vertex-for-the-four-tests-of-total-acyclicity.md#5-the-two-fixed-points-and-the-one-sided-tests):
a minimal nonterminating tail with bounded regular
dual is impossible on either side. Here and in
using the growth formula remove projective summands.
Thus Ext on any ordered pair of nonprojectives
grows exponentially in all sufficiently high degrees.

On the rank drop use [the stable lift with zero
functional](../../representation-at-infinity/notes/2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#1-a-category-of-pairs)
of the object X just constructed. For a representative
module M of this nonzero stable object, and j>0,

    Extʲ_B(M,M) ≃ Hʲ(D) ⊕ Homₖ(H^{−j−1}(D),k).

This is the map sequence with its splitting for
the zero functional. Thus precisely degree one
survives, with dimension h. Substitution of any
polynomial matrix in the universal table proves
the assertions.

Furthermore if the rank-drop set has no component
of codimension zero or one, there cannot be **any**
failure at cutoff zero, even at a single point of
this set. For if there were one, take a plane through
that geometric point meeting the set in only finitely
many points locally. Such a plane exists by [the
two-polynomial slicing argument](2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md#4-a-plane-cannot-have-an-isolated-failure)
applied to the maximal minors with no common factor.
Remove the other points. Failure at cutoff zero would
be isolated on the plane, contradicting the determinant
obstruction. In particular on the two-parameter example
the actual first failing cutoff at the origin is one,
and all cutoff tests pass away from the origin.
