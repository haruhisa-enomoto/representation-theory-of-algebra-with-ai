# What the two closures see in a component without closed vertices

Date: 2026-12-30T21:51:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. There are always two extremal classes in a finite component

Use a finite connected component Ω of the
[hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
at size n. The ambient category is essentially small, idempotent
complete and extriangulated, Hom-finite over a commutative
Artinian ring with bilinear extensions. Families are full
additive and closed under isomorphisms and summands.

Identify two vertices when each can be reached from the other
by a directed path. Order the resulting classes by reachability.
**This is always a bounded poset.** Its least class consists of
the vertices from which every vertex is reachable. Its greatest
class consists of the vertices reachable from every vertex.
It [need not be a lattice](2026-12-30-211940-two-limits-on-the-order-in-components-without-closed-vertices.md#1-collapsing-strongly-connected-components-need-not-give-a-lattice).

Indeed the lifts of any two vertices have a join and a meet
in the [lattice over Ω](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md),
valid for [finite components in any type](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md).
Projection gives some common upper and lower bounds. Apply this
repeatedly to the finite set of vertices. Alternatively only
the completion of a pair of outgoing arrows to a commutative
square by a local join is needed. It gives common successors
of two paths starting at the same vertex by a rectangular grid.
Existence of a common successor is then transitive, by applying
this to two paths out of the vertex in the middle. Hence it holds
throughout a component, and common predecessors work dually.

Let s(A) be the projectives in H⁺(A) and q(A) the dual step.
Iteration of s from any vertex eventually lies in the greatest
class. Indeed if an element of that class can be reached in j
arrows, then it reaches sʲ(A) by the distance formula upstairs.
One can take j ≤ |Ω|−1. Dually iterating q reaches the least
class. Reaching the class does not require fixing a vertex of
the class.

## 2. Two intersections that measure failure of closure

Write Q A for all deflation targets from A, Sub A for all
inflation sources into A. For modules these are the quotients
and submodules of arbitrary finite sums. Form the two families

    T = ⋂_{A in Ω} Q A,               U = ⋂_{A in Ω} Sub A.

For any representative V of the least class and W of the
greatest class,

    T = Q V,                         U = Sub W.                   (1)

Indeed A → B implies Q A ⊆ Q B and Sub A ⊇ Sub B by the
defining rows and composition. In particular both intersections
have **at least n** indecomposable types. In this finite
component the following are equivalent.

* There is a quotient-closed vertex.
* There is a subobject-closed vertex.
* T has n types.
* U has n types.

Here and below use the admissible closures in an extriangulated
category. If T has n types, then V ⊆ Q V = T forces equality,
giving a closed vertex. If a quotient-closed vertex occurs,
its quotient closure has only n types. The dual argument and
the [presence of both ends given one](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#3-a-step-toward-any-larger-class)
finish the proof. Thus a component misses both closures precisely
when both intersections are strictly larger than n. One may test
this without deciding whether a cycle is present.

There is a single ideal giving both intersections. Put

    G = ⋂_{A in Ω} [A],

where [A] is the ideal of maps factoring through members of A.
Then T is the class of targets of deflations in G and U is
the class of sources of inflations in G. For the first assertion,
a deflation factoring through A has target in Q A by cancellation.
Conversely given t in T choose for every A a deflation from A
to t. Two deflations to t have a common refinement by the
common-target diagram, with deflations to both sources. Iterate
over the finite set Ω. The composite to t is a deflation lying
in every [A]. The other assertion is dual. This extends the two
readings of [the common object ideal](2026-12-30-171229-intersect-the-object-ideals-in-a-component.md)
to every finite component, including the ones with cycles.

## 3. The intersections can differ arbitrarily in size

Over any field take the quiver on d leaves pointing to the
centre 0, with d ≥ 2. Let L have a one-dimensional space at
each vertex and all arrows identities. Write S for the simple
at leaf 1 and K for the submodule of L obtained by removing
that leaf. A whole size-two component consists of

    {S,L}  →  {K,L},                0 → K → L → S → 0.            (2)

All endomorphism rings of these three indecomposables are k.
Among the distinct types the only nonzero maps up to scalar
are the indicated inclusion and projection, whose composite
is zero. Thus the two approximation tests hold.

For clarity, there are no additional arrows even when the
quiver has infinite type. Any map between sums of S,L
decomposes into identities, copies of L → S and maps from
or to zero. Split off identity components and use ordinary
row reduction for the remaining scalar matrix. Dually the
list for K,L uses the inclusion K → L. It follows that
monomorphisms between sums of S,L split and epimorphisms
between sums of K,L split. The kernels of epimorphisms
between sums of S,L lie in add(S,L,K), and the cokernels
of monomorphisms between sums of K,L do as well. An outgoing
neighbour of {S,L} must therefore lie in this three-type
family. The candidate {S,K} is impossible. In the minimal
left approximation row K → L → S the identity of S would
have to lift through L → S. The same obstruction rules out {S,K}
as an incoming neighbour of {K,L}, using the identity of K
for the other test. This proves (2).

For this component T has exactly d+1 types, L and all the
leaf simples. Indeed the representations generated by L
are precisely those for which each arrow is onto. Necessity
passes to quotients, and for sufficiency split each leaf
space over the central space to get copies of L and leaf
simples. The latter are quotients of L.

On the other side U = Sub L consists of all representations
with each arrow injective. Identify the leaf spaces with
subspaces of the centre to embed into a sum of copies of L.
Already for d=2 there are four types in U, given by a
one-dimensional centre and an arbitrary subset of the leaves.
Indeed two subspaces always admit a simultaneous coordinate
basis by first taking a basis of their intersection. Thus
the two sizes are 3 and 4 in alternating A₃.

For d ≥ 4 the second family has infinitely many types.
For every positive m take centre V ⊕ V with V=kᵐ, and use

    V ⊕ 0,       0 ⊕ V,       graph(1_V),       graph(Jₘ)

at four leaves, zero at all others. Here Jₘ is one nilpotent
Jordan block. Endomorphisms have to be diag(f,f) with f
commuting with Jₘ. These form the local ring k[t]/(tᵐ), since
a commuting endomorphism is determined by the image of a
cyclic vector. Hence these representations are indecomposable
and their dimensions distinguish them. For d=4, (2) is a
two-vertex component with five types in T and infinitely many
in U. Taking opposites interchanges the two outcomes.

## 4. Why the finiteness of the component matters

In the [Kronecker preprojective exact category](2026-12-27-154317-kronecker-preprojective-finite-size-failure.md)
consider the size-two component of {P₀,P₁}. It contains
all the pairs {Pⱼ,Pⱼ₊₁}, j ≥ 0. In fact

    {Pⱼ,Pⱼ₊₁} → {Pⱼ₋₁,Pⱼ}               (j ≥ 1)

uses Pⱼ₋₁ → Pⱼ² → Pⱼ₊₁ from that note. The components are
multiplications by the two variables with one sign change.
Maps Pᵢ → Pⱼ for i ≤ j are multiplications by homogeneous
polynomials of degree j−i. For example the monomial basis
calculation in [the graph theorem](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#1-finding-the-two-ends-from-anywhere)
gives the dimension j−i+1 and these multiplications are
linearly independent. This proves both approximation tests
and factorization of maps between the end terms. But there
are no maps from larger to smaller indices. Thus T is zero,
even though n=2. This is an infinite component with the
subobject-closed end {P₀,P₁} alone.

## Canonical implications

Collapsing mutual reachability always gives a bounded poset
for a finite component. The common ideal detects the presence
of closed vertices by either size alone. On components missing
them both, the two sizes can even be finite on just one side.
