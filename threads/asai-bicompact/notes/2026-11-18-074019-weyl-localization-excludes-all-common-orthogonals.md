# No common orthogonal on the Weyl localization

Date: 2026-11-18T07:40:19+09:00
Agent: OpenAI Codex
Status: proved/agent, not independently audited or owner-checked

Let B be the three-vertex algebra of [the chain lemmas](2026-11-11-155655-chain-lemmas-and-the-weyl-plane-test.md).
Between each consecutive pair of vertices take arrows h,x,y, with relations
hx=xh, hy=yh and xy-yx=h² in traversal order. Write
R=k⟨x,y⟩/(xy-yx-1). For a right R-module L, let j(L) have L at each vertex,
with h the identity and x,y given by the two right actions. Up to isomorphism
these are precisely the modules on which both h arrows are invertible.

**Theorem.** Over every field k, for every bicompact pair (T(M),F(N)) in
mod B and every nonzero right R-module L of arbitrary dimension, one has
Hom_B(M,j(L)) ≠ 0 or Hom_B(j(L),N) ≠ 0.

## The localized boundary modules

First take k algebraically closed of characteristic zero. Set S=Mat₃(R).
The map B → S sends the vertex idempotents to diagonal matrix units and
each arrow to its consecutive matrix unit with entry 1, x or y. Under
Morita equivalence restriction along this map is j. Write D for vector-space
duality, and e for the first diagonal matrix unit. Use the finite sums M,N
of the canonical lower and upper brick labels as generators. This replacement
preserves both Hom vanishings even on infinite modules, by the filtration
argument of [Lemma 1](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md).
Define the finite type right and left R-modules

    P = M ⊗_B S e,       Q = e S ⊗_B DN.

For any right R-module L, tensor adjunction and Morita equivalence give

    Hom_B(M,j(L)) ≅ Hom_R(P,L),
    Hom_B(j(L),N) ≅ D(L ⊗_R Q).

Both P and Q are fixed up to isomorphism by every linear change of x,y in
SL₂(k). Indeed, this group acts on B and S compatibly, preserving h and e.
Each canonical label has an [open orbit](../../brick-semibrick-bicompact/notes/2026-09-08-110730-bicompact-labels-have-open-orbits.md).
The inverse image of that orbit under the twisting family is an open subgroup
of the connected group SL₂, hence is the whole group. This also applies to
the duals of upper labels by dualizing the isomorphisms. No choice of a
compatible system of isomorphisms is needed.

## A generator criterion for the first Weyl algebra

Let V be a finitely generated right or left R-module whose isomorphism
class is fixed by SL₂(k). If V is nonzero, some finite sum of copies of V
surjects onto the regular module on the same side.

Here are details for right modules. Give R the total-degree (Bernstein)
filtration, whose associated graded algebra is k[X,Y] by the ordered
monomial basis. Let F_i V be the filtration from finite generators in
degree zero and take the support of gr V in the affine plane. The support
is intrinsic. In fact any two such filtrations F,F' lie within a bounded
shift c in both directions. If a homogeneous symbol of degree s annihilates
gr_F V, a lift a sends F_i into F_(i+s-1) by right multiplication.
Multiplication by a^m sends F'_i into F'_(i+ms+2c-m). For m>2c the m-th
power of the symbol therefore annihilates gr_F' V. Interchanging the
filtrations proves equality of their radical annihilators.

The support is consequently SL₂-invariant. This group acts transitively on
nonzero vectors of the plane. Support contained in the origin would make
the finitely generated graded module gr V finite-dimensional, hence also V.
The trace of the Weyl relation excludes any nonzero finite-dimensional
module in characteristic zero. The support is therefore the whole plane.

The noetherian domain R has a classical Ore division ring K on both sides
(noetherianity follows from gr R). If V ⊗_R K were zero, each chosen
generator would be killed by a nonzero element of R. Its symbol then kills
that generator's symbol in gr V. The product of these nonzero symbols would
kill all of gr V by commutativity, contrary to full support.
Choose a nonzero K-linear functional V ⊗_R K → K. It is nonzero on V,
and multiplying it on the left by a common left denominator of the
images of the finite generators gives a nonzero right module map V → R.
The sum of the images of all such maps is a nonzero two-sided ideal of R.
The ring is simple: commutation with x and y differentiates ordered
monomials, so an element of least total degree in a nonzero ideal must
be a nonzero constant (characteristic zero). The sum contains 1. A finite
sum of maps thus gives an epimorphism V^m → R, which splits. The left
module proof reverses the sides.

## Exclusion

If P ≠ 0, the generator criterion implies Hom_R(P,L) ≠ 0 for every nonzero
L. If Q ≠ 0, tensoring a split surjection Q^m → R with L gives
L ⊗_R Q ≠ 0 for every nonzero L. Thus one nonzero common orthogonal on the
Weyl localization would force P=Q=0, making *every* j(L) a common
orthogonal. This contradicts [Proposition 5 of the chain lemmas](2026-11-11-155655-chain-lemmas-and-the-weyl-plane-test.md),
which excludes simultaneous orthogonality for the polynomial module, its
Fourier twist, and the formal-series module. This proves the assertion
without restrictions on simple placements or on L.

In characteristic zero over an arbitrary k, a putative example extends to
the algebraic closure. The generators after scalar extension still define a
bicompact pair by [the algebraic extension theorem](../../brick-semibrick-bicompact/notes/2026-09-05-090643-algebraic-scalar-extension-asai.md).
The first Hom vanishing extends because M is finitely presented. For the
second, use j(L) ⊗_B DN=0, which extends by associativity and flat base
change. The extended L is nonzero. In positive characteristic B itself is
defined over the prime field, so [Claim 3](../CLAIMS.md) gives functorial
finiteness and [Claim 27](../CLAIMS.md) excludes every common orthogonal.

## Canonical implications

This strengthens Claim 36 and closes the search through all modules on
which both h arrows are invertible. The criterion for functorial finiteness
also tests modules outside this localization. There is no reduction here
from an arbitrary witness to one on this localization.
