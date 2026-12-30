# Quasi-hereditary order as an order on interval roots

Constructing author: `/root/paper_candidates`, 2026-09-28.
Status: the lemma below is an author proof, not independently audited.
The Flores–Kimura–Rognerud incidence-algebra lattice conjecture remains open.

Target: arXiv:2004.04726v3, `source/main.tex:3157–3159`, labelled
`conj-qh-lattice-poset`. The existing-source eligibility and current source
screen are inherited from the twenty-fifth campaign. The different tree
quiver excerpt at line 3584 is inactive old writing inside the `\if()` block
starting at 3580; the active tree-quiver statement is already a theorem.

## Setup

Let P be a finite poset and work with right modules over its incidence
algebra, over any field. Let w be a total weight order defining a
quasi-hereditary structure. For i≤x, let r_w(i,x) be the w-largest element
of the poset interval [i,x]. The previously proved interval criterion says
that it is also the unique local maximum of that interval's comparability
graph, oriented toward increasing w.

The standard at j is thin, with identity maps, on

    D_j(w) = {x≥j : r_w(j,x)=j}.

The standards occurring in a filtration of the projective P_i are exactly
the D_j(w) for

    j∈R_i(w) = {j≥i : r_w(i,j)=j}.

They are disjoint and partition the upset of i. At x, the containing block
is D_{r_w(i,x)}(w). These statements, including the existence of filtrations
by successively adding the blocks in decreasing w-order, were constructed
in `../../2026-09-28-twenty-sixth/papers/fkr-structural-pass.md`.

## A criterion for filtering a thin quotient

Fix i and a downset C of the upset of i containing i. Let M_C be the thin
quotient of P_i with support C. Then

    M_C∈F(Delta(w))
    iff D_j(w)⊆C for every j∈C∩R_i(w).                 (1)

Here downset is relative to the upset of i; in particular, [i,x]⊆C for
every x∈C.

To prove necessity, suppose a standard filtration exists. At j∈C∩R_i(w),
the factor containing j has root h∈[i,j] with w(h)≥w(j). Maximality of j
on [i,j] forces h=j, so Delta_j occurs and its entire support lies in C.
Conversely, no factor Delta_j with j not in R_i(w) can occur: take h to be
the w-maximum of [i,j]. Then h∈C∩R_i(w), and the already forced factor
Delta_h also contains j, contradicting thinness.

For sufficiency, the projective's standard blocks restricted to C are
exactly those indexed by C∩R_i(w). Under the stated containment, no such
block crosses the boundary of C. They partition C. Their unions in
decreasing w-order are upsets in C, by the same interval-maximum argument
as for P_i. These unions are submodules and their successive quotients
are the required standards. This proves (1).

## Exact order lemma

For two quasi-hereditary weight orders w_1,w_2, the following are equivalent:

    [w_1]≤_QH[w_2], that is, F(Delta(w_2))⊆F(Delta(w_1));

    r_{w_2}(i,x)≤_P r_{w_1}(i,x) for every i≤_P x.     (2)

Proof of the forward implication. Refine a Delta(w_2)-filtration of P_i
by Delta(w_1)-filtrations of its factors. Both filtrations have the forced
disjoint supports described above. At a vertex x, the resulting
Delta(w_1)-block with root r_{w_1}(i,x) lies inside the original
Delta(w_2)-block with root r_{w_2}(i,x). Every vertex in the latter support
is above its root in P. In particular its contained block's root is above
that root, giving (2).

For the converse, fix C=D_i(w_2). By (1), it suffices to prove that
D_j(w_1)⊆C whenever j∈C∩R_i(w_1). Take x∈D_j(w_1). Then

    r_{w_1}(i,j)=j=r_{w_1}(j,x).

Thus j is a local maximum of [i,x]. Quasi-heredity of w_1 makes that local
maximum unique, so r_{w_1}(i,x)=j. Put h=r_{w_2}(i,x). Hypothesis (2)
gives i≤h≤j. Since j∈D_i(w_2), i is the w_2-maximum of [i,j]. Since h is
the w_2-maximum of the larger interval [i,x], these two assertions force
h=i. Consequently x∈D_i(w_2)=C. Apply (1) to every i and use extension
closure of F(Delta(w_1)). This proves the converse.

The root map is intrinsic to the quasi-hereditary structure. Indeed the
standard supports determine the projective filtrations and their uniquely
forced disjoint blocks; r_w(i,x) is the root of the block containing x.
Therefore (2) is an embedding of the actual quasi-hereditary-structure
poset, not merely a comparison of chosen total-order representatives.

## Why this suggests, but does not yet prove, the lattice statement

If P has no induced crown, its comparability graph is chordal. In
particular it has no induced four-crown. Two incomparable elements with
a common upper bound cannot have two incomparable common upper bounds:
those four elements would form a four-crown. Hence their common upper
bounds form a chain. Dually, their common lower bounds form a chain.
It follows that every bounded interval of P is a lattice. The join and
meet of two elements of an interval agree with those computed in any
other interval containing them and supplying the needed bounds.

Given w_1,w_2, any lower bound in quasi-hereditary order must therefore
have interval roots at least

    l(i,x) = r_{w_1}(i,x) join_P r_{w_2}(i,x).

However, l itself need not be a valid root map. On the diamond
0<1,2<3, use the weight orders

    3<1<0<2,       3<2<0<1.

Their standard supports are respectively

    ({0,1},{1,3},{2,3},{3}),
    ({0,2},{1,3},{2,3},{3}).

The proposed roots have l(0,3)=3 but l(1,3)=1 and l(2,3)=2. No total
weight order can have these maxima. Any genuine lower bound must raise
the last two roots to 3. In this example the forced repair gives the
all-simple structure.

An arbitrary repair cannot simply raise the root of the larger interval
to escape an incompatible subinterval. If a join l(i,x)=j is newly forced,
then both original roots already occur in [i,j], and their join there is
again j. Thus every feasible lower bound has root j on [i,j]. This forces
j to dominate every vertex of that smaller interval in its weight order.
This is a useful constraint for a potential closure construction.

What remains unproved is that all such forced repairs admit a unique least
valid root map for every crown-free P. No monotonicity, termination-to-a-
valid-root theorem, or compatibility theorem for those repairs is asserted.
The opposite implication for arbitrary incidence algebras containing an
induced crown also remains outside the present lemma. No lattice closure
is claimed.

## Computation and provenance

The only new finite operation was reading the already computed size-five
data and taking componentwise intersections of its recorded standard
supports. It found the same diamond obstruction to naive intersection;
the example above and the order lemma have symbolic proofs. No new module
engine, QPA run, larger poset enumeration, data output, source fetch,
canonical edit, or commit was used in this pass.
