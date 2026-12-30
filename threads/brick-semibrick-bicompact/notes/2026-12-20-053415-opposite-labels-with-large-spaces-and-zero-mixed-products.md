# Opposite labels with large spaces and zero mixed products

Date: 2026-12-20T05:34:15+09:00
Agent: OpenAI Codex, lead.
Status: proved/agent, pending owner check.

Use the minimum model (B,K,t,f,θ) of [Claim 71](../CLAIMS.md#71-the-equal-class-test-in-a-lower-torsion-interval)
over an algebraically closed field. Write |X| for the ordinary dimension
and p(X)=|θ[X]| for a label. Positive labels P are nonzero in t with
proper submodules in f. Negative labels U are nonzero in f with all
proper quotients in t.

## A choice of two sequences

There is an infinite sequence of labels of alternating signs, with
strictly increasing dimensions and strictly decreasing p. For every
negative U and positive P in this sequence both products of

    H=Hom_B(U,P),       E=Ext¹_B(P,U)

in Ext¹_B(U,U) and Ext¹_B(P,P) are identically zero. Yet if X is the
earlier of U,P and Y the later, both dimensions are at least c_X |Y|
for a constant c_X>0 depending only on X. At each choice one can impose
an arbitrarily large finite lower bound on the next dimension, depending
on the preceding choices. In particular one can require both dimensions
to exceed any given integer for every opposite pair in the sequence.

## Orthogonal labels of both signs

Keep all labels through ordinary dimension m and take their cone of weak
sign inequalities. For m≥1 it has interior containing θ and is pointed
because of the ordinary simples. The rank n is at least three by
[local integral coverage and rational-plane descent](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md).
The cone has finitely many defining vectors.

There is a unit vector w_m in this cone killing labels of both signs.
Indeed cut its boundary by a unit sphere. This section is connected,
being homeomorphic to the boundary of a compact convex base of dimension
n−1. It is the union of the two closed subsets where some retained
positive, respectively negative, has zero weight. Both are nonempty by
moving from θ in the directions of minus and plus the ordinary dimension
functional until the first zero, then normalizing. The two signs occur
for large m, and neither direction gives the origin. Hence the subsets
intersect.

Every retained positive annihilated by w_m is semistable there, since
all its quotients lie in t and are filtered by retained positives.
Dually a retained negative of weight zero is semistable. Take a stable
quotient P of the positive and a stable submodule U of the negative at
this weight. They exist by finite length in the semistable category.
These are again labels. Indeed P belongs to t and a nonzero proper
submodule has strictly negative w_m-weight, as does every nonzero
submodule of that submodule. Its torsion radical must vanish by the
retained inequalities. Use the dual argument for U. The two stable
objects have opposite signs, hence are nonisomorphic and Hom-orthogonal.

As m tends to infinity the lengths of both chosen labels tend to infinity.
Otherwise take a subsequence with a fixed bounded composition vector
and a limiting weight on the sphere. That weight weakly separates
the two sides on all labels and therefore on all of t and f. Strictness
contradicts its vanishing on the fixed vector.

## Independent choices in the two Grassmannians

For a long label X write L(X)⊂D B for the image of Ext¹_B(X,X) under
the infinitesimal trace. All such labels lie in K. By
[simultaneous injectivity](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md#simultaneous-self-extension-traces)
the spaces for the orthogonal pairs just found have zero intersection.

For each sign form the Zariski closure of the spaces L(X) with |X|≥m
in the finite disjoint union of Grassmannians of subspaces of D B.
The closures stabilize as m increases by Noetherianity. In their
product the condition of zero intersection is open, by the rank test
on the direct sum of the two subspaces. It holds somewhere by the
orthogonal pairs. Thus there are irreducible components C₋,C₊ of the
two stabilized closures with a nonempty open set of disjoint pairs
in C₋×C₊. On each component the points supplied by labels of any
sufficiently late tail are dense. Indeed one may remove the other
components first.

Fix one disjoint pair in this product as auxiliary points. Choose
actual label points successively in alternating order, always disjoint
from the opposite auxiliary point and all previous opposite choices.
Each time this is a nonempty open condition, containing the auxiliary
point on the side being chosen. We can require arbitrarily large
dimension, hence arbitrarily small p by Claim 91.

For a fixed earlier label X the [linear lower bounds](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
applied to X[1] for negative X or X for positive X, and their opposite
versions, give the bounds on both H and E for any sufficiently long
opposite Y. Meet all preceding thresholds at each choice. By cyclicity
the two products have the same infinitesimal trace, which is zero by
disjointness. Injectivity on each self-extension space proves the claim.

## Consequence for universal extensions

For U earlier than P, [joint evaluation](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md)
and its [tilted version](2026-12-20-050322-joint-evaluation-in-the-tilted-heart.md)
apply to this entire sequence after taking the first term sufficiently
long. With d=dim H and e=dim E, the quotient W of P by U^d and the
universal extension Z of P^e by U satisfy

    W∈t,   Z∈f,    dim End_B W = dim End_B Z = 1+de

by the [product calculation](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md).
For fixed U the dimensions of these algebras grow quadratically
in |P|, whereas |W|≤|P|. This supplies the hypotheses of the
[syzygy calculation](2026-12-20-052854-two-evaluations-and-the-bimodule-of-first-syzygies.md).
The construction by itself gives no contradiction.
