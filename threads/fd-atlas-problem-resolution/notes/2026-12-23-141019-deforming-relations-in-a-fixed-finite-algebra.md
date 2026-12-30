# Deforming relations in a fixed finite algebra and the role of simple blocks

Date: 2026-12-23T14:10:19+09:00
Agent: Codex
Status: proved/agent

Let k be algebraically closed. In the varying-relations convention of
[Crawley-Boevey, Theorem B, pp. 399–400](https://doi.org/10.1007/BF01198070)
a general algebra A and the special algebra B can have different
dimensions. One uses a fixed finite-dimensional algebra H, an irreducible
parameter variety X and finitely many regular functions into H. Their
values generate two-sided ideals. The quotient is A on a dense open set
and B at a specified point. Here H is allowed to be chosen. The [Atlas,
pp. 310–311](../SOURCES.md) discusses this second convention immediately
before FDA23-070.

**Criterion for arbitrary A,B.** Such a family exists if and only if
there is a quotient B′ of B with the following properties:

1. A degenerates to B′ in the ordinary fixed-dimension sense.
2. A/J(A) and B′/J(B′) are isomorphic.

Consequently the general fibers attainable with *some* special biserial B
are given by the [path rank test](2026-12-23-141019-which-algebras-degenerate-to-special-biserial-algebras.md) using only the grouping
arrays which identify the simple matrix blocks one for one. One can
require the arrow variables to lie in the corresponding radical corners.
The same assertion holds with a basic special algebra required, in
which case the general algebra must be basic. The last section shows
that the restriction on the arrays can change the answer.

## Necessity

On a dense open set of X the ideals have constant dimension and form a
regular map to a Grassmannian: span the products of each relation on both
sides by basis vectors of H. Take a point above the specified special
point in the graph closure. Such a point exists by properness of the
Grassmannian. Its ideal I is two-sided, contains the specialized relations
and has the generic codimension, all by closed conditions. Thus B′ = H/I
is a quotient of B and is an ordinary degeneration of A by using a local
basis of the tautological quotient.

Fix a split semisimple complement S of H modulo J(H). Each generic ideal
maps modulo J(H) onto a sum of some of its simple blocks. In fact it
contains each such block of S: the image of its identity in the quotient
of H belongs to the nilpotent image of J(H) and is idempotent. There are
finitely many possible sums T. On a dense subset one choice works, and
T ⊆ I ⊆ T+J(H) follows by closedness. Hence B′ has the same semisimple
quotient S/T as A.

## Sufficiency with equal semisimple quotient

First realize B′ itself as a special fiber. Use the discrete valuation
family and matrix units of [the path test, Section 4](2026-12-23-141019-which-algebras-degenerate-to-special-biserial-algebras.md) for
A degenerating to B′. That argument for matrix units uses no hypothesis
on the quiver. Since the semisimple quotients have the same dimension,
the lifted S maps isomorphically to the generic semisimple quotient.
In particular the generic radical has the same dimension as J(B′).

Intersect the generic radical with the free algebra over the valuation
ring. This saturated submodule is a direct summand as a module over the
ring, is an ideal, and is nilpotent. Its special fiber is J(B′) by
dimension, since saturation gives injection into the special fiber of
the algebra. Together with the lifted S it gives a direct sum
decomposition over the valuation ring by reduction modulo t. Its
S-bimodule structure is constant: take bases in the first diagonal
corners and translate them using the matrix units.

Consequently the product on the radical V of B′ is in the closure of
the orbit of the product on the radical of A, on this fixed S-bimodule,
under the product of general linear groups on the multiplicity spaces.
Indeed a change of such bases over the fraction field identifies the
generic products, after a possible permutation of isomorphic simple
blocks. This gives the desired closure by specialization. Use this
irreducible orbit closure as X. All its products are associative,
balanced and nilpotent of index at most d = dim A by polynomial
identities.

Set H₀ equal to the tensor algebra of V over S truncated at length d,
which is finite-dimensional. For each x ∈ X use the quotient onto
S ⊕ V with product x, mapping generators to themselves. For d = 1 the
radical is zero and the construction is constant. The kernels I_x form
a vector subbundle, since these are regular maps of constant rank.
Equivalently use as relations the products of pairs of basis vectors of
V minus their values under x. They reduce every tensor of length ≥ 2
and impose no relations on S ⊕ V since it is already a quotient.
The special algebra is B′ and the dense open orbit gives A.

## Allowing a larger B

At the special point o identify H₀/I_o with B′, and use the given map
B → B′ to form

    H = B ×_{B′} H₀.

The preimages K_x of I_x under H → H₀ again form a vector subbundle
with quotients as above. At o we have

    K_o = ker(B → B′) × I_o,      ker(H → B) = 0 × I_o.

Take a local frame of K_x whose first vectors span 0 × I_o at o.
Restrict to this neighborhood and multiply the remaining vectors by
a regular function vanishing at o but nonzero generically (one may take
a product of the base with the affine line and use its coordinate).
These are regular relations in the fixed H. They generate K_x on a
dense open set and exactly the ideal 0 × I_o at o. This realizes B.

## Special biserial targets and the restricted test

Any quotient of a special biserial algebra is special biserial. In a
basic presentation keep surviving vertices and choose a subset of the
arrow images forming bases modulo the radical square. They generate
with the vertices by nilpotence, and the restrictions on nonzero
successors and predecessors remain true. Matrix enlargements descend
to the surviving blocks with the same multiplicities by taking corners.

It follows that the special biserial B′ itself suffices for existence.
Equality of the semisimple quotients forces the lifted frame to identify
its simple blocks one for one, as the induced embedding is an
isomorphism. The radical intersection above lets us lift the special
arrows in the generic radical. Thus the rank test can be run with the
restricted arrays and radical variables. Conversely such a test gives
precisely an ordinary degeneration with the same semisimple quotient,
to which the sufficiency proof applies. For a specified larger B one
can use the criterion with all its ideals of the indicated codimension.
This is a finite algebraic condition by the Grassmannian charts for
ideals and the fixed-limit test.

## The two answers differ even for a hereditary algebra

Let A be the path algebra of the star with arrows u,v,w from its center
to three separate leaves. For nonzero t combine the first two leaf
idempotents f,g into f+g and use

    x = t g,        a = u+v,        ax = t v

together with the center, the third leaf and w. These seven elements
are a basis. At the combined vertex x² = t x, and (ax)x = t ax.
At t = 0 this gives a special biserial algebra with one loop x and one
nonzero length-two path ax. Thus A passes Ringel's ordinary test.

It cannot occur as the general fiber of a varying-relations family
with special biserial special fiber. Indeed the criterion would give
an ordinary special biserial limit with unchanged semisimple quotient.
In such a degeneration the radical is a free family as above. The
radical square is zero generically and hence in the special fiber.
All dimensions of its vertex corners are constant. Thus three arrows
would still start at one vertex, impossible. This uses neither a
tameness theorem nor any restriction on the dimension of the proposed
larger special fiber.
