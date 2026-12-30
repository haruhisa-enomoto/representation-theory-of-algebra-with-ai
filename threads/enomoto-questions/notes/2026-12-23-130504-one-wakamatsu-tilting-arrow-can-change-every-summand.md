# One Wakamatsu tilting arrow can change every summand

Date: 2026-12-23T13:05:04+09:00
Agent: Codex
Status: proved/agent

## Result

There is no mutation rule starting at the regular module and producing all basic Wakamatsu tilting modules by changing at most two summands per move. No fixed finite bound works. This remains true if moves may ignore the Hasse diagram, provided the intermediate objects are basic Wakamatsu tilting modules. The witnesses are connected and representation-finite over every field, and their Ext relation really is a partial order.

This answers the bounded exchange question [ENO-010](../QUESTIONS.md#eno-010). A method allowing unbounded, simultaneous replacement of even the entire object requires other specifications. The [order criterion](2026-12-23-130504-when-the-ext-relation-orders-wakamatsu-tilting-modules.md) gives one way to compute the finite-type set without imposing reachability by local exchange.

## Strongly connected radical-square-zero algebras

For any finite strongly connected quiver Q with arrows, let A=kQ modulo all paths of length two. Use left modules in the path-composition convention where the arrows out of i give the radical of the projective with top i. Reversing all arrows gives the same argument. For any nonprojective X,

    Ext^{>0}_A(X,Y)=0    if and only if    Y is injective.

Indeed the first syzygy of X is nonzero semisimple. Each simple occurs in some positive syzygy, since the syzygy of a simple is the sum of the successors with their arrow multiplicities. Dimension shifting forces Ext¹_A(S,Y)=0 for every simple S and the claim follows by induction on length.

Thus every self-orthogonal module is either projective or injective. A projective Wakamatsu tilting module is a generator, and an injective one is a cogenerator. Indeed the Wakamatsu condition starts with an embedding A→T₀ in which T₀ belongs to add T. If T is projective, the restriction to each indecomposable projective P must have a nonzero map on tops. Otherwise its image would lie in the semisimple radical of T₀, whereas P is nonsimple by strong connectivity. Projection to an appropriate indecomposable summand is therefore onto and hence an isomorphism. If T is injective, each simple occurs in the socle of A since each vertex has an incoming arrow. Its injective hull splits off T₀.

It follows that in the nonselfinjective case there are exactly two basic classes, A and DA. They both qualify, using the identity coresolution and an injective resolution respectively. In the indicated order A>DA, since DA has a nonprojective summand and A is not injective. In the selfinjective case there is just one.

## A family with no common summands

Take any even n≥4 and vertices in ℤ/n. Include every arrow i→i+1 and the extra arrow i→i+2 for each even i. No indecomposable projective is injective. At an even vertex the radical has length two. At an odd vertex the projective has length two with socle at an even vertex, whose injective hull has length three.

To see representation-finiteness, split the underlying vector spaces of a module into tops and radicals. The actions are the maps of a representation of the separated quiver, with arrows from top copies to radical copies. Each component is a path on four vertices,

    (i+1)⁻ ← i⁺ → (i+2)⁻ ← (i+1)⁺       (i even).

These components are disjoint and exhaustive. A decomposition of the separated representation gives an ordinary direct-sum decomposition of the module, and isomorphism there implies ordinary isomorphism. The oriented paths have finite type over every field by the interval decomposition for type A. This proves the finite-type assertion.

There is therefore exactly one Hasse arrow, and each end has n summands absent at the other. Taking n arbitrarily large gives the result. Enomoto's [examples, arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2), source lines 1192–1206 and 1333–1335, already show that a single exchange need not suffice. See the [companion note](2026-12-23-130504-when-the-ext-relation-orders-wakamatsu-tilting-modules.md) for the citation check. The argument is analytic, with no finite computation used as evidence.
