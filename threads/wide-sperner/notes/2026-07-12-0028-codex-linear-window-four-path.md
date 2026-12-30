Date: 2026-07-12 00:28 JST
Agent: codex
Type: proof

# Linear rank-two windows strengthen mutation uncrossing to four paths

This is an append-only strengthening of
`2026-07-12-0022-codex-tau-mutation-uncrossing.md`.  The lattice structure
forces distinct rank-two windows to have at most one common middle.  In the
bottom-up Hall sweep, the lower endpoints of all current windows are already
pairwise distinct, so its candidate hypergraph is linear.  Consequently the
universal two-path statement in the preceding note strengthens to four
simultaneous feasible paths.  The first possible sweep lock has five paths
and a completely determined `K_4`-minus-an-edge shape.

The only representation-theoretic input used below is the arbitrary-field,
tau-tilting-finite rank-two thickness theorem audited in the preceding note:
every rank-two interval of `wide(A)` has at least two middles.  Thus all
conclusions apply to every representation-finite algebra over any field.

## 1. Distinct rank-two windows intersect in at most one middle

Let `L` be any finite graded lattice.  For a rank-two interval `[l,u]`, write

    M(l,u)={x : l <. x <. u}.

**Lemma 1.1 (linear-window lemma).**  If `[l,u]` and `[l',u']` are distinct
rank-two intervals whose lower endpoints have the same rank (and hence whose
upper endpoints have the same rank), then

    |M(l,u) intersect M(l',u')| <= 1.

Indeed, two distinct common middles force `l=l'` and `u=u'`.

**Proof.**  Suppose distinct `x,y` are common middles.  If `l!=l'`, then
`l` and `l'` are incomparable elements of the same rank, so

    l,l' < l join l' <= x,y.

The join has rank at least `rk(l)+1=rk(x)` and lies below `x`, hence it equals
`x`; the same argument makes it equal `y`, a contradiction.  Therefore
`l=l'`.  Dually, if `u!=u'`, then

    x,y <= u meet u' < u,u'.

The meet has rank at most `rk(u)-1=rk(x)` and lies above `x`, so it equals
`x`; similarly it equals `y`, again a contradiction.  Thus `u=u'`, contrary
to the windows being distinct.  QED.

In particular, pairwise distinct lower endpoints alone, or pairwise distinct
upper endpoints alone, make the family of middle sets a **linear
hypergraph**: two hyperedges meet in at most one vertex.  This applies to
`wide(A)` because the poset of wide subcategories under inclusion is a
lattice; in the tau-tilting-finite scope it is finite and graded by the number
of simple objects.

## 2. Hall automatically holds for at most four linear thick windows

**Lemma 2.1.**  Let `(E_a)_{a in I}` be a linear family of finite sets with
`|E_a|>=2`.  Every subfamily of at most four sets satisfies Hall's condition.

**Proof.**  One or two sets are immediate.  Three sets have union of size at
least three: after two sets their union has at least three elements, and the
third cannot shrink it.  For four sets, suppose their union had at most three
elements.  No set can have size three, since any other set of size at least
two inside the same three-element union would meet it twice.  Hence all four
sets would be distinct two-subsets of a set of size at most three.  There are
only three such two-subsets, a contradiction.  QED.

**Theorem 2.2 (universal four-demand routing).**  Let `A` be tau-tilting
finite.  Let `a_1,...,a_k` be distinct elements of rank `p` and
`b_1,...,b_k` distinct elements of rank `q>p` in `wide(A)`, where `k<=4` and
`a_h<=b_h` for every `h`.  Then the `k` pairs admit pairwise vertex-disjoint
saturated paths.

**Proof.**  Choose arbitrary individual paths and run the bottom-up Hall
sweep of Lemma 5.1 in the preceding note.  When rank `j` is processed, the
rank-`j-1` vertices are pairwise distinct: they are the distinct sources for
the first stage and were made distinct at the preceding stage thereafter.
Consequently the current candidate sets

    M_h(j)={x : p^h_{j-1} <. x <. p^h_{j+1}}

are linear by Lemma 1.1.  Each has at least two elements by tau-exceptional
rank-two mutation.  Lemma 2.1 supplies Hall at every stage, so the sweep
finishes.  QED.

Thus any counterexample to the rank-one symmetric linkage needs a genuinely
five-or-more-path interaction.  This conclusion is stronger than merely
saying that a frozen arbitrary collision needs at least three paths: the
one-sided disjointness maintained by the sweep raises the minimum lock size
to five.

## 3. Exact first lock and incidence-cycle obstruction

Consider a locked Hall subfamily `S` arising during the bottom-up insertion
sweep.  Put `r=|S|`.  The preceding note proves

    |union_{a in S} M_a(j)|=r-1,

and every `M_a(j)` has size at least two.  Lemma 1.1 makes this a linear
hypergraph.  Lemma 2.1 gives `r>=5`.

If `r=5`, the union has four vertices.  Every hyperedge must have size two:
an edge of size at least three leaves only one outside vertex, and linearity
then permits at most three further edges of size at least two.  The five
edges are therefore five distinct two-subsets of the four vertices, namely
the graph `K_4` with one edge deleted.  This is the unique first local lock.

More generally, let `B_S` be the bipartite incidence graph between the `r`
windows and their `r-1` candidate middles.  It has `2r-1` vertices and at
least `2r` edges.  If it has `c` connected components, its total cycle rank is

    |E(B_S)|-|V(B_S)|+c >= c+1.

Hence every lock contains a component with at least two independent cycles.
In particular, proving that the dynamically arising incidence graph is a
pseudoforest would exclude all sweep locks.

That pseudoforest property does **not** follow from tau-exceptional mutation,
linearity, or one-sided disjointness.  It already fails in the Boolean wide
lattice of a semisimple algebra with four simples.  Let `U={1,2,3,4}` and let
the four rank-three middles be `v_i=U\{i}`.  Take the five rank-two windows
whose middle pairs are

    {v_1,v_2}, {v_1,v_3}, {v_1,v_4}, {v_2,v_3}, {v_2,v_4}.

Their lower endpoints `v_i intersect v_j=U\{i,j}` are all distinct, while
their common upper endpoint is `U`.  Their candidate hypergraph is precisely
`K_4` minus `{v_3,v_4}`.  Four old windows can occupy all four middles, for
example

    {v_1,v_3}->v_3,  {v_1,v_4}->v_1,
    {v_2,v_3}->v_2,  {v_2,v_4}->v_4,

leaving the new window `{v_1,v_2}` locally locked.  This is only a frozen
one-rank obstruction: all five upper neighbours coincide and changing that
unprocessed rank can unlock it.  It is not a global linkage counterexample.

If both neighbouring ranks are already pairwise disjoint, Lemma 1.1 still
gives linearity, now from both sides.  Whether the extra two-sided endpoint
condition forces a pseudoforest (or another Hall-sufficient structure) in
wide lattices is not settled by the mutation sources audited here.  This is
a precise next local question, but the bottom-up sweep itself guarantees
only lower-side disjointness, so even a positive answer would still require a
two-sided or backtracking routing scheme.

## Proposed ledger changes

- Proposed `proved/agent` lattice lemma: distinct rank-two windows in a finite
  graded lattice share at most one middle.
- Strengthen the proposed collision theorem from the preceding note: for
  every tau-tilting finite algebra, any `k<=4` distinct feasible equal-rank
  source--target pairs admit vertex-disjoint saturated paths.
- Strengthen the sweep obstruction: its first possible locked Hall set has
  five paths and is uniquely `K_4` minus an edge; every lock has an incidence
  component with at least two independent cycles.
- Record the Boolean four-simple local model as evidence that linearity and
  one-sided disjointness do not imply a pseudoforest and do not remove the
  need for backtracking.
- No change to the MAIN CONJECTURE status and no ledger edit in this session.
