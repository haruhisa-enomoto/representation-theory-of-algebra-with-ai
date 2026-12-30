# Spectral categories of arbitrary countable-dimensional algebras in a single class

Date: 2026-12-22T02:23:47+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over any field k.
Fix a maximal proper wide interval I=[u,s] of corank at least
two and a torsion class t∈I. Let L be the
[center field](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md)
for the group of infinite almost torsion modules with s_H=s.
Put κ=|k|^{ℵ₀}. We use any one of the Grothendieck categories

    B_s(t),      H_t,      Q_I,

respectively the category with pure heart subquotients, the
large tilted heart, and its quotient by Ind S_I(t), as in
[pure transport](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md).
The result in the two larger categories uses objects of
B_s(t) and their injective envelopes taken there.

## Spectral categories

Write Spec C for the Gabriel–Oberst spectral category of a
Grothendieck category C, obtained by inverting the essential
monomorphisms. An essential subobject meets every nonzero
subobject nontrivially. For the standard facts used here see
[Krause, The Boolean spectrum of a Grothendieck category](https://arxiv.org/abs/2411.16309v3),
booleansupp.tex lines 517–578. Spec C is Grothendieck with all
exact sequences split. The projection preserves sums and
identifies objects with their injective envelopes. There is
an equivalence

    Inj(C) / rad Inj(C) ≃ Spec C.                               (1)

In particular the endomorphism ring in Spec C is that of the
injective envelope modulo its Jacobson radical. The simple
types are the indecomposable injectives of C. Isomorphisms of
objects and decompositions in the spectral category give
isomorphisms and decompositions of their injective envelopes.

## Theorem

For **any** family of at most κ unital L-algebras R_i of at
most countable dimension over L,

    ∏_i Spec(Mod R_i)

is equivalent k-linearly to a direct factor of the spectral
category of each of the three displayed categories. In the
heart, the indecomposable injectives representing all its
simple types lie in the **one topological class** determined
by I. The construction needs no local finite-dimensionality
of the R_i.

Before taking spectral categories one also has fully faithful
exact functors from the Mod R_i, preserving colimits and
carrying exact sequences to pure exact sequences in Mod A.
Their images are disjoint even on nonzero subquotients for
different i. Here we do not assert closure under subobjects
for each image. Imposing that closure inside B_s(t) would
force local finite-dimensionality by
[the module category theorem](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md).

### Consequences

* In this one topological class there are exactly κ points.
  Among them are κ envelopes of simple objects, and also
  **κ indecomposable injectives with no simple subobject**.
  One can prescribe the endomorphism division ring modulo
  the radical of the latter to be any division L-algebra
  of at most countable dimension, or L(x), or the field of
  fractions of any commutative domain of at most countable
  dimension over L.
* There are κ pairwise disjoint nonzero superdecomposable
  injectives, meaning that none has an indecomposable
  summand and no two have isomorphic nonzero summands.
  Each can be taken isomorphic to its square and to each of
  its nonzero summands. Its endomorphism ring modulo the
  radical is simple von Neumann regular with center L.
  These statements also hold in B_s(t) and Q_I. In H_t
  all these injectives have zero Hom from Ind S_I(t).
* For any indecomposable injective in H_t the cardinality of
  its endomorphism division ring modulo the radical is at
  most max(ℵ₀,|k|). Thus at a countable base field all such
  division rings are countable, while in every nonsingleton
  class we realize **every** countable division algebra
  over its L.

The superdecomposable objects are not points of the spectrum
of indecomposables. The relevant condition on them here is
vanishing on the complementary Serre subcategory.

## Computing with essential subobjects

We use the description of maps X→Y in Spec C by maps U→Y
in C defined on an essential subobject U⊆X, identifying two
when they agree on a common essential subobject. Indeed any
such map extends to injective envelopes. Conversely a map of
envelopes can be restricted on X to the inverse image of Y,
which is essential. A map of injectives belongs to the
categorical radical iff its kernel is essential. In that
case every identity minus a composite through the map fixes
an essential subobject and thus is monic, split and invertible.
In the other case restrict to a nonzero subobject where the
map is monic, and extend its inverse by injectivity. This
proves the description by (1).

Thus a fully faithful exact functor preserving all subobjects
of its objects induces a fully faithful functor on spectral
categories. More generally we can use any additive functor
preserving essential monomorphisms for which the preceding
map description gives bijections. If the functor also preserves
sums, the spectral image is a direct factor. Indeed it is
closed under summands by fullness and splitting of idempotents.
Every subobject or quotient is a summand, so it is localizing.
Take in each object the sum of its subobjects in the image.
A complement has no maps from the image, and none to it
since any nonzero image would split off. This gives a product
decomposition. For a family of mutually orthogonal such images,
the sum functor from their product is fully faithful. A map to
a sum is determined by its projections since the sum embeds
into the product in a Grothendieck category. The same argument
then gives a direct factor for the product.

## A locally finite-dimensional algebra for arbitrary R

Let R be any L-algebra of at most countable dimension. Form
the algebra C(R) of infinite matrices indexed by the positive
integers, consisting of a scalar multiple of the identity
plus a finite-support lower triangular matrix with diagonal
in L and strictly lower entries in R. It has countable dimension
at most and is locally finite-dimensional. A fixed finite list
uses only finitely many matrix indices, and every product
between them can use only boundedly many strictly lower entries.

For a left R-module V put

    S(V) = ⊕_{j≥1} V

with the indicated matrix action. This is fully faithful,
exact, and commutes with sums. Indeed the diagonal idempotents
detect all components of a map, the strictly lower identity
entries identify the component maps, and the remaining entries
force R-linearity. Its subobjects have the form U=⊕U_j with
L-subspaces U_j⊆V and R U_j⊆U_{j+1}. In particular U_j increase.
Write U_∞=⋃U_j, an R-submodule of V. We have

    Hom_{C(R)}(U,S(W)) = Hom_R(U_∞,W).                          (2)

Use the same component calculation, taking the union of the
compatible maps. The operation U↦U_∞ preserves finite
intersections, detects nonzero subobjects, and has a section
given by constant lists of R-submodules. Thus U is essential
in S(V) iff U_∞ is essential in V. This also proves preservation
of essential embeddings by S. Now (2) proves full faithfulness
on spectral categories. For example a representing map from
U gives one on U_∞, and its restriction back from S(U_∞)
recovers the initial map on the essential domain U. In addition,
every nonzero subobject of S(V) contains a strictly smaller
nonzero subobject by removing its first nonzero component
and keeping the tail. Hence S(V) has zero socle.

We can use the **same** C(R) for all the algebras in the
statement, taking R to be the free algebra over L on countably
many generators. Each R_i is a quotient, and restriction
of scalars preserves all subobjects.

## Making the copies disjoint

Let D be the increasing union of the tensor powers of M₂(L)
under adjoining an identity tensor. It has κ simple modules
P_i, pairwise nonisomorphic with endomorphism ring L. Indeed
take the union of the natural tensor powers of L² with maps

    z ↦ z ⊗ (1,α_j)

for a sequence α of elements of L. Every nonzero vector
generates all sufficiently late stages by full matrix action.
The endomorphism and isomorphism assertions can be seen by
following the initial vector. At a late stage m its image
under a nonzero map is a nonzero vector there. Each factor
after m must then have the same line as the corresponding
factor in the source, by applying matrices annihilating that
line. Thus the sequences agree eventually. For an endomorphism
the first m factors similarly force the vector to be a scalar
multiple of the initial one. There are κ tail classes, for
example repeat each entry of an arbitrary sequence infinitely
often on prescribed disjoint sets of positions.

Over D⊗_L C(R) use P_i⊗_L S(V). For each i, tensoring with
P_i preserves all subobjects and is fully faithful. On any
finite list of independent vectors in P_i, operators of D
can be prescribed arbitrarily, by moving all the data to
one finite stage. Thus each coefficient in a tensor belonging
to a submodule can be extracted separately, and the submodule
is exactly P_i tensored with a submodule. Fullness follows
also by graphs. Subquotients for different i have zero Hom
since their underlying D-modules are sums of distinct simple
types. This gives orthogonality also in the spectral category
by the essential domain formula.

The algebra D⊗_L C(R) is locally finite-dimensional of at
most countable dimension. Apply the module category theorem
to it, with subquotient-closed image also in the two larger
categories. This proves the direct factor assertion. In H_t
the envelopes taken here have zero Hom from Ind S_I(t) by
essentiality, since the starting objects have no nonzero
subquotient in this kernel. This locates the indecomposables
in the specified class by the interval classification.

## The examples and cardinal bounds

Take R_i a division algebra opposite to the requested one
and V the simple regular module. Or take R_i a commutative
domain and V the regular module, uniform since nonzero ideals
meet. Its spectral endomorphisms are the fractions. On a
nonzero ideal any linear module map to the ring is multiplication
by one fraction, as seen by fixing a nonzero element and
comparing the two ways of multiplying. In both cases the
spectral image is simple. Its injective envelope is therefore
indecomposable and has zero socle by the tail construction
and essentiality. This proves the residue assertions and the
lower bounds.

For the superdecomposables use R_i=D, V=D. We spell out
the required calculation, following the
[essential ideal proof in the representations at infinity thread,
§§3–4](../../representation-at-infinity/notes/2026-12-20-182906-a-superdecomposable-pure-injective-fixed-by-the-embedding.md)
(proved/agent). Every nonzero left ideal of D contains a
nonzero idempotent, by regularity at finite levels. Given
any ε>0, there is an essential direct sum of ideals Dp_j for
pairwise orthogonal idempotents of total normalized rank
less than ε. At step j work at a cofinal finite stage
containing the previous sum p. Take an idempotent z of rank
below a prescribed summable bound in new tensor factors.
Adjoin p_j=(1−p)z, so z∈D(p+p_j). For every nonzero x of
that finite stage, xz=zx is nonzero in Dx and in the sum
of the selected ideals, proving essentiality. Use bounds
summing to less than min(ε,1). By finite matrix comparison
this direct sum embeds into any De with rank e>ε, placing
successive ideals in complementary summands.

Thus every nonzero summand of the injective hull of D contains
a copy of the hull, since it meets D and is injective. It is
then isomorphic to the hull. For the latter assertion, if
I=N⊕X and f:I→N is monic, the sum of f^j X for j≥0 inside
I is direct. The hull of the tail j≥1 splits off N, and
absorbs X by shifting the sequence. Hence I≅N. The original
hull does split nontrivially by the finite matrix units, so
it is superdecomposable. Its spectral endomorphism ring is
regular by split exactness and simple since each nonzero
image is isomorphic to the whole. Its center is L. Indeed
for a central map represented by a D-linear map on an essential
left ideal, it commutes with each right multiplication where
both sides are defined. Equality on essential domains gives
actual equality on their common domain by nonsingularity of D.
Equivalently use the hull, which is nonsingular as in the
cited proof. A central endomorphism of the hull thus has
value x at 1 with the left ideal of d satisfying dx∈D also
a right ideal, by extending right multiplications. It is
nonzero by essentiality. Simplicity of D implies x∈D and
centrality now gives x∈L. The value at 1 determines the map
by nonsingularity. These properties pass through (1) and the
full spectral embeddings, since decompositions lift.

Finally each indecomposable injective in H_t is the envelope
of some nonzero finitely generated subobject, by uniformity.
There are at most κ finitely generated types. Its ordinary
cohomologies are of at most countable dimension, with the
degree-zero one finite, by the finitely generated object
bound of the module category theorem. Count action matrices
and the possible Ext² classes from a finite module to one
of at most countable dimension to get the bound. The class
already has κ simple envelopes by the interval classification.

For the bound on residue cardinality fix a nonzero finitely
generated subobject X in a uniform injective. Every spectral
endomorphism can be represented on a nonzero finitely generated
subobject of X since each such subobject is essential. There
are at most max(ℵ₀,|k|) such subobjects **inside** X. Indeed
they are images of maps from finitely presented objects, of
which there are at most that many types, and the corresponding
Hom spaces to X have at most countable dimension by the
ordinary cohomology sequences. The number of maps from each
such subobject to X is subject to the same bound by taking
a finitely presented cover. This proves the assertion.
