# Exact embeddings from pure extensions with division endomorphisms

Date: 2026-12-22T00:47:06+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let X,Y be Hom-orthogonal bricks of arbitrary dimension over
a finite-dimensional k-algebra A, with D=End(X), E=End(Y)
finite-dimensional over k. Suppose PExt¹(X,Y) is infinite-dimensional
over k. There is a finite extension field L/k with [L:k] dividing
both dimₖ D and dimₖ E and a k-linear fully faithful exact functor

    Mod L⟨x,y⟩ → Mod A.

Here x,y are free noncommuting symbols centralizing L, and modules
are left modules. The functor preserves all colimits, carries
short exact sequences to pure ones, and each value is a pure
extension of a sum of copies of X by a sum of copies of Y.

In particular if A is E-finite over any field, this applies
**inside each nonzero torsion core** by the
[alternating chain theorem](2026-12-22-004535-alternating-chains-and-infinite-semibricks-over-arbitrary-fields.md).
One can take [L:k] dividing the least common multiple of the
ordinary simple endomorphism dimensions. All the modules have
no nonzero finite-rank maps to one another, since the image of
such a map would belong to t and f. For split A one can use the
[direct construction](2026-12-22-003620-modules-as-unions-of-copies-of-one-sequence-of-bricks.md)
over k itself.

## The two division rings

Give PExt¹(X,Y) the (E,D)-action by pushout and pullback, so
it is a left module over E⊗ₖDᵒᵖ. Its socle has infinite dimension.
Indeed the algebra is finite-dimensional with nilpotent radical J.
If the space killed by J were finite-dimensional then the space
killed by J² would be finite-dimensional by acting by a basis
of J, and likewise by induction the whole module. There are only
finitely many simple types, so choose infinitely many copies of
one simple bimodule in direct sum. In each take the corresponding
nonzero element ξᵢ under fixed bimodule isomorphisms. In particular
the equation

    e ξᵢ = ξᵢ d,               e∈E, d∈D,                        (1)

is independent of i. Its solution pairs form a unital k-subalgebra
of E×D, and each projection is injective because nonzero elements
of the division rings act invertibly. The subalgebra is a division
algebra K by (1) applied to inverses. Put L=Z(K). Its degree
divides both stated dimensions by restriction of scalars.

## Matrices of extension classes

For each of finitely many ξᵢ, 0≤i≤m, fix a pure representative
with ends Y,X. For k-spaces V,W and maps aᵢ:V→W take their direct
sum tensored with V, pull back along the diagonal on X⊗V and
push out along the row of maps 1⊗aᵢ on the Y ends. Denote the
middle term by Z(V,W,a). This is a functor on representations of
the indicated parallel-arrow quiver with a natural sequence

    0 → Y⊗W → Z(V,W,a) → X⊗V → 0.                              (2)

It is pure by the pullback, pushout and sum properties of purity,
which also follow by lifting maps from finite modules. The construction
is additive, preserves sums and is exact by applying
the nine lemma to (2). More precisely for a short
exact sequence of inputs, both end columns of the resulting diagram
are split exact. The same holds after applying Hom(C,−) for any
finite C, because (2) is pure on all three rows. Hence the middle
column is exact and pure. Preservation of colimits follows from
preservation of sums and cokernels.

Every A-map between middle terms induces unique maps on both
ends, by Hom(Y,X)=0. These determine it by Hom(X,Y)=0. On
choosing bases in the vector spaces, the maps on the Y and X
ends are column-finite matrices B over E and C over D. Indeed
the components of a map X→X^{(I)} are zero or invertible. Evaluation
at a single nonzero vector forces finite support. The same works
for Y. Pulling the extension equation back along a single source
coordinate and projecting to one target coordinate gives

    Σᵢ B aᵢ ξᵢ = Σᵢ ξᵢ a′ᵢ C                                    (3)

entrywise. No commutation of Ext with arbitrary products or sums
is assumed. The separate terms of (3) agree by the direct sum
choice of the bimodules.

Take V=W and a₀=1 on every object. Then B,C are the two images
of one column-finite K-matrix P by (1). The remaining constraints
are precisely P aᵢ=a′ᵢ P. Conversely every such matrix gives a
map of extensions. Here is a verification of sufficiency even for
infinite bases. Pull back to one copy of X. Both the pushed and
the pulled class are supported on a finite sum of copies of Y by
the explicit construction and column finiteness. The coordinate
check (3) gives equality there and hence in the full sum. Equality
for each X coordinate gives equality of classes for the direct sum
of X's, either by taking sums of lifts of these extensions or by
a direct sum of projective resolutions. The elementary extension
criterion gives the map, unique as observed above. Composition is
therefore matrix composition.

## Descending to the center

The construction also works when the arrow matrices have entries
in K. For each of the symbols x,y and each element of a fixed
k-basis of K choose a distinct ξᵢ after ξ₀. Denote the corresponding
K-matrices by Aᵢ. For M∈Mod L⟨x,y⟩ choose an L-basis and use
a k-space V with the
**same index set** as k-basis. For the entries r∈K of the desired
K-matrices Aᵢ use the extension classes

    e(r) ξᵢ = ξᵢ d(r),

where e,d are the two projections of K. Concretely write
Aᵢ=Σ_b b a_{ib} with a_{ib} matrices over k. In (2) take one
arrow per (i,b) with fixed pure class e(b) ξᵢ and matrix a_{ib}.
Use the single arrow ξ₀ at the identity. The separation in (3)
applies to the **sum for a fixed i**, and then (1) gives exactly
P Aᵢ=A′ᵢ P by injectivity of r↦e(r)ξᵢ. The criterion for
arbitrary bases just proved applies unchanged.

To express the resulting embedding functorially, work first on
the category of pairs of column-finite L-matrices on free
L-spaces with specified bases. The inputs above for x,y are
those matrices themselves. The inputs for b are b times the
identity. The permitted K-matrices P have all entries commuting
with every b, hence in L, and the two remaining equations are
exactly the equations for a module morphism. Assign to it the
unique lift with these end maps. This gives an additive k-linear
fully faithful functor. The category with specified bases is
equivalent to Mod L⟨x,y⟩ by forgetting the bases. Exactness and
preservation of sums for the embedding follow on the ends of
(2), where the matrices over L act via the fixed embeddings
into D and E. A split sequence of L-spaces gives split end
sequences, and (2) is pure, so the same diagram proof applies.
This proves the result.
