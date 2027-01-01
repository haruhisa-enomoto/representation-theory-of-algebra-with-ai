# Syzygy-finiteness after tensoring with a quiver and triangle equivalence on the opposite side

Date: 2027-01-01T04:15:44+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Work over any field k with finite-dimensional algebras and
singularity categories T_A on finite right modules. Write C_A
for their stable category modulo projectives. An algebra is
syzygy-finite if Ω^b of every finite right module belongs to
add G for some fixed b and G.

**Theorem.** Suppose T_A and T_B are k-linearly triangle
equivalent as ordinary categories.

1. For every finite acyclic quiver Q the following two
   conditions are equivalent.

       A⊗_k kQ is syzygy-finite,       B⊗_k kQ is syzygy-finite.

2. If A⊗_k k(1→2) is syzygy-finite, the given equivalence
   has a stable lift up to shift **preserving left triangles**.
   One can do the same for a quasi-inverse and arrange that
   the composites are powers of syzygy with their loop
   comparisons. Thus T_{Aᵒᵖ} and T_{Bᵒᵖ} are k-linearly
   **triangle equivalent**, and there are corresponding
   left triangle lifts on the opposite side too.

The second hypothesis is about the two-by-two triangular
matrix algebra. It suffices that Q in part 1 have an arrow
and that its tensor algebra on one side be syzygy-finite.
We make no claim of lifting the given triangle equivalence
to the tensor algebras themselves.

## 1. Restriction to stable diagrams

Put D=A⊗_k kQ for a nonempty finite acyclic Q. Regard finite
right D-modules as representations M in finite right A-modules,
using multiplication by an arrow i→j from the space at i
to the one at j. A stable Q-diagram has vertex objects in
C_A and arrows arbitrary stable maps, with maps of diagrams
given by commuting vertex maps. For a module M let R M
be the corresponding stable diagram. Let Ω act on these
diagrams pointwise. Then

    R Ω_D M ≅ Ω R M.

Indeed a D-projective restricts to projectives at all
vertices, and the maps between kernels of the induced
projective surjections represent the syzygies of the maps.
Moreover every stable Q-diagram is R M up to isomorphism.
Just choose representatives of the objects and arrows,
since there are no relations.

The key converse is that the stable isomorphism class of
Ω_D M is determined by the isomorphism class of R M.
For the vertex i put E_i(X)=X⊗_k e_i kQ. There is an
exact sequence

    0 → ⊕_{α:i→j} E_j(M_i) → ⊕_i E_i(M_i) → M → 0.                    (1)

The first arrow sends x⊗p from the α-summand to
x⊗αp−M_α(x)⊗p at i and j, and the last map is evaluation
along paths. This is exact since the first arrow is
injective by the terms of maximum path length, and modulo
its image every path term reduces to evaluation at the
final vertex.

Write u for the first arrow in (1). The stable arrow u
is functorial in R M since E_i sends projectives to
projectives. Its stable kernel K(u), formed by adjoining a
cover of the target as in §2 of the
[ordinary invariance theorem](2027-01-01-040400-ordinary-singular-equivalence-preserves-finite-syzygy-type.md),
is Ω_D M stably. Indeed u is injective, and the kernel
after adjoining a cover projects isomorphically onto
the kernel of the composite of that cover with the
surjection onto M. This proves the assertion by invariance
of K under stable isomorphisms of arrows.

It follows that D is syzygy-finite if and only if for
some b the stable Q-diagrams Ω^b V for arbitrary V all
belong to the additive closure of a fixed finite list of
stable Q-diagrams. One direction uses restriction. For the
converse, each of the fixed diagrams comes from a finite
module. A complement to a split summand in the diagram
category exists because idempotents split at vertices and
the arrows then decompose accordingly. Take the corresponding
direct sum of modules and use the assertion about Ω_D on
the isomorphism of diagrams. This puts Ω_D^{b+1} M in a
fixed additive closure, adding the D-projectives as needed.
The condition implies in particular that A itself is
syzygy-finite by taking diagrams concentrated at a vertex.
If Q has an arrow it also implies the condition for the
single-arrow quiver, by using arbitrary diagrams on those
two vertices and putting zero on all other arrows.

## 2. Comparing the two diagram categories

If D is syzygy-finite, then so is A. By the
[ordinary invariance theorem](2027-01-01-040400-ordinary-singular-equivalence-preserves-finite-syzygy-type.md)
and the
[stable lift with weak kernels](2027-01-01-040903-stable-lifts-adjoints-and-two-sided-comparison-for-ordinary-singular-equivalences-of-syzygy-finite-algebras.md)
there are additive functors H:C_A→C_B and H':C_B→C_A
commuting with Ω and with composites isomorphic to Ω^l
for a fixed l. This uses only the same-side functors
of that result. Apply them pointwise to stable Q-diagrams.
Every stable diagram V over B now has

    Ω^{b+l} V ≅ H(Ω^b H' V).

The latter lies in the additive closure of the H-images
of the fixed list. Thus B⊗_k kQ is syzygy-finite by §1.
Reverse sides for the converse. The empty quiver causes
no issue.

## 3. Actual left triangles for the lifts

Suppose the single-arrow condition holds. A left triangle
in C_A is a diagram

    Ω Z → X → Y → Z

isomorphic to that of a short exact sequence with the
unnegated shifted connecting convention of
[the stable lifting theorem, §2](2026-12-24-064406-lifting-enhanced-singular-functors-to-ordinary-stable-categories-over-every-field.md#2-stable-diagrams-and-passage-to-one-stage).
Its isomorphism class as such a diagram is determined by
the last stable arrow. Indeed one adjoins a cover to
that arrow and uses the resulting kernel, and a change
through a projective is absorbed by a shear on the cover.
For an isomorphism of arrows one may first remove projective
summands and then lift isomorphisms to actual module
isomorphisms. The construction respects finite sums.
Applying Ω gives a left triangle with the sign −1 on
the connecting arrow by the horseshoe description.

The category of stable arrows is Krull–Schmidt. It is
Hom-finite, and idempotents split by the same vertex
argument as in §1. Thus the single-arrow condition shows
that all left triangles after b syzygies are isomorphic to
sums of a fixed finite list of left triangles. Indeed take
the indecomposable summands in the finite list of arrows
from §1 and use the preceding description.

Use H as in §2 and (1) of the stable lift with weak kernels.
For each left triangle in this finite list its image under
H gives a distinguished triangle in T_B, with the connecting
map read using the loop comparison. It follows that after
one common further power Ω_B^s these images give actual
left triangles in C_B. To see this, at B compare each
diagram with the kernel triangle formed by adjoining a
cover to its last arrow. They are isomorphic as triangles
in T_B by the axiom on completion of a square. Lift those
finitely many isomorphisms, their inverses and commutation
equations in the stable Hom colimit. Applying syzygies with
the indicated signs preserves the comparison diagrams as
left triangles. This gives the claim.

Consequently Ω_B^{s+b} H preserves all left triangles,
using the iterated loop comparison to identify it with
Ω_B^s H Ω_A^b. The same proof works for H' by §2. Increasing
the shifts in both functors still gives composites isomorphic
to a common power of syzygy with compatible loop comparisons
by naturality and iteration. Finally use the
[opposite functor theorem](2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md)
to get the claimed triangle equivalence of the opposite
singularity categories and the lifts there.

## 4. A sufficient finite test

For example, suppose add G contains all b-th syzygies in C_A
and the stable endomorphism algebra Γ of G is representation
finite. Then the single-arrow condition holds. Arrows in add G
correspond by Yoneda to maps of finite projective right
Γ-modules. Each is a sum of a minimal projective presentation
of its cokernel, an identity and a map from a projective
to zero. Indeed split off the excess in the target over
a projective cover of the cokernel, lifting that excess
back through the arrow. Then split off the excess in the
source over a projective cover of the kernel of the cover
of the cokernel. Since there are finitely many indecomposable
cokernels and projectives, the arrow category has only
finitely many indecomposables. Now apply §1.
