# Gluing specified halves by their common quotient

Date: 2026-12-31T20:33:28+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Use the notation and double mutations of the
[complementary-half calculation](2026-12-31-203233-complementary-half-and-double-mutation.md).
All algebras here are basic and finite-dimensional over a common field.
Fix the vertex i. Isomorphisms preserve labelled primitive idempotents.

## Exact gluing with the mutation algebras specified

For A define

    C(A) = A/(Y₀+XY₀+X₀+X₀Y).

The names X₀,Y₀ refer to the two kernels of the product Y×X→S.
This product on A⁺ has unchanged X and incoming module Y/Y₀.
Its two kernels are X₀ and 0. The dual description applies to A⁻.
Consequently

    (A⁺)⁻ ≅ C(A) ≅ (A⁻)⁺.

Given A and B, the following are equivalent.

1. There is an algebra G with D(G)≅D(A) and L(G)≅L(B).
2. There is an algebra G with G⁺≅A⁺ and G⁻≅B⁻.
3. C(A)≅C(B).

In this situation one can take the fiber product

    G = A⁺ ×_C B⁻,                                          (1)

identifying the two quotients by any such isomorphism. Then

    Σ⁺(G)=Σ⁺(A),         Σ⁻(G)=Σ⁻(B).

Thus G has complete fan precisely when both selected halves cover their
half-spaces. This criterion fixes the mutation algebras. It does not
require that two algebras with the same half-fan have isomorphic C.

Indeed, the first two conditions are equivalent by the double mutation
formula and D L D=D, L D L=L. The second gives the third by reducing
the two halves once more. For the converse, the projections from (1)
are surjective, with radical kernels since the two maps onto C have
radical kernels. Thus G is basic with the required marked idempotents.
The S-corner is identified in all three algebras. The outgoing module
of G is X_A, since the outgoing module of B⁻ maps isomorphically
to that of C. Similarly the incoming module of G is Y_B.
The product Y_B×X_A→S factors through the pairing of C, which has
zero left and right kernels. Its kernels in G are therefore exactly
Y₀(B) and X₀(A).

The kernel of G→A⁺ is the kernel of B⁻→C in the second component,
namely Y₀(B) and its products on the left by the outgoing block of B⁻.
Since G maps onto B⁻, these products are exactly X_G Y₀(G) in that
component, with zero first component. Thus G⁺≅A⁺. The other projection
gives G⁻≅B⁻, proving the result by half preservation.

For any solution G of the first two conditions, choose the identification
of the quotients induced by G. The natural map from G to the fiber product
(1) is surjective, by the elementary identity

    G/(I∩J) ≅ G/I ×_{G/(I+J)} G/J

for its two kernel ideals I,J. Here the intersection is
XY₀∩X₀Y⊆R. It kills X on the left and Y on the right and has square
zero. Thus this map preserves the entire fan. The description accounts
also for nontrivial products through the common vertex.

## A sufficient test that only uses the two chosen sign regions

There is another useful case where one need not identify the preceding
quotients of the original algebras. Suppose that in A

    e_j Y X e_k = 0       for all distinct j,k different from i.       (2)

Dropping the whole incoming module Y while retaining R,X,S preserves
Σ⁺(A). Dually, under (2) dropping X preserves Σ⁻(A). This is valid
in arbitrary rank. Indeed in a sign with i positive the cross block
is unchanged by dropping Y. The extra positive diagonal entries from
Y can act only by maps X e_k→e_j S e_k for j positive and k negative,
which vanish by (2). The other diagonal action is unchanged. In more
detail, the triangular sign algebra of the smaller algebra includes
into that of the larger. Composing the inclusion with the quotient by
the diagonal radical annihilators gives a surjection since the omitted
entries already belong to those annihilators. Its kernel consists of
annihilating diagonal radical entries as well. This proves equality
of the pieces by sign decomposition.

If A,B satisfy (2), have the same labelled S and have isomorphic
residue division rings at i, we may therefore combine the upper
triangular part of A and the lower triangular part of B over
the common quotient S times that residue division ring. Equivalently
use the diagonal ring R_A ×_{R_A/rad R_A} R_B at i, modules X_A,Y_B
with their respective actions, and zero products in both orders
between these modules. In either sign the omitted module is invisible
and the extra radical kernel at i annihilates the cross block.
This realizes Σ⁺(A) together with Σ⁻(B).

In particular, **any two elementary half-fans on opposite sides of
an unsubdivided common coordinate section can be glued**, over their
common field. Here an unsubdivided section means precisely the coordinate
fan on all vertices except i. For each ordered pair of distinct other
vertices, the corresponding mixed stalk pair is then compatible,
so e_j S e_k=0. Thus S is a product of local rings and (2) holds.
Those local rings need not be isomorphic for the two halves. At each
vertex take the fiber product of the two local rings over the ground
field, retain X_A and Y_B with actions through their own projections,
and use zero mixed products. This is also the gluing in
[Claim 4](2026-09-09-210722-gluing-and-half-fan-rotation.md)
applied to the two triangular parts, whose active cuts have opposite
signs at i. The resulting fan is complete exactly when the two given
halves cover the two half-spaces.

For a left mutation one applies these tests with A equal to the
mutated algebra. Its positive half is already the rotated negative
half of the starting algebra. The tests distinguish replacing its
complement by a specified half from predicting the actual complement,
for which the projective-cover formula applies.
