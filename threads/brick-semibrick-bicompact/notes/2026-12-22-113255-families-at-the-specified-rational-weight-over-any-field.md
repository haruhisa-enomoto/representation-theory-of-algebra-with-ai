# Families at the specified rational weight over any field

Date: 2026-12-22T11:32:55+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let B be a finite-dimensional algebra over **any** field k.
For a rational weight θ on finite B-modules the following
are equivalent.

1. The semistable category at θ has no finite-dimensional
   algebra model, i.e. it is not equivalent to mod C for
   any finite-dimensional k-algebra C.
2. There are infinitely many θ-stable types.
3. There are infinitely many θ-stable types of one
   endolength.
4. The weight θ is missing from the two-term silting fan.

In 3, for infinite k one can take |k| types of **one
ordinary class** as well. For finite k one can take
representatives whose scalar extensions to the algebraic
closure are each a direct sum of distinct Frobenius
conjugates of one geometrically stable object, with the
same geometric dimension for all representatives' factors.

This uses the [specified-weight theorem over algebraically
closed fields](2026-11-28-133104-stable-families-at-the-prescribed-missing-weight.md)
and the field techniques of the [varying-weight
theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).
Here we preserve the weight. The latter theorem can also
bound the endolength of its members in terms of a projective
presentation by allowing a change of weight.

We have 3⇒2⇒1⇒4, the last by the semistable description
and reduction at a covered weight used in the cited proofs.
For 4⇒3 multiply θ by a positive integer to write it as
a difference of projective Hom dimensions. Write
F for the algebraic closure and θ_F for the weight obtained
by extending these projectives.

A missing θ stays missing over F. Indeed coverage there
gives, after clearing denominators, a presilting differential
of a positive multiple of this class in the prescribed
projectives, cancelling common terms or adding contractible
summands. To see that one can use the prescribed pair,
equal projective differences become isomorphic pairs after
adding possibly different common projectives. Equivalently
take the minimal two-term presilting complex, whose terms
share no indecomposable projective by the radical test,
and enlarge to the prescribed terms by an identity summand.
For infinite k surjectivity of the tangent map
(s,t)↦tp−ps at a differential p is open over k and so
holds at a k-point if it holds over F. For finite k use
the [Frobenius descent of that open orbit](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md#frobenius-descent-over-a-finite-field).
Thus coverage would descend. No splitting of B is needed.

Over F we now have infinitely many θ_F-stables of one
class by the specified-weight theorem. For finite k the
Frobenius descent in the same link applies to these stable
types. Restrict a field-of-definition model, then take a
simple semistable subobject over k. Over F the endomorphism
ring of this chosen object splits as a product of copies
of F by the finite division ring theorem and separability.
Thus each conjugate occurs once. Different orbits give
distinct ground types, each of endolength the common
geometric dimension.

Suppose k is infinite. We give details on bounded degrees
to include imperfect fields. In the finite-type geometric
stable locus in a fixed dimension one may choose a curve
meeting each orbit only finitely often. Indeed
all stable orbits of that dimension have the same dimension
r, since their stabilizer is the scalar group. Start with
an irreducible component of the stable locus of dimension
greater than r. Such a component exists, since otherwise
each component contains at most one dense orbit and cannot
contain any smaller orbits. At a smooth point take a
locally closed smooth curve through it with tangent
transverse in the sense of **not contained** in the orbit
tangent space. One obtains it by cutting with hyperplanes
of independent differentials on the component, then
passing to an irreducible open neighborhood. The orbit
tangent spaces have constant rank, given by infinitesimal
changes of basis with kernel the scalars. Shrink the
curve so that noncontainment holds everywhere. No orbit
contains an open of this curve. Since orbits are locally
closed, every orbit meets the curve in a finite set.

Choose a nonempty affine open of the resulting curve.
It and the family are defined over some finite extension
L/k inside F. Noether normalization, after enlarging L
if necessary, gives a finite surjection to the affine
line. Over the |k| parameters in k choose geometric points.
Their residue degrees over L are uniformly bounded by a
module-generator bound for the finite map. The isoclasses
therefore include |k| distinct Galois orbits, since the
fibers of isoclass on the curve are finite and each
Galois orbit is finite.

Restrict each model over its finite field of definition
to k. After extension to F the restriction is filtered
by conjugate geometric stable factors. This follows by a
composition series of the scalar tensor algebra with F,
also in the inseparable case. Conjugates preserve the
weight since it comes from k. Thus the restriction is
semistable, testing ground submodules by extension.
Take a simple subobject in its semistable category.
After extension to F this is a semistable subobject
because it has weight zero inside a semistable object.
Its stable constituents belong to the chosen orbit.
Different orbits give different k-types, while their
ordinary dimensions are bounded by the common degree
bound times the geometric dimension. Only finitely many
ordinary classes and endolengths occur. This proves 3
with the claimed cardinality.
