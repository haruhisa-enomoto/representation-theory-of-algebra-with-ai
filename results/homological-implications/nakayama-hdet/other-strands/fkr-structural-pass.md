# Interval maxima and the simplicial-deletion obstruction

Constructing author: `/root/paper_candidates`,2026-09-28. Scratch only.
The Flores–Kimura–Rognerud incidence-algebra lattice conjecture remains
open. The following elementary criterion is a new author derivation, not
independently audited or owner-checked. No computation is used.

The exact recorded target/source and prior bounded GF(3) pilot are in
`.research-scratch/homological-implications/2026-09-28-twenty-fifth/papers/HANDOFF.md`.
The active source is arXiv:2004.04726v3,
`references/items/arxiv/2004.04726v3/source/main.tex`, formal conjecture
`conj-qh-lattice-poset`3157–3159.

## The interval criterion

Let P be a finite poset, A its incidence algebra over any field, and w a
total order on its vertices. Write w(x) for distinct numerical ranks
representing that order. A local maximum in an interval[i,x] means a
vertex j whose w-rank is greater than every other vertex in[i,x]
comparable to j. Equivalently, j is a sink of its comparability graph
oriented toward increasing w.

**Lemma.** The total order w makes A quasi-hereditary if and only if every
nonempty interval[i,x] has exactly one local maximum.

Proof. Work with right modules. P_i is thin on the upset of i, with
identity structure maps. The standard Δ_j is thin on

    D_j={x≥j : w(j)=max{w(y):y∈[j,x]}}.

Indeed, the trace of each projective at a weight above j removes its
upset; the remaining support is exactly D_j. Set

    R_i={j≥i : w(j)=max{w(y):y∈[i,j]}}.

Suppose P_i has a standard filtration. Every factor Δ_j has j≥i and can
occur at most once, since P_i has each vertex dimension one. If j∈R_i,
the factor containing vertex j must be Δ_h for some i≤h≤j with
w(h)≥w(j). The defining maximality of j forces h=j. Thus Δ_j occurs.
Conversely, suppose Δ_j occurs and j∉R_i. Let h be the w-largest vertex
of[i,j]. Then h∈R_i, so Δ_h occurs, and j∈D_h. This contradicts the
one-dimensionality at j. Consequently the factors are precisely Δ_j
for j∈R_i.

At a vertex x≥i, the number of these factors containing x is the number
of j∈[i,x] that simultaneously maximize[i,j] and[j,x]. These are exactly
the local maxima of[i,x]. This proves necessity.

Conversely, assume unique local maxima in every interval. The preceding
count shows that the sets D_j, j∈R_i, partition the upset of i. The unique
local maximum of[i,x] is its global w-maximum. Order these blocks by
decreasing w(j). Their successive cumulative unions are upsets: if y∈D_j
and x≥y, the w-maximum k of[i,x] has w(k)≥w(j), so x is in a block
appearing no later. These cumulative upsets are submodules of P_i, and
their successive quotients are the standards Δ_j. Therefore every P_i
is standard-filtered. Total orders are adapted and the standard diagonal
multiplicities are one, so source Proposition `simple-def-qh`765ff proves
quasi-heredity. ∎

## Relation to the forbidden crowns

The comparability graph of P is chordal exactly when P has no induced
crown Z_n, even n≥4. Indeed, a chordless graph cycle of length at least
four must alternate in the transitive orientation: two consecutive edges
oriented the same way would create a transitivity chord. Thus it is even
and its induced subposet is precisely a crown. The converse is immediate.

The standard simplicial-vertex elimination property of chordal graphs
therefore suggests deleting a vertex v whose entire comparability
neighborhood is a chain. Such a vertex has at most one immediate lower
neighbor and at most one immediate upper neighbor. This is stronger than
choosing an arbitrary beat point. However, it does not by itself provide
a map of quasi-hereditary-structure posets.

## Exact obstruction to a naïve deletion map

Let P be the diamond0<1,2<3, and delete the simplicial vertex v=1. The
orders

    2<0<3<1,       2<3<0<1

have identical standard supports on P:

    D_0={0,2}, D_1={1,3}, D_2={2}, D_3={3}.

They are quasi-hereditary by the lemma (or the evident projective
filtrations). On the remaining chain0<2<3, however, the first restricted
order gives D_0={0,2}, whereas the second gives D_0={0,2,3}. Thus
restriction of total orders does **not** descend to a function on
quasi-hereditary structures, even for this smallest simplicial deletion.

An interval-valued correspondence might still support an induction, but
neither its interval property nor a reconstruction theorem for joins and
meets has been proved. No claim that deletion preserves lattice structure
is made. This is the precise remaining gap; no size-seven enumeration was
started.
