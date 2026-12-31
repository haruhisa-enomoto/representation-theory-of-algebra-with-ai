# Three repeated vertices in a brick-finite corner

Date: 2026-12-31T21:56:36+09:00
Agent: Codex (constructing agent /root/fac)
Status: proved/agent, without independent audit or owner check

For CGD-010 let A be a finite-dimensional loopless brick-finite
algebra over an algebraically closed field. If some idempotent
corner has d≥4 loops at one vertex, then

    Loewy length A ≥ 2^(d−1),

and at least one omitted primitive vertex in the basic reduction
has **noncommutative local corner**. In particular when all
primitive local corners of A are commutative every corner has
at most three loops per vertex. This improves the [previous
estimate](2026-12-31-205000-exponential-cost-of-many-loops-in-brick-finite-corners.md)
for d≥4 and applies to finite-global-dimension brick-finite
algebras. The unrestricted uniform bound on corner global
dimension remains open.

## A restriction on the transition from four to three

Use the basic reduction and notation D,M,N,I,n of the cited proof,
after deleting the other retained vertices. Thus n≥d, and the
scalar-source triangular algebra with old part D and outgoing
module M is a quotient of the ambient algebra. We use two simple
ways to pass brick-finiteness to smaller tests.

First, any idempotent corner of a brick-finite algebra is brick-finite.
Indeed induction along the idempotent is fully faithful by adjunction
and restriction back is the identity. Second, let T be a subquotient
of M and let g be a sum of vertices in D. For any subquotient H
of Tg over gDg, infinitely many submodules K⊆Hᵃ with only scalars
among the scalar-entry a-by-a matrices preserving K, in distinct
GL_a(k)-orbits, are impossible. Indeed in the corner on the source
and g use the outgoing module Mg. Write H=B/C with B⊆Mg, and
replace K by its inverse image inside Bᵃ. The corresponding
quotient of (Mg)ᵃ, with source space kᵃ, has endomorphisms exactly
the scalar-entry matrices preserving K, since the source generates
it. Isomorphisms likewise require orbit equivalence. We may
equivalently work over the image of gDg on H.

We claim that if T is a quotient of M with dim End_D T=4,
there is a primitive g with dim Tg≥4. Suppose otherwise. The last
iteration in the cited proof gives a submodule J of T and a
submodule K containing J with

    T/K ≅ J,     dim End_D J=3,     2 dim Jg ≤ dim Tg

for every primitive g. Thus each Jg has dimension at most one.
The endomorphisms of such a module are scalars on each connected
component of its support, using all nonzero actions as edges.
Consequently J has precisely three disjoint connected components.

Choose one vertex from each component and restrict to their
three-vertex corner D′ of D. Write T_i for the spaces of T at
the chosen vertices. Each is uniserial over its local corner, of
dimension two or three. Write its basis from the head downwards
along a radical element acting by a single Jordan block, as in
the previous proof. The bottom line is the J part and the quotient
by all but the head is the T/K part. Therefore every action
between different chosen vertices kills the bottom line and has
image below the head.

## Transitions between middle layers

When two of the T_i have dimension three, no action between them
can have a nonzero coefficient from the middle layer to the
middle layer. Indeed suppose it occurs from i to j. It cannot
also occur from j to i since the product would act with nonzero
middle diagonal entry, impossible for a radical element. On
the two-vertex corner take the submodule with full space at i
and the last two layers at j, then divide out the bottom line
at i. On these two planes every reverse action vanishes.

The local images on the planes are the dual numbers, and some
forward matrix takes the lower vector to a vector with nonzero
upper coefficient. Multiplying on either side by the two local
Jordan shifts gives all four matrix directions. Thus the image
algebra has two dual-number vertices and a free arrow between
them, with the arrow and its three local products independent.
This image is brick-infinite. Put the lower Jordan shift on both
planes and give the arrow the matrix

    [ 0  λ ]
    [ 1  0 ]

for λ≠0. An intertwiner between two such representations uses two
lower triangular matrices with constant diagonal on each plane.
The arrow equation kills both off-diagonal entries, equates the
two diagonal scalars and forces the scalar to be zero for distinct
parameters. This contradicts brick-finiteness of the corner and
its quotients.

## Three doubled lines

We may now keep the first two layers at each chosen vertex,
quotienting by the bottom line when the dimension was three.
The discarded lines form a submodule. On the resulting H, every
radical action between distinct vertices goes from the upper
line to the lower one and kills the lower one. This uses the
middle-layer exclusion in dimension three and the original bottom
and head conditions in dimension two. Local radicals also act by
such shifts.

Draw an arrow i→j for i≠j if this action is nonzero. We show the
outdegree is at most one. If there were arrows i→j and i→k,
the effective three-vertex algebra B on H would contain the two
independent matrix units for these actions. The scalar-source
algebra on B with outgoing module H would have a quotient with
two sources, the new source and i, and sinks j,k, with all four
arrows. Indeed the effective radical has square zero, and the
upper lines of H survive as independent arrows from the new
source after killing the radical square. Keep only the four
arrows indicated. This quotient has infinitely many bricks
generated at the new source together with i, by putting lines
on all four vertices and varying one nonzero arrow.

This is indeed a quotient test here. The T in the claim is a
quotient of M and H is a quotient of its restriction. Passing to
the effective old algebra B and to this outgoing module is a
surjective homomorphism of the triangular algebras because the
action on H factors through B.

If one vertex, say 1, has no incoming arrow, use two copies of H
and write e₁,e₂ for the multiplicity basis. Define a submodule
on vertex 1 by the span of the two vectors

    upper⊗e₁ + lower⊗λe₂,       lower⊗e₁.

At vertices 2 and 3 take both lower dimensions and respectively
the upper lines e₂ and e₁+e₂. This is stable since no arrow
enters 1. A scalar-entry matrix preserving the submodule preserves
the three indicated upper lines, hence is scalar. The same three
lines are fixed across the family, so a change of multiplicity
basis cannot alter λ. This contradicts the submodule test.

Otherwise each vertex has precisely one incoming and one outgoing
arrow, giving a directed three-cycle. Number vertices cyclically
with arrows i→i+1. Use three copies of H, and at i take the span

    upper⊗e_i + lower⊗a_i e_{i+1},
    lower⊗e_i,     lower⊗e_{i−1},

where a₁=a₂=1 and a₃=λ≠0. The outgoing arrow sends the upper
line into the indicated lower plane at its successor. Every
scalar-entry matrix taking one such submodule into another is
diagonal by the three upper lines. Its entries satisfy

    a_i d_{i+1} = a′_i d_i.

For fixed parameter the matrix is scalar, and for an invertible
matrix the product of the a_i is invariant. This gives a second
contradiction and proves the claim.

## Consequences for loops

Starting at I with endomorphism dimension n≥4, stop the iteration
at dimension four. Every module in this iteration is a quotient
of its predecessor, so the claim applies at that stage. At some
primitive g we obtain dimension at least four, whence

    dim Ig ≥ 4·2^(n−4) = 2^(n−2).

The Jordan block on Ig comes from rad(gDg)⊆(rad D)² by
looplessness. As in the earlier estimate the Loewy length of A
is therefore at least 2·2^(n−2)≥2^(d−1).

Finally gDg cannot be commutative. Otherwise the effective
action on Ig would centralize its radical Jordan block, so
End_{gDg}(Ig) would contain all polynomials in this block.
The block of length at least four contradicts the graph argument
of the cited proof applied on this one-vertex corner. Explicitly,
on two copies of Ig use the graphs of z+λz³ for the Jordan
operator z. A scalar-entry two-by-two matrix taking the graph at
λ into that at μ has entries satisfying

    c+d(z+λz³) = (z+μz³)(a+b(z+λz³)).

Comparison through degree three gives c=b=0, d=a, aλ=aμ,
contradicting brick-finiteness by the submodule test.
Since gDg is a quotient of the omitted primitive local corner,
that corner itself is noncommutative.
