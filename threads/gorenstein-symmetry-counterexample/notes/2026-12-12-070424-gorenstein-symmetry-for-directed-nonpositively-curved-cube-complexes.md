# Gorenstein symmetry for directed nonpositively curved cube complexes

Date: 2026-12-12T07:04:24+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Let X be a finite nonpositively curved cube complex whose edges are oriented consistently on opposite sides of every square. Over any field k, the finite-dimensional quadratic dual of the positive path category of X satisfies Gorenstein symmetry. There is no dimension, specialness or residual finiteness hypothesis.

More precisely, suppose one regular injective dimension is finite. In each nontrivial strongly connected component, the incoming germs at each vertex form a single simplex, and so do the outgoing germs, using the cubes inside that component. Here a component with a directed loop counts as nontrivial. If X has dimension d, the number of paths modulo squares of length n within such a component from any fixed vertex is O((n+1)^d). One-sided finiteness also forces polynomial growth of the whole positive path category by concatenation along the acyclic graph of components.

## The two sectors

Let B denote the positive path category linearized over k, with the two directed routes across each square identified. Use the [cube resolutions and link formula](2026-12-08-111828-regular-injective-dimensions-and-links-of-directed-cubes.md). For a cube W, including a vertex, let L⁺(W) be the link of W in the ascending link at its bottom, and L⁻(W) the link of W in the descending link at its top. These are the outgoing and incoming transverse directions, respectively. An acyclic link means vanishing reduced k-cohomology, including degree −1. In particular the complex with only the empty face is not acyclic.

Put W in B∞ if a descending ray from its top in the universal cover can avoid its hyperplanes. In the finite description one descends through a germ outside W, retaining precisely the forbidden germs which span a square with the step, transported to the next vertex. Call a move that retains all the germs transverse. By the sector formula, up to reversing orientations, the finite-side hypothesis is

    W in B∞ implies L⁺(W) acyclic.

It says that the total graded regular Ext of the right augmentation of B is finite. The opposite test interchanges ascent and descent, and uses L⁻. Work one connected component at a time.

## Transport in both directions

We show by descending induction on dim W that for W in B∞,

* every transverse predecessor also belongs to B∞,
* L⁻(W) is acyclic, and
* there exists an infinite transverse descent.

Every transverse successor belongs to B∞ unconditionally, by prefixing a step. For the first assertion let b be a transverse incoming germ. If an avoiding ray crosses b, it can start with b by square exchanges in a finite prefix. If it avoids b, the larger cube with descending germs W and b lies in B∞. The induction hypothesis gives an infinite descent transverse to this larger cube. Following the parallel copies of the steps on the lower b-face gives an infinite transverse descent at the required predecessor. This uses just the opposite faces of each successive transport cube.

Fix a ray avoiding W. In L⁻(W) let I be the germs whose hyperplanes it crosses. They form a simplex, possibly empty, since all can occur first in a common finite prefix after square exchanges. For each nonempty face D disjoint from I, the larger cube W∪D at the top belongs to B∞. The link of D in L⁻(W) is L⁻(W∪D), hence is acyclic by induction. Consequently deletion of all vertices outside I preserves reduced homology. Indeed, deleting a vertex with acyclic link preserves reduced homology by the star decomposition. At each deletion the acyclicity condition persists on all remaining nonempty faces outside I, by the same argument in their links, using the link of the face enlarged by the deleted vertex when applicable. If I is empty, a nonempty maximal face would have empty link, which is impossible. Thus L⁻(W) is acyclic or has no vertices.

For fixed r use the finite transverse cube complex with vertices the r-cubes. Its j-cubes are (r+j)-cubes with r distinguished coordinates, joining the parallel r-faces. Its two links at W are exactly L⁺(W) and L⁻(W), as in the link formula. By the predecessor and successor assertions the r-cubes in B∞ form a union of components. On this union the sums of reduced Euler characteristics of the ascending and descending links agree, since each cube has one bottom and one top. The former sum is zero. Each term of the latter is zero or −1, so none is −1. This proves acyclicity and gives an incoming transverse step everywhere in this union. Iterating gives the last assertion and completes the induction, also when the largest dimension has no vertices in B∞.

In particular **every descending ray meets every maximal descending cube at its starting vertex**, in the sense of crossing one of its hyperplanes. The same meeting statement holds for each maximal ascending cube and every descending ray from its top by the original hypothesis. If there is a directed cycle in X, all vertices belong to B∞ by the two transport assertions at r=0. Otherwise the sector tests are both finite. Henceforth assume a cycle exists.

## Minimal rays

Use lifted vertices and identify rays from a given vertex with their sets of crossed hyperplanes, up to reordering. A minimal ray has no descending ray from the same vertex with a strictly smaller set. We give the details about this order used below.

For a ray, order its hyperplanes by forced precedence. Two disjoint hyperplanes have to be crossed in the given order, and transverse ones are incomparable. Equivalently take the nested order on their forward halfspaces in the direction of travel. Every finite prefix is an order ideal, and all finite ideals occur as prefixes after square exchanges. Indeed enclose an ideal in a finite prefix and use the linear extensions of the separating hyperplanes of that finite interval, as in the [geodesic description](2026-12-08-111828-regular-injective-dimensions-and-links-of-directed-cubes.md). The order has finite principal ideals and width at most d, since an antichain in a finite prefix can be made simultaneously available and spans a cube. Any infinite ideal is a ray by taking its elements in their original order. Conversely a ray contained in the event set is an ideal, since every separating prerequisite must be crossed. Every infinite ideal contains a minimal infinite one. Partition the original order into at most d chains by the finite width theorem on prefixes and a diagonal subsequence. Every infinite ideal contains the downward closure of one whole infinite chain, because its intersection with some chain is infinite and every element has only finitely many predecessors. A minimal such closure is a minimal infinite ideal. In a minimal ray, each event precedes all but finitely many others, by considering the ideal avoiding that event.

Call an edge vertical if its hyperplane occurs in some minimal descending ray from its top. Call all other edges horizontal. These definitions are invariant under covering transformations. Consider one descending step b from z to y.

1. If a minimal ray R at z contains b, put b first and remove it. The remainder is minimal at y, since a smaller ray would give a smaller one after prefixing b.
2. If b is absent from R, extend b to a maximal descending cube at z. By the meeting statement some event of R in that cube can be taken first. Cross it, carrying b across the square. Repeat. Every event of R is eventually used, since every event precedes all but finitely many and none is repeated. Thus b is transverse to all of R and the parallel steps give a ray at y with the very same hyperplanes. This ray is minimal as well. Its order on hyperplanes is unchanged by the move, so any smaller ray would give a smaller ideal in R.
3. These two rules give a bijection on minimal rays. For a minimal ray T at y, prefix b and take any minimal subray. If it contains b, its tail is T by minimality. Otherwise rule 2 translates it to a subray of T, hence to T itself. Injectivity follows because the possibilities for a preimage are T and T with b adjoined, and two strictly nested sets cannot both be minimal.

It follows that **each incoming vertical germ spans a square with every other incoming germ**. If it belongs to R, the other germ either belongs to R too, so both can be taken first, or is transverse to all of R by rule 2. Furthermore the vertical or horizontal type agrees on parallel edges of every square. Transport across the other descending edge preserves membership of this hyperplane in each corresponding minimal ray by the bijection.

## No directed cycle uses a horizontal edge

At every vertex choose a maximal ascending cube. Its vertical subcube at the bottom meets every minimal descending ray at the top of this subcube. Indeed the full cube meets every such ray at its own top. Cross the horizontal edges first in descent. None can occur in a minimal ray, so the bijections carry the entire minimal rays unchanged to the top of the vertical subcube. In particular the chosen vertical subcube has positive dimension.

Consider a sink strongly connected component of the directed graph of just the vertical edges. Within it, follow these chosen ascending vertical subcubes repeatedly. Finiteness gives a closed path made up of such positive-dimensional steps. Repeat this path backwards forever from a vertex at a step boundary, and lift to a ray R. This ray contains **every** minimal descending ray based there. At each step boundary, a minimal ray loses at least one event on passing through the next subcube. The bijections remove exactly the events crossed and never add events. Hence R crosses infinitely many events of the initial minimal ray. Every other event of the minimal ray precedes all but finitely many of these and must also be crossed by R.

Every finite descending path of vertical edges from that base can now be put first in R. Its first edge lies in some minimal ray and can be moved to the front. The remaining ray still contains all minimal rays at the next vertex by the bijections. Iterate, using only finitely many exchanges for the prescribed finite path. Consequently the path lies, modulo squares, in a descending loop of vertical edges, by taking sufficiently many periods. It stays in the sink component. This shows there is no incoming vertical edge to the sink component, since all its vertices are reachable by descent from the chosen base. In a finite graph every component reaches a sink, so there are no vertical edges between distinct vertical components.

There is no infinite entirely horizontal descent. Such a ray would contain a minimal subray, and one of its events could be moved to the very front by exchanges, contradicting invariance of edge type. Let h(z) be the greatest length of a horizontal path ending at z in the ascending orientation. For a vertical edge y→z, any such path can be moved down to one ending at y. In descent, move the vertical germ past each horizontal step in turn, using the incoming square property and invariance of type. Hence h(y)≥h(z), so h is constant on each vertical component. On horizontal edges h strictly increases. This proves the assertion of the section.

## The reverse test

Inside each strongly connected component all incoming germs span a simplex by the incoming square property and flagness. The full subcomplex of vertical cubes is itself nonpositively curved, since the link on vertical germs is full by invariance on parallel edges. Its components give exactly the strongly connected blocks, including all their paths and square relations.

From the base of the repeated ray in each component the endpoints of descending vertical paths of length n in the cover are parametrized by ideals of size n in that ray. Indeed every such path occurs as a prefix after exchanges, and the hyperplanes determine its endpoint. In a partition into at most d chains an ideal is determined by its initial lengths on the chains. This gives at most (n+1)^d paths modulo squares. Prepending a fixed vertical path to any other starting point gives the same growth bound there, by cancellation in the universal cover. Ascending paths have the same polynomial bound by reversal and summing over the finitely many possible endpoints.

Two outgoing vertical germs not spanning a square could be extended to two ascending loops at their common base. Their words would give a free monoid, since the two first germs cannot start paths to a common lifted endpoint, and a common initial loop can be cancelled. This contradicts polynomial growth. Thus the outgoing vertical germs also span a simplex.

Within this component the only cubes W with nonacyclic descending transverse link are those maximal descending at their top. Such a W meets every minimal descending ray there, since any first germ of such a ray is vertical. It therefore lies outside B∞, since an avoiding ray would contain an avoiding minimal ray. If an ascending ray in the component avoided W from its bottom, it would transport W intact forever by the outgoing simplex property. In the finite transverse graph this reaches a cycle. A vertex on that cycle is in B∞ by descending around it, hence so is W by the predecessor assertion. This contradiction proves the reverse test on the component.

Finally use [triangular decomposition for the graded regular tests](2026-12-05-045206-total-regular-ext-over-triangular-graded-algebras.md). Every block has perfect augmentations by the cubical resolutions, as does the whole category. In the direction needed here, right finiteness passes to a sink block, and its left finiteness then gives right finiteness on the remaining algebra. Successive removal and the two-sided conclusion of the triangular argument give left finiteness on the whole algebra. This proves symmetry by the link formula. The argument identifies the vertical blocks before applying any restriction to components.
