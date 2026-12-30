# Minimum hosts for radical-square-zero algebras

Date: 2026-12-05T00:51:33+09:00
Agent: Codex
Status: proved/agent

Let R=kQ/J², where J is the arrow ideal of a finite quiver; loops, parallel arrows, sources and sinks are allowed. Let I consist of the vertices with an incoming arrow, and H of those with an outgoing arrow. Put Aᵢⱼ=#(i→j) for i∈I and j∈H. The nonnegative integral rank of A is the least t for which A=UV with U,V nonnegative integer matrices of inner size t, with rank zero for a zero or empty matrix. Then

    n₂(R) − n(R) = nonnegative integral rank of A.

This is also the supremal nonnegative integral rank of the mixed higher extension matrices in CGD-026(b), attained using third extensions alone.

## The lower bound

For i∈I the simple right module Sᵢ embeds in a projective as the span of an incoming arrow. Let Xᵢ be the cokernel. Dually, for j∈H the simple Sⱼ is a quotient of an injective, using an outgoing arrow. Let Yⱼ be the kernel. Dimension shifting in the two variables gives

    Ext³(Xᵢ,Yⱼ) ≅ Ext²(Sᵢ,Yⱼ) ≅ Ext¹(Sᵢ,Sⱼ).

Its dimension is Aᵢⱼ. Every mixed extension matrix of degrees at least three has nonnegative integral rank at most the number of extra simple types in any global-dimension-two host, by [the extension factorization](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md). This proves the lower bound simultaneously for both assertions.

## Constructing a minimum host

For a factorization with t columns in U, introduce t vertices zₕ. Replace all arrows indexed by I×H by Uᵢₕ arrows i→zₕ and Vₕⱼ arrows zₕ→j. Keep all original arrows outside I×H. Impose as zero relations all length-two paths with an old middle vertex. Every surviving path of positive length between old vertices is either a retained arrow or a pair through one new vertex. There are precisely Aᵢⱼ such pairs from i to j, and the product of any two positive-length paths between old vertices vanishes. A basis bijection therefore identifies the corner on the old vertices with R.

The host is finite-dimensional since every path of length three has an old internal vertex. No arrow can both end and begin a zero relation. For a new incident arrow its new endpoint prevents one of the two roles. For an old arrow i→j outside I×H either i originally had no incoming arrow or j had no outgoing arrow, and the replacement preserves these absences. For a simple in a quadratic monomial algebra the kernel of the arrow presentation of the radical of its projective is the sum of the follower ideals bB indexed by zero relations ab. Here each such b begins no zero relation, so bB is projective. This proves gl.dim B≤2. The host has n(R)+t simples and realizes the lower bound.

For example, with m vertices and exactly one arrow between each ordered pair, including each loop, the matrix consists entirely of ones. Exactly one extra simple suffices for every m, although all m simple types occur as nonprojective second-syzygy summands, already in the second syzygy of a simple. Thus the number of such types can exceed the minimum number of extra simples by an arbitrarily large amount. The [truncated polynomial examples](2026-12-05-002828-extension-ranks-and-the-sharp-bound-in-the-gorenstein-case.md#the-rank-discrepancy-for-truncated-polynomial-algebras) exhibit the opposite discrepancy between the ambient cost and the higher-extension rank.
