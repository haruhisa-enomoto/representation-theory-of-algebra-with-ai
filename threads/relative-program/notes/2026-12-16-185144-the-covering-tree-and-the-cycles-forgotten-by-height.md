# The covering tree and the cycles forgotten by height

Date: 2026-12-16T18:51:44+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The graph one actually needs

Take the [walk groupoid Π](2026-12-16-184605-the-homotopy-class-of-a-match.md#2-the-groupoid) of finite
connected valued mesh data, with specified rotations. In particular
a pair is an extra arrow even when it has no middle. Use any
compatible positive integer lengths. Write π for the group of
loops at a base vertex modulo the mesh homotopies, ℓ for length
with signs on inverses and H for ker(ℓ : π → ℤ).

Take the connected component Y of the integer cover containing
the chosen vertex at height zero. Form a graph Γ.

* Its vertices are the translation chains of Y, the letters of
  the Coxeter word in that component.
* Its edges are the orbits of ordinary arrows under successive
  rotations e ↔ e^∨. Keep these separate even if they join the
  same two letters. For the Coxeter form add their weights.

**Theorem.** The corresponding graph of the universal mesh cover
is the **universal covering tree of Γ**. Its deck group over Γ is

    H ≅ π₁(Γ).                                                       (1)

Thus the precise ambiguity left by integer degree is the free
group of the cycles between letters. Height gives the universal
cover, component by component, exactly when Γ is a tree. In the
[example with two four-step paths](2026-12-16-184605-the-homotopy-class-of-a-match.md#1-a-path-that-is-zero)
the graph is a square. The distinguished translation chain
a,b,c is one letter and x,u,z are the other three.

Moreover all finite connected meshes here have residually finite
π. The finite covers already distinguish all classes, hence all
the information used by homotopy transport. Under the
[strict inequalities for finite realization](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md) the group
π itself is free, with a finite graph formula in §3.

The guiding reference is Bongartz and Gabriel,
[*Covering spaces in representation-theory*](https://doi.org/10.1007/BF01396624),
§4.2 (text, lines 148–251).
They prove a homotopy equivalence with a graph for tree-finite
translation quivers, with a loop per periodic component. We use
their graph and give the groupoid argument for the conventions here,
including valued arrows, separate rotations and loops. The height
kernel calculation needs no finiteness assumption on tree types.

## 2. Contracting translation chains

In any cover having a height function strictly increasing on the
generators, the pair arrows form disjoint linear chains. Ordinary
arrows are also arranged in strings by rotation. Indeed each
arrow has at most one next and one previous rotation, and the
height of its initial vertex increases under forward rotation.

The fundamental groupoid of this mesh, up to choosing one base
vertex per translation chain, is the free walk groupoid of the
graph of chains and rotation strings. To see this, use the unique
pair walks in each chain to identify all its vertices, then retain
one ordinary arrow from each rotation string. Each subsequent
rotation is prescribed by

    e^∨ = e⁻¹ r_a,                 e : a → x.

The same holds going backwards. No relation is left, even on a
two-sided infinite string, since reaching any individual arrow
requires only finitely many substitutions. Equivalently, an
inverse sends a graph edge to the chosen arrow with the unique
pair walks on its two sides. A rotated arrow represents the
same edge with opposite orientation. No edge is internal to a
chain, by the strict order a < x < σa when the successor exists.
At a last member there is no later member of the same chain.

Apply this calculation to Y. A walk lifts to a loop precisely
when its total length is zero, and every homotopy (1) of the
[walk construction](2026-12-16-184605-the-homotopy-class-of-a-match.md#2-the-groupoid) lifts with fixed
endpoints. The loop group of Y is therefore H. The universal
mesh cover maps to Y by length. Over either a translation chain
or a rotation string the projection is bijective on each lift,
by the absence of cycles and unique lifting in both directions.
Consequently it induces a graph covering. Explicitly fix a
chain upstairs and an incident edge downstairs. The endpoint
of a chosen representative arrow on that chain downstairs has
one lift on the chosen chain upstairs. Lifting the arrow there
determines the incident rotation string uniquely.

The universal mesh cover is simply connected by its walk
construction. Applying the same contraction there proves that
its graph is a tree. The H-action is free on lifted chains since
a deck transformation preserving a chain would fix the unique
lift of each of its positions. It is transitive on the lifts
of a chain by transitivity on lifts of one position. This proves
(1) with its deck action. In particular two walks with the same
endpoints and length differ precisely by the reduced loop obtained
from the lifted walks in the graph.

## 3. The group before taking the length kernel

Work downstairs again. Call a vertex periodic when it is on a
cycle of pairs. The periodic components are the connected
components on those vertices using both pairs and ordinary arrows.
An ordinary arrow belongs to a cycle of rotations exactly when
both endpoints are periodic. Indeed two rotations apply σ to
both endpoints. Finiteness then gives the assertion in either
direction.

Form the finite graph Δ with one vertex for each open translation
chain and one for each periodic component. Keep one edge for each
noncyclic rotation string. There can be loops and multiple edges.
For each periodic component E let π_E be the fundamental group of
its induced mesh. Then

    π ≅ π₁(Δ) * (free product of the π_E).                            (2)

In fact eliminate all but one arrow in each noncyclic string as
in §2. The remaining relations use only arrows within periodic
components. Contract the open chains, choose a base and connecting
walks within each periodic component and then a spanning tree of
Δ. The remaining free generators are just the edges outside that
tree. This proves (2) directly from the presentation.

For E its own height graph Γ_E is finite. A cycle of pair arrows
contributes just the total length of the cycle in chains across
the entire integer cover, and every rotation cycle also gives
finitely many strings. More precisely after a number of rotations
returning to the original arrow its starting height has advanced
by a fixed positive amount. Thus π_E has a finitely generated free
kernel under length by (1).

Under the strict inequalities, Γ_E is a tree. Here is the argument.
Use the positive vector in normalized coordinates and the strict
inequalities at one, dropping all terms outside E. Pull it to
vertices of the lift, and on each chain average over one common
period, obtaining positive u_i. Each incident rotation string
contributes once in each gap between successive chain members,
running also once through the members of the other chain.
This is the two-chain alternation of
[the reflection proof](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#2-local-data-for-reflections).
Equivalently sum over one common height period of the two
alternating chains and their incident string. We obtain

    2u_i > Σ_{edges i—j} b_{ij} u_j.

The matrix with diagonal two and off-diagonal entries minus the
summed weights is positive definite, by conjugating on both
sides with diag(u) and using strict diagonal dominance. Each
edge has weight at least one. The indicator of a cycle including
a two-edge cycle would have nonpositive quadratic form. Hence
there is no cycle. By (1), ℓ is injective on π_E. Its image
contains a positive length from a cycle of pairs. Thus π_E is
infinite cyclic, and

    rank π = |edges of Δ| − |vertices of Δ| + 1
               + number of periodic components.                       (3)

This recovers the extra loop of Bongartz and Gabriel. In this
case the height components are universal exactly for rank zero,
or rank one with nonzero length on a generator.

## 4. Finite covers suffice even without the inequalities

In any periodic component E, use the cycles of pairs to make
positive loops t_a at every a, all of the same length N. Choose
N to be a common multiple of the lengths of those cycles,
large enough that along each the number k of pair steps for
length N has 2k divisible by every rotation period in E.

For an ordinary arrow e : a → x, traversing one rotation gives
d(e) + d(e^∨) equal to the pair length at a, with d denoting
arrow length. The next rotation uses the pair at x. Thus after
2k rotations the difference of final and initial arrow lengths
is the difference of the lengths advanced by the k pair steps
at x and a. The arrow has returned, so the two lengths advanced
are equal. In particular the k pair steps also give t_x.
Repeated application of (1) of the walk construction now gives

    t_a e = e t_x.

This holds as well for pair arrows by construction. Thus at a
base vertex t is central in π_E. It follows that

    ℓ⁻¹(Nℤ) inside π_E  ≅  π₁(Γ_E) × ⟨t⟩,

a subgroup of finite index. This describes the periodic factors
in (2) without strictness.

For clarity the separation argument is elementary. A nontrivial
reduced word in a free group acts nontrivially on some finite
set. Draw the word on distinct successive points and extend
each partial generator bijection to a permutation. A direct
product with ℤ is still residually finite. If a subgroup of
finite index is residually finite, for each nonidentity element
one can find a subgroup of finite index in the whole group
missing it, either the first subgroup or a subgroup of finite
index in that one. Act on its cosets.

Finally in a reduced word in a free product, take a finite
permutation action for each syllable moving one point to a
different one. Identify that endpoint with the starting point
for the next syllable and perform no other identifications.
For any one factor its actions are on disjoint sets since
consecutive syllables are from different factors. Extend its
action by the identity elsewhere. This gives a finite action
of the free product moving the initial point of the word to
the final one. Hence π is residually finite by (2).

To separate two different classes with the same endpoints apply
this construction to their difference loop, connecting to the
base by any chosen walk. An action of the loop group extends to
the groupoid by choosing one walk to every vertex. This gives
the required finite cover. Taking products separates any finite
list of distinctions at once. In particular the action on finite
covers determines the individual forward classes in
[the matching](2026-12-16-184605-the-homotopy-class-of-a-match.md#5-matching-local-systems-and-covers).

## Canonical implications

The covering tree comes from the same groupoid as the matched
walks. Cycles of the height graph measure exactly the loss of
information in passing to lengths. The free group assertion in
the finite Hom case agrees with the classical graph formula, and
finite covers detect the walk classes even outside that case.
