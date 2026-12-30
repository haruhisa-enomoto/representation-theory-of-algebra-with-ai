# Realizing an abelian category inside one union of matrix algebras

Date: 2026-12-22T10:06:14+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

For a field k use the unital simple k-algebra

    U_k = colim_{d|e} M_d(k),      a ↦ a ⊗ 1_{e/d}.

Equivalently take d=n! and the block tensor inclusions.
The algebra is countably infinite-dimensional and locally
matricial. Every module over it is regular in the sense
that all its submodules are pure: every finite matrix
has a generalized inverse inside one finite matrix stage.
It is simple since a single nonzero element generates the
unit ideal at such a stage.

The construction below is related to
[S. P. Smith's equivalence](https://arxiv.org/abs/1104.3822v2)
for graded modules over a free algebra modulo locally
finite-dimensional modules, with target a union of tensor
powers of matrix algebras (source lines 1137–1155).
Here we give the embedding directly, allowing the spaces
of maps to change at each step. We use the subobject
argument of the [infinite family realization](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md)
in a form for arbitrary ind-objects.

## A sequence of generators

Let 𝒞 be an essentially small Hom-finite abelian k-category.
Suppose it has a sequence P_i such that

1. for each X∈𝒞 and all sufficiently large i there is an
   epimorphism from a finite sum of P_i onto X,
2. for each epimorphism in 𝒞, Hom(P_i,−) takes it to a
   surjection for all sufficiently large i.

These thresholds can depend on the object or epimorphism.
Then there is a k-linear fully faithful exact functor

    Ψ : Ind 𝒞 → U_k-Mod

preserving all colimits with image closed under **all**
submodules and quotients. Every object of 𝒞 goes to a
module of at most countable k-dimension. In fact finite
generation is preserved and reflected in the two Grothendieck
categories. The assertions also hold for the category
of all left modules over any locally finite-dimensional
k-algebra of at most countable dimension, without any
coherence hypothesis.

## Choosing the transitions

We may assume 𝒞≠0 and discard finitely many zero terms.
By taking a subsequence arrange that the maps P_{i+1}→P_i
are jointly epic, and for j>i every map P_j→P_i is a sum
of composites of successive maps. At each already completed
step l fix the epimorphism

    P_{l+1}^{a_l} → P_l

with components a basis of the maps. When choosing P_j
require that it generate P_{j−1} and that Hom(P_j,−)
be onto on all the earlier fixed epimorphisms. These are
finitely many requirements. Factor through the chosen
epimorphisms from the target backwards. This proves the
assertion.

Index from zero. Take a finite list of maps P_{i+1}→P_i
spanning the Hom space, of length b_i a positive multiple
of i+2. We can pad the list by zeroes. Set V₀=k and
V_{i+1}=V_i⊗k^{b_i}. The resulting full matrix algebras
End_k(V_i) have limit U_k by cofinality and compatible
bases. Write H_i(X)=Hom(P_i,X). Define

    Ψ(X) = colim_i V_i⊗ H_i(X).

At step i the transition takes v⊗f to the sum of
(v⊗ε_j)⊗(f a_j), with ε_j the jth basis vector and a_j
the corresponding map on the chosen list. These are
injective by joint epicity, and compatible with the
matrix actions. The functor is exact on 𝒞 by the second
hypothesis and exactness of filtered colimits. On Ind 𝒞
it is the filtered-colimit extension since each P_i is
finitely presented. Thus it is exact, preserves all
colimits, and is faithful by generation and injectivity
of the transitions. For exactness one can also use the
following lifting observation. For an epimorphism in
Ind 𝒞 and a map P_l into its target, pull the epimorphism
back to P_l. A subobject of the pullback from 𝒞 already
maps onto P_l, by local coherence and finite generation.
Hence all composites from P_j for j large lift through
this epimorphism.

## Recovering subobjects

Given a U_k-submodule N of Ψ(X), at stage i its intersection
is V_i⊗E_i for a subspace E_i⊆H_i(X), by the matrix units.
Thus E_i is taken into E_j by precomposition with every
map P_j→P_i for j>i, by the composition property. Let Y
be the sum in X of the images of all maps from the E_i.
Certainly N⊆Ψ(Y).

For any map f:P_l→Y use the epimorphism

    ⊕_{i, a∈E_i} P_i → Y

with components a. By pulling back to P_l, a finitely
presented object mapping onto P_l suffices for lifting,
and its map into the sum factors through a finite partial
sum. Thus every composite of f with a map P_j→P_l, for
all j sufficiently large, is a sum of composites through
one fixed finite list from the E_i. Take j also larger
than all the i in this list. All those composites lie in
E_j. This proves Ψ(Y)=N.

Applying this to a graph proves fullness. Indeed its
projection to the source becomes an isomorphism and the
exact faithful functor reflects isomorphisms. Quotients
are recovered by exactness. The resulting isomorphisms
of subobject lattices preserve directed suprema, giving
the assertion about finite generation. The dimension
assertion follows either from the construction or from
finite generation over U_k.

## Arbitrary locally finite-dimensional coefficient algebras

For a unital B of at most countable dimension and locally
finite-dimensional, exhaust B by a sequence of unital finite
subalgebras B_i. Use V_i as above with lists of elements
a_j spanning B_i and including 1. For a B-module X take
H_i(X)=X as a vector space and the same formula with f a_j
replaced by a_j x. This is exact, faithful and preserves
colimits. In a submodule at stage i we obtain spaces E_i⊆X
with B_i E_i⊆E_{i+1}, so they increase and Y=⋃ E_i is a
B-submodule. If x∈Y and j is sufficiently large, all
products of the coefficients used from any earlier stage
up to stage j lie in B_{j−1}, and x∈E_{j−1}. Thus the image
of every tuple over Y at a fixed stage lies in the given
submodule at a sufficiently late stage. The same graph
argument proves this version.

## The topology on the single algebra

In either case the image is precisely the discrete modules
for a Hausdorff linear topology on U_k with a countable basis
of open left ideals, provided the source is nonzero. Use
the annihilators of elements of modules in the image and
their finite intersections. They are stable under the
required inverse images by right multiplication, since
ann(r x) is the inverse image of ann(x) under right
multiplication by r. They give a ring topology and its
zero closure is a two-sided ideal, zero by simplicity.

A discrete module is a sum of cyclic modules whose elements
have open annihilator. Each such cyclic module is a quotient
of a submodule of a finite sum of image objects, by mapping
1 to the tuple defining the intersection. This proves
the assertion. It suffices to take elements of a countable
family of finitely generated generators since any element
lifts along a sum of generators. Take k-bases in their
images, which have countable dimension, and then finite
intersections. This gives the countable basis even for
uncountable k.
