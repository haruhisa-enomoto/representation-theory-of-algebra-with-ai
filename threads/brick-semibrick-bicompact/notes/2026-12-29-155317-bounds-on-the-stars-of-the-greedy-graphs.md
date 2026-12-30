# Stars in the two graphs of a greedy basis

Date: 2026-12-29T15:53:17+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use [the greedy basis](2026-12-29-155317-joint-evaluation-and-squares-for-greedy-selections.md) in the minimum model with small
cost parameter. The first-extension graph has degree at most
three. The Hom graph has degree at most four. At degree four
on the Hom graph, for three of the neighbors all the pair
maps are epic and all pairs involving the fourth are monic,
or the two orientations are reversed. Here at a negative
center N and positive neighbors P,Q the pair map is N→P⊕Q
with both entries nonzero, and at a positive center one uses
the dual convention. In particular a degree-four center has
three or more epic outgoing maps if negative, or three or
more monic incoming maps if positive.

For independent lists at a sufficiently small weight cutoff
the Hom graph has degree at most three as well.

## The rank-two family

At a negative center N with four positive neighbors P_j use
matrices

    π : N² → ⊕ P_j

whose rows are their indicated maps times four pairwise
nonproportional nonzero functionals on the two-dimensional
multiplicity space. As the ordered cross ratio varies, the
cones are mutually orthogonal bricks by the following detail
of the [square argument](2026-12-29-150802-cones-of-maps-across-the-two-lists-at-a-weight-cutoff.md). For a morphism of the cones
the obstructing class ξ∈Ext¹(⊕P_j,N²) vanishes on pullback
along π. In each entry of that pullback in Ext¹(N,N) take
traces. Contributions from distinct P_j lie in independent
subspaces by simultaneous infinitesimal trace injectivity
on the semibrick of the P_j and cyclicity. Since each row of
π is nonzero, the mixed-product test forces ξ=0. The vertical
maps on the ends thus reduce to a matrix on the two-dimensional
space and scalars on the neighbors. A nonzero such matrix must
be invertible, since a rank-one matrix has only one possible
image line among the four distinct target lines and can kill
at most one source line. Hence it preserves the ordered cross
ratio, and the endomorphisms are scalars.

None of the displayed matrices can be monic or epic, since
either condition would hold on a neighborhood, giving ordinary
modules in 𝒦 of equal class with vanishing Hom, by the same
small-weight test as for a square. Dualize for a positive
center, using pushout in place of pullback. For the Ext graph
the same four lines with the roles of the ends reversed already
give ordinary extensions with mutually orthogonal middles.
This is also the [four-line test](2026-12-29-120841-bricks-after-removing-a-full-negative-trace.md).

## The two-color test

Each pair map is monic or epic by the argument with the torsion
radical of its image. At a negative center, if the map has
nonzero kernel its image is in t. Pair evaluation makes the image
all of P⊕Q. At a positive center argue dually. Color the edges
of the complete graph on the neighbors by these two alternatives,
allowing either color in case of an isomorphism. If two disjoint
edges have the same color one can specialize the four rows to
two repeated pairs, using the two coordinate functionals. The
corresponding matrix is monic or epic, whichever color was used.
This is impossible by openness in the family of all rows and
the rank-two argument. On four vertices a coloring without two
disjoint equal-colored edges is necessarily a triangle and the
complementary star. Indeed exactly one of each of three opposing
pairs is red, and three pairwise meeting edges form a triangle
or a star. On five vertices each color would have at most four
edges by the same pairwise meeting condition, which is impossible.
At a negative center no two individual maps can be monic at
degree four: all pairs containing either such neighbor would
have the same color and include disjoint pairs. Dualize for a
positive center.

## A cutoff with independent classes

For the matrix π at a negative center use the [splitting
argument](2026-12-29-155317-cones-of-incidence-matrices-at-an-independent-weight-list.md). Its target still has distinct summands,
and for the f-quotient Z of its image use [joint evaluation](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md).
Indeed the two maps N→Z span a space of some dimension h,
and N^h→Z for a basis is jointly monic and epic. The same
splitting of the cone follows, impossible for the mixed brick
cones above. At a positive center one uses joint evaluation for
maps from a t-object to a fixed positive label. The first-extension
assertion for a weight cutoff needs no independence hypothesis.
