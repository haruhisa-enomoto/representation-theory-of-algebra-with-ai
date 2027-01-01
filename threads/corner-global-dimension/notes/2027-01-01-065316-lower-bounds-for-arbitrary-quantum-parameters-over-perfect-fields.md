# Lower bounds for arbitrary quantum parameters over perfect fields

Date: 2027-01-01T06:53:16+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let k be a **perfect field**, and Q a quantum complete intersection
with r≥1 powers mᵢ≥2 and arbitrary nonzero scalar commutations.
There is no finite-order or multiplicative dependence condition
on the scalars. Put

    a = 2r+1−⌈2∑ᵢ 1/mᵢ⌉.

Then c.gldim Q≥a whenever the mᵢ are totally ordered by divisibility
or ∑ᵢ 1/mᵢ≤1. We also have this bound for any collection of
exponents obtained from such a collection by appending any
number of 2's. The same bounds hold if Q is replaced by the
algebra on a product of arbitrary finite oriented cycles with
the given truncations and scalar commutations. Thus, for instance,

* all three dimensions equal 2r if ∑ᵢ1/mᵢ≤1/2,
* for powers m,n,2,…,2 all three dimensions equal h+3 or
  h+4 as in the
  [cyclic and quantum upper bound](2027-01-01-065140-quantum-and-cyclic-versions-for-two-powers-and-square-zero-variables.md),
  where h counts the additional square-zero variables.

Over an imperfect field the same **lower** bounds apply to every
host with separable semisimple quotient. We make no unrestricted
assertion over imperfect fields here.

## Specializing the host

The point is to specialize a proposed finite-dimensional host
itself. This is a different application of the finite-field
specialization method of the
[uniform derived generators](2027-01-01-050252-uniform-derived-generators-survive-arbitrary-commutation-parameters.md).
It gives lower bounds for the corner invariant and does not
by itself give lower bounds for stable dimension or for
Oppermann dimension.

More generally, let a finite-dimensional k-algebra R have
structure constants obtained from a fixed model finite free
over a finitely generated subring A of k. Suppose R=eHe with
H finite-dimensional of global dimension g and with separable
semisimple quotient. Then after replacing A by a larger
finitely generated subring of k, **every** specialization of
that subring to a field admits a host of global dimension
at most g.

Choose bases for H and for its radical J adapted to the quotient.
Include in the subring all the structure constants and coefficients
needed for these bases, the idempotent e and the given corner
identification. Explicitly the map H→H given by h↦ehe is a
linear projection. Record a basis of its kernel complementing
the images of the chosen basis of R and invert the determinant
of that full basis. The multiplicative identities and e²=e
persist, so the specialized corner is the specified algebra.

Record also the nilpotent ideal J and a separability element
of H/J. The defining identities for that element persist, so
the specialized quotient is still semisimple and the ideal
is still the whole radical. Finally record a projective resolution
of H/J of length g. Each projective is the image of an
idempotent on a finite free module, and the underlying exact
sequence of vector spaces is split. All the idempotents, maps
and vector-space splitting identities require finitely many
entries. Including them ensures that the specialized resolution
is still exact and projective. This proves the specialization
assertion, since the specialized semisimple quotient contains
all simple types. Over a perfect field the separability
hypothesis on H is automatic.

## Applying it to commutation parameters

For Q and the cycle algebras use the ordered standard monomials
or paths as basis and the Laurent monomials in the commutations
as structure coefficients, allowing zeros. Thus any proposed
host as above gives a host of the same bound for a specialization
over a finite field, by taking a maximal ideal of the enlarged
finitely generated ℤ-algebra. There all the commutations are
roots of unity.

For r≥2 the
[grid lower bounds](2027-01-01-043937-the-exact-stable-dimension-of-every-finite-abelian-p-group-algebra.md)
under the stated hypotheses use a detected parameter product
on the grid with chains of lengths mᵢ−1 in degree

    d = r−⌈2∑ᵢ 1/mᵢ⌉.

In the range ∑ᵢ1/mᵢ≤1 this is the
[reciprocal-sum construction](2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md)
when the sum is at most 1/2. For larger sums in this range
one needs d=r−2. In all cases one can use the
[moving-point construction](2027-01-01-032903-moving-points-on-a-fermat-hypersurface-and-bounds-in-arbitrary-rank.md)
in its stated ranges, together with the large-grid construction.
Appending a 2 leaves the grid and d unchanged. Starting with
one variable use d=0 and the one-point test.

By the
[graded transfer to cycles](2027-01-01-042729-finite-gradings-and-tensor-products-of-cyclic-nakayama-algebras.md)
and the extra finite grading to absorb roots as in the
[twisted transfer](2027-01-01-055032-graded-generators-for-three-powers-and-quantum-twists.md#matching-lower-bounds),
this yields Oppermann dimension at least r−1+d after
specialization, also for cycles. For r=1 use only that the
algebras are nonsemisimple self-injective. The self-injective
corner inequality now gives the lower bound a, and the
specialization assertion proves it over k. For the upper
bound 2r use the tensor of the graded cyclic additive generators
and the same grading transfer for arbitrary scalar commutations.
