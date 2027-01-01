# Lifting source modules and adding socle arrows at level two

Date: 2027-01-01T01:58:20+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Work over an arbitrary field k with finite-dimensional algebras and right
modules. Write n₂(R) for the smallest number of simple types in a host B
of global dimension at most two having R as a corner, or infinity if no
such host exists. We give a criterion for the source-extension part of
CGD-007 and a closure theorem for adding arrows. For the latter R is
split basic, but the host need not be split.

## Independent sources

Attach m new k-sources to R with projective radicals M₁,…,Mₘ and no
arrows between sources. Call the result A. Then

    n₂(A) = m + min n(B),

where the minimum ranges over the following data.

* R=eBe, gl.dim B≤2.
* Each Mᵢ has a finite B-module lift Lᵢ with Lᵢe≅Mᵢ and pd_B Lᵢ≤1.

The empty minimum is infinity. The necessity uses a reduction of a given
host of A, so the criterion includes a restriction on the size of a
possible witness for R. There is a dual statement for sinks.

Indeed, for sufficiency attach the sources to B by the Lᵢ. The old
projective resolutions are unchanged and the new simples have projective
dimension at most two. Restriction to the sources and e gives A.

For necessity take a minimum host of A and use the
[reduction to projectives embedded in the distinguished projective](2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md#proof-from-a-host).
We may keep one representative per projective type with appropriate
multiplicities in the distinguished projective to realize the given
corner. Every indecomposable projective embeds in a finite sum of the
distinguished ones. A new source projective Pₛ has endomorphism ring k
and has no maps to any different distinguished projective. It has no
maps to any different projective type at all. In fact composition with
the coordinates of an embedding as above detects every map, and a
nonzero component landing back in Pₛ would split off Pₛ.

Consequently the designated sources remain sources in the host. Delete
them, obtaining B. Old projectives and the projective resolutions of
old simples are unchanged, since all the old projectives vanish at the
sources. Thus gl.dim B≤2. The radicals of the source projectives have no
source components, have projective dimension at most one over B, and
restrict to the Mᵢ. Restriction here also preserves the simple top of
each source projective. This proves necessity and the minimum formula.

## A sufficient condition using submodules

The condition on the Lᵢ can be weakened to the following one if the
size of the host is allowed to increase. In some host B of R of global
dimension at most two, choose any lifts Lᵢ and set L=⊕ᵢLᵢ. Suppose the
submodules of finite sums of L have only q indecomposable types. Then

    n₂(A) ≤ m + n(B) + q.

Use the category of pairs (P,U) with P finite projective over B and
U⊂P a submodule such that P/U embeds in a finite sum of L. Maps are
B-maps preserving the chosen submodules. Idempotents split. This category
has kernels. For f:(P,U)→(Q,V) take (K,K∩U) for K=ker f on projectives.
Indeed K is projective by gl.dim B≤2, and K/(K∩U) embeds in P/U.
There are at most n(B)+q indecomposable types. Split a projective cover
of P/U off the given epimorphism P→P/U, leaving a projective on which
the epimorphism is zero. This separates the types (P,P) from the pairs
given by projective covers of the q indecomposable quotient types.

The endomorphism algebra of an additive generator therefore has global
dimension at most two. Under the equivalence from the pair category to
its projectives, categorical kernels compute kernels of projective
presentations, as in the [kernel criterion](2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md#proof-from-the-pairs-and-finite-certification).
Retain B at the objects (P,P), allowing multiplicities. For a presentation
of Lᵢ as P/U, the identity of P induces a monomorphism of representables

    (P,U) → (P,P).

Its cokernel has projective dimension at most one and restricts to P/U
over B, since a map from (Q,Q) into (P,U) lands in U. Apply the criterion
above to this enlarged host.

In particular, for gl.dim R≤2 we may test the finite submodule condition
on M=⊕ᵢMᵢ itself. For every level-two corner R, **arbitrary semisimple
source modules work**. Take direct sums of the corresponding simple
modules in the host, which restrict to the indicated simple modules in
the corner. This costs at most one additional type per simple occurring
in the source modules.

## Adding arbitrary socle arrows

Now let R be split basic with given vertices. Add finitely many arrows
i→j, including possible loops and parallel arrows. Kill all products of
an added arrow with the radical on either side, including products with
one another. Keep the old multiplication without additional relations,
and call the resulting algebra R'. Then

    c.gldim R≤2  implies  c.gldim R'≤2.

In fact if aᵢⱼ counts the added arrows and ℓ is the nonnegative integral
factorization rank of (aᵢⱼ), then

    n₂(R') ≤ n₂(R) + 2 n(R) + ℓ.

Here ℓ is the least number of summands u vᵗ in a decomposition with
nonnegative integral entries. We first arrange simultaneous lifts of the
old simples on both sides.

### Flags on the tops of projectives

Take a basic host B of minimum size with R retained. For a projective P
let T(P) denote the part of its semisimple top on the retained labels.
Consider triples (P,U,V) with U⊆V⊆T(P), using maps of projectives whose
maps on T preserve both submodules. The kernel of a map with underlying
kernel i:K→P is K with the two inverse-image submodules under T(i).
Thus the category has kernels. Flags split on semisimple tops, and
automorphisms of a projective top lift to automorphisms of the projective.
This gives one type at each omitted label and three at each retained i,
with flags

    0⊆0,      0⊆T(Pᵢ),      T(Pᵢ)⊆T(Pᵢ).

Write the types as Pᵢ⁰,Pᵢ¹,Pᵢ². The additive category is idempotent
complete by splitting an idempotent on the projective and its flags.
Its basic endomorphism algebra H has global dimension at most two by the
same kernel argument, and the middle copies recover the corner R.

Let Yᵢ be the right simple at Pᵢ¹ and Xᵢ the left simple there. The
map Pᵢ⁰→Pᵢ¹ induced by the identity gives a monomorphism of right
representables with cokernel Yᵢ. Indeed the only difference of their
values is the top map at Pᵢ¹. Dually Pᵢ¹→Pᵢ² gives, by precomposition,
a monomorphism of left representables with cokernel Xᵢ. Thus

    pd_H Yᵢ≤1,      pd_{Hᵒᵖ} Xᵢ≤1,      Tor₁^H(Yⱼ,Xᵢ)=0

for every i,j. The last assertion follows because Xᵢ vanishes on Pⱼ⁰,
including when j=i.

### The additional vertices

Put D=k^ℓ. Take an H-D-bimodule X and a D-H-bimodule Y whose components
at s=1,…,ℓ are sums of Xᵢ and Yⱼ with multiplicities uᵢₛ and vⱼₛ
from a factorization aᵢⱼ=Σₛ uᵢₛvⱼₛ. We can assume ℓ>0. Form

    C = [ H ⊕ (X ⊗_D Y)    X ]
        [ Y                D ].

Use the given bimodule actions and the tensor product for the multiplication
of X with Y. The reverse product is zero, and products of the tensor
summand with X, Y or itself are zero. These rules are associative by
balancing and vanishing of alternating products of three off-diagonal
terms. The old middle copies cut out precisely R': the tensor summand
there has the specified multiplicities and is annihilated by the old
radical on both sides. It suffices to prove gl.dim C≤2.

Write f,g for the diagonal idempotents of the old and added blocks.
There is a short exact sequence of H-C-bimodules

    0 → X ⊗_D gC → fC → H → 0,

where H on the right uses the quotient C→H. Apply Z⊗^L_H− for a finite
right H-module Z. The middle term is represented by projectives over C
in degrees −pd_H Z through zero. The first term is
(Z⊗^L_H X)⊗_D gC. Since D is semisimple and the left H-module X has
projective dimension at most one, this term is represented by projectives
in degrees −1 and zero. Hence every inflated Z has projective dimension
at most two over C. For Z a component of Y the Tor vanishing above puts
the first term in degree zero, so the inflated Z has projective dimension
at most one. The projective at each added vertex has radical the
corresponding inflated component of Y. This treats the remaining simples
and proves the theorem.

## Canonical implications

For CGD-007(b) this characterizes source extensions through a host of the
old algebra and gives the finite submodule criterion and the semisimple
case. The same class of corners is closed under adjoining arbitrary
socle arrows, with a bound on the number of extra simple types. No
criterion solely in terms of the module category of R is asserted.
