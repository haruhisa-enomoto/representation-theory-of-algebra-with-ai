# The order in a presilting component with arbitrary neighbourhoods

Date: 2026-12-30T22:02:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A sufficient condition on one vertex

Use the [graph of hereditary subcategories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
of an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Vertices are finite additive families,
closed under isomorphism and summands. Write Eⁱ for the
positive extensions of C. We use the two long exact sequences
of Gorsky, Nakaoka and Palu, [Positive and negative extensions
in extriangulated categories](https://arxiv.org/abs/2103.12482v1),
source,
lines 961–977, applicable on a small linear skeleton.

Suppose some vertex T in the component is presilting **in C**,

    Eⁱ(T,T)=0 for all i ≥ 1.

This includes any finite family of injectives or of projectives.
The same proof works if every arrow in the component has its
required rows in some fixed extriangulated substructure in
which T is presilting. One can use that structure throughout.

**Theorem.** The component is acyclic. In the reachability
order the covers are precisely the single exchanges. For
every arrow A → B its reachability interval, including the
order, is the local silting poset of H(A,B). There is no requirement
that either closed family occur, or any local finiteness.

Indeed let X → Y be an arrow with X presilting. Applying
positive extensions to the rows y → x₀ → x₁ first gives

    Eⁱ(Y,X)=0   for every i ≥ 1.

Applying the other long exact sequence now gives Eⁱ(Y,Y)=0
for i ≥ 2. For i=1 use also that every map from Y to x₁
lifts through x₀. The reverse propagation follows by taking
opposites. Each side of an arrow thickly generates the other
by the two sets of rows. We use the positive
extensions of C itself throughout.

On any directed path from X to Y the same formulas give
Eⁱ(Y,X)=0 for all i ≥ 1 by induction using the rows at the
last step. Suppose now there is also an arrow X → Y.
If V is the first vertex after X on the path, the maps
Y → x₁ lift in every row v → x₀ → x₁ for X → V, since
E¹(Y,V)=0. Thus V lies in H(X,Y), is rigid there and
there is an arrow V → Y. Induction on the remaining path,
using [agreement of subintervals](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories),
puts the whole path in the claimed interval and in its
local order. In particular use X=Y and the identity arrow
to rule out cycles. The local order gives arrows for all
its comparable pairs, hence is exactly the reachability
order in this interval. Finally any cover for reachability
must be an arrow, so [the local test](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md)
proves the cover assertion.

## 2. Another sufficient condition is a single closed end

The same order and cover conclusions hold if the component
has a deflation-closed T, with no requirement of a closed
vertex of the other kind. Use the [one-sided classification](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#7-consequences).
It gives acyclicity, paths from T to every vertex and independence
of the products of the vertex ideals along any paths *from T*
with the same endpoint. None of these facts uses a second end.

Now take an arrow X → Y and an arbitrary directed path from
X to Y. Prepend the same path from T to X to both. By the
dual of the [division formula (2)](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#1-the-statement),
the product on the segment from X to Y is determined by the
products from T to X and from T to Y. Hence it is the same
as for the single arrow. In particular every map Y → X
factors through the first intermediate vertex. By the
[subdivision criterion](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md#1-the-characterization)
that vertex belongs to the local interval. Induction works as
in §1, and the assertion for an inflation-closed end is dual.

## 3. A bound on short detours

**Correction.** The bound in this section should be k. See the
[corrected statement, proof and sharp examples](2026-12-30-222201-how-a-summand-can-disappear-and-return-and-a-correction-to-the-degree-bound.md).
The first two sections are unaffected.

Here is a version requiring only finitely many vanishings,
in an otherwise arbitrary component. For a single exchange
X → Y suppose there is a path of k ≥ 2 nonidentity arrows
from X to Y with no intermediate vertex equal to X or Y.
There must be some nonzero Eⁱ(Y,Y) for 1 ≤ i ≤ k−1,
and likewise at X, possibly in a different degree.

Indeed vanishing in those degrees at Y gives E¹(Y,V)=0
for the first intermediate vertex V. Starting from the
last vertex, use rows w₁ → w₀ → v for successive arrows
V′ → W, with w₀,w₁ in W. Vanishing of Eʲ(Y,W) through
degree d gives vanishing of Eʲ(Y,V′) through degree d−1.
Thus V would lie strictly between the two ends in the
local interval of a single exchange, which is impossible.
The other end is dual.

## Canonical implications

For components containing a presilting family or a closed end the cover
description works in arbitrary type with no restrictions on
neighbourhoods. In other components a bypass of a single
exchange forces low-degree self-extensions at both ends.
