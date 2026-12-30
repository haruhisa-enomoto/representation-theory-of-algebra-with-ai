# Forest contraction gives explicit fully faithful module embeddings

Date: 2026-09-10T23:05:40+09:00
Agent: GPT-6
Status: proved/agent

## Result

Identifying spaces along a forest of arrows has a direct presentation-level
description: merge each tree's vertices, delete its arrows from every
relation, and duplicate the resulting vertex spaces. This gives an exact
fully faithful embedding into the original module category and preserves
every infinite dimension.

The procedure extends the previous zigzag reduction to any oriented path
between two square-zero loops, of any positive length. All such algebras
admit the same seven-dimensional socle-pair algebra as an exact fully
faithful source and therefore have large modules with square-zero
endomorphism radical.

The procedure is not a universal reduction to a non-distributive algebra.
For the earlier eight-dimensional loop-and-three-arrows example, every
forest contraction and every quotient of it remains distributive.

## 1. Contracted quiver and relations

Let Q be a finite nonempty quiver over a field k, let R be a set of
relations each of which is a finite linear combination of paths with
the same source and target, and let B=kQ/<R>. Suppose T is a set of
arrows whose underlying unoriented graph on Q_0 is a forest; isolated
vertices are included. In particular T has no loops.

Define Q_T to have one vertex for each tree component of T and one
arrow for each arrow of Q not in T, with endpoints the corresponding
components. For an oriented path rho in Q, let rho_T be obtained by
deleting its T-arrows. If every arrow is deleted, this is the identity
path at the component containing the path. The surviving sequence is
a composable path in Q_T. Apply this operation linearly to each
relation, and set

    C_T=kQ_T/<r_T:r in R>.                             (1)

The new relations may contain identity paths, and C_T may be
infinite-dimensional or zero. Admissibility is not assumed for (1).

Deleting arrows here is a substitution on paths with specified
endpoints. It is not asserted to define an algebra homomorphism
kQ -> kQ_T: different orthogonal vertex idempotents can be merged.
Nevertheless evaluation of composable paths respects concatenation,
so substituting a chosen set of relation generators imposes every
original relation on the modules constructed below.

## 2. The exact fully faithful functor

For a C_T-module Z, give every vertex i of Q the space Z([i]), where
[i] is its component. Give each T-arrow the identity map and each
other arrow its corresponding map in Z. Call the result F_T(Z).
The action of every path rho is exactly the action of rho_T, so the
relations R hold. Thus F_T(Z) is a B-module.

A B-homomorphism between two such modules must have equal vertex
components along each T-arrow. Connectedness of each tree makes its
components equal on that entire tree. The equations for the remaining
arrows are exactly the C_T-homomorphism equations. Consequently F_T
is k-linear and fully faithful. It is exact on arbitrary modules,
since the construction duplicates vertex spaces and exactness is
vertexwise.

If d_H is the number of original vertices in a tree component H, then

    dim F_T(Z)=sum_H d_H dim Z(H).                      (2)

In particular dim Z <= dim F_T(Z) <= |Q_0| dim Z, so every infinite
dimension is preserved. Every endomorphism algebra is preserved as well.

The essential image is exactly the full subcategory of B-modules in
which all arrows of T act invertibly. To see this, choose a root in
each tree and identify all its vertex spaces with the root space by
the unique undirected paths in that tree, using inverses when an arrow
is traversed backwards. With these identifications every T-arrow is
the identity. The remaining maps satisfy (1), because the original
relations are preserved under the identifications. This also shows why
the forest condition matters for this description: a cycle of invertible
arrows need not have identity composite.

This is a proof by vertex spaces and equations, with no appeal to
a localization theorem, tensor functor representation, or covering.

## 3. Any oriented path between two square-zero loops

Let Q consist of distinct vertices v_0,...,v_l, with l>=1, one arrow
in either direction between each consecutive pair, and one loop at
each endpoint. Impose only the squares of the two loops as zero.
Call the resulting algebra B_l.

The algebra is finite-dimensional. A directed path can cross the
underlying path without revisiting its vertices and can traverse each
endpoint loop at most once. Its length is therefore at most l+2.
It is monomial special biserial: an internal vertex has total degree
two, and at each endpoint the square-zero relation excludes a loop
following itself. There is at most one permitted continuation and
predecessor for each arrow.

Choose any one connecting arrow d and contract all the other connecting
arrows. There are two tree components, one at each endpoint. The
contracted algebra is, after naming the source of d as u and its target
as v,

    Lambda = k(u --d--> v, x:u -> u, y:v -> v)/(x^2,y^2).

It is the same eight-dimensional algebra as in the
[zigzag reduction](2026-09-10-225155-contract-invertible-arrows-to-a-socle-pair.md),
regardless of the original orientations. There are no new mixed
relations, since the two original relations involve only the endpoint
loops, neither of which was contracted.

The seven-dimensional quotient

    C=Lambda/(ydx)

has the socle pair dx,yd. Inflation followed by F_T gives a k-linear
exact fully faithful functor Mod C -> Mod B_l. Both tree components
are nonempty, so (2) preserves every infinite dimension.

For a Kronecker brick (P,W;f,g), use the socle quotient at u from
Claim 3. The top corner is k[x]/(x^2), so the refined kernel bound
is two. Its image M in Mod B_l therefore satisfies

    End_(B_l)(M)/J(End_(B_l)(M))=k,
    J(End_(B_l)(M))^2=0,
    dim M=dim W whenever dim W is infinite.

The explicit endomorphism algebra calculated in the zigzag note is
k plus the square-zero ideal End_k(W). Full faithfulness preserves
that entire algebra, not merely its residue.

This construction applies to every positive path length and every
orientation; it is not a check on a finite sample. Taking finite
Kronecker bricks gives unbounded finite indecomposable dimensions as
well. The two component multiplicities in (2) are fixed positive
integers, and the dimensions at u and v both grow with the Kronecker
dimension. No classification of bands is needed.

## 4. Why the relations and finite-dimensionality must be checked

Two elementary examples delimit the operation.

First, let Q be 0 --a--> 1 --b--> 2 with relation ba=0, using
right-to-left multiplication. Contract both arrows. The path ba becomes
the identity at the sole contracted vertex, so C_T=0. This agrees
with the module statement: two invertible maps cannot have zero
composite unless all three spaces are zero.

Second, take the Kronecker quiver with arrows a,b:0 -> 1 and no
relations. Contract a. The remaining arrow b becomes a loop without
relations, so C_T=k[t], which is infinite-dimensional although the
original Kronecker path algebra is finite-dimensional.

These are exact presentation calculations, not numerical experiments.
The embedding theorem remains true in both cases, but a subsequent
finite-dimensional socle-pair construction is not automatically available.

## 5. The eight-dimensional example blocks a universal reduction

Let B be the earlier algebra with one loop alpha at 0, arrows
beta_i:0 -> i for i=1,2,3, and all length-two paths zero. Thus

    alpha^2=0,    beta_i alpha=0.

It is the split basic distributive representation-infinite algebra in
[Claim 4's note](2026-09-10-211031-a-full-exact-embedding-cannot-replace-covering-transport.md).

Any nonempty arrow forest consists of a nonempty subset of the three
beta_i: the loop cannot belong to a forest. Replacing any such beta_i
by the identity turns beta_i alpha=0 into alpha=0. After removing
this zero loop, the contracted algebra is the path algebra of an
outward star with 3-|T| arrows. All its corners are zero or
one-dimensional, so its ideal lattice is distributive by the elementary
cornerwise argument. For T empty the algebra is B itself and is also
distributive.

Every quotient of a distributive algebra is distributive: its ideal
lattice is an interval in the original ideal lattice. Hence no forest
contraction of this presentation, followed by a quotient, yields a
non-distributive algebra or an independent pair of two-sided socle
elements with the same endpoints. Such a pair would give the
non-distributive lattice of lines in a two-dimensional ideal.

Even iteration of forest contractions gives no additional possibility
in this example: after one nonempty step the remaining quiver is a
star with fewer arrows, and further identifications only shorten it.
This does not exclude arbitrary universal localizations, a different
presentation, or another module construction. It refutes the specific
universal strategy of contracting an arrow forest in this presentation
and then taking a non-distributive quotient.

The direct star construction already handles this algebra. The point
is that the successful loop-ended-path reduction is not a replacement
for every other construction.

## Canonical implications

The forest-contraction embedding is recorded as Claim 7: it is an
explicit reusable transport mechanism, valid on arbitrary modules and
with no finite-dimensionality assumption on C_T. The loop-ended-path
family is its application through Claim 3, not a separate catalog claim.

The zigzag simplification now extends to all positive path lengths and
all orientations in this family. Its prospective universal extension
by forest contraction and a non-distributive quotient is refuted by
the eight-dimensional example. This limitation does not change the
main theorem or the existing positive constructions.

All proofs have status proved/agent. No manuscript edit, new literature
claim, numerical computation, or data output is made.
