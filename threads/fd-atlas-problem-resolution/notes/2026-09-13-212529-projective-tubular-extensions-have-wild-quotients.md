# Projective extensions of C(2,3,6) have proper wild quotients

Date: 2026-09-13T21:25:29+09:00
Agent: /root
Evidence: proved/agent

Let k be algebraically closed and let B be the canonical algebra of weights
(2,3,6). For every nonzero finite-dimensional projective right B-module M,
the one-point extension B[M] is wild but is not minimal wild. It has a
proper wild quotient with ten simple modules. The dual statement holds for
one-point coextensions by nonzero injectives.

This excludes one construction family for FDA23-023. It does not settle
the Atlas question or address arbitrary nonprojective extension modules.

## Presentation and source

Use paths in traversal order. The quiver of B has a source s, a sink t,
and three internally disjoint directed paths from s to t of lengths 2, 3,
and 6. Their single canonical relation is p₂−λp₁−p₃, where λ≠0.
There are 2+(2−1)+(3−1)+(6−1)=10 vertices. For the right projective
P_i=e_iB, adjoining a new source * and an arrow *→i, with no new relations,
gives B[P_i].

Helmut Lenzing and José Antonio de la Peña, *Extended canonical algebras
and Fuchsian singularities*, arXiv:math/0611532v1 (2006), provides the
canonical presentation and tubular criterion in source lines 472–518,
and the projective-extension presentation and wildness lemma in lines
534–571. The exact local source is
`references/items/arxiv/math-0611532v1/source/arxiv-source.tex`;
[versioned source identity](https://arxiv.org/abs/math/0611532v1).
In particular, 1/2+1/3+1/6=1 makes B tubular and tame. The paper's
wildness result alone does not establish the quotient obstruction below.

## A proper wild quotient

First take M=P_i. If i≠t, kill the idempotent at t. Every term of the
canonical relation ends at t, so the relation vanishes in this quotient.
The remaining quiver is the nine-vertex affine E₈ tree with one extra
leaf * attached at i. If i=t, instead kill s. Every term of the relation
starts at s; the resulting quiver is again the affine E₈ tree with an
extra leaf, now attached at t. In either case the quotient is a hereditary
path algebra on ten vertices. The deleted idempotent generates a nonzero
proper ideal.

Here is an explicit wildness check, independent of the leaf's position or
the orientation. On the affine E₈ subtree put the vector δ with central
coordinate 6 and successive coordinates on its three arms

- 3;
- 4, 2;
- 5, 4, 3, 2, 1.

Its Tits form q₀(x)=Σ_v x_v²−Σ_edges x_u x_v satisfies q₀(δ)=0:
both sums are 120. All its coordinates are positive. On the enlarged
tree put x_v=2δ_v at old vertices and x_*=1. If i is the attachment
vertex, then

`q(x) = 4q₀(δ) + 1 − 2δ_i = 1 − 2δ_i < 0`.

Thus the hereditary quotient is wild, by the hereditary representation-type
classification (equivalently the nonnegativity restriction for finite or
tame hereditary algebras). The tame Tits-form restriction is also explicitly
stated in the cited source, lines 548–556. Inflation along the quotient
shows that B[P_i] is wild, and this proper wild quotient disproves its
minimality.

For arbitrary nonzero projective M, write M=P_i⊕N. The projection M→P_i
induces a surjective homomorphism B[M]→B[P_i] of triangular matrix
algebras, identical on B and on the new scalar vertex. Composing it with
the preceding ten-vertex quotient proves the assertion. Passing to
opposites proves the coextension statement.

## Canonical implications

FDA23-023 remains unresolved. Turn two of the current three-turn review
window closes all projective extensions of this candidate base. A continued
attack must use nonprojective modules or a different construction; the
availability of those unexplored modules is not itself a route to full
resolution. The next substantive turn must conduct the scheduled review.
