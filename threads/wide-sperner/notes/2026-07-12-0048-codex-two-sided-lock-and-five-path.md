Date: 2026-07-12 00:48 JST
Agent: codex
Type: proof

# The two-sided five-window lock is impossible; uncrossing extends to five paths

This closes the exact local frontier left in
`2026-07-12-0028-codex-linear-window-four-path.md`.  The first one-sided
locked Hall family has five rank-two windows and middle-set graph
`K_4` minus one edge.  If the lower and upper endpoints of the five windows
are both pairwise distinct, that family cannot occur in **any graded
lattice**.  In fact, distinct lower endpoints force all five upper endpoints
of this lock to coincide.

Using that collapse inside an insertion argument strengthens the preceding
four-demand theorem: any five already feasible equal-rank source--target
pairs in `wide(A)` can be routed by pairwise vertex-disjoint saturated paths.
The first unresolved insertion lock has six paths; its exact candidate
hypergraph is `K_{2,3}`.

No applet computation is used.  The lattice theorem applies automatically to
every existing `n=4,5` certificate and makes a targeted census for the
five-window question redundant.

## 1. Triangle collapse in a graded lattice

Let `L` be a finite graded lattice.  For a rank-two interval `[l,u]`, put

    M(l,u) = {x : l <. x <. u}.

First note that if distinct rank-`r` elements `x,y` lie in `M(l,u)`, then

    l = x meet y,                 u = x join y.              (1.1)

Indeed, `l <= x meet y < x,y`; its rank is therefore exactly `r-1`, so it
equals `l`.  The join statement is dual.

**Lemma 1.1 (triangle collapse).**  Let `x,y,z` have the same rank and
suppose each pair lies in a rank-two window.  Write their lower endpoints as

    a = x meet y,       b = x meet z,       c = y meet z.

If `a,b,c` are pairwise distinct, then the three upper endpoints coincide:

    x join y = x join z = y join z.                          (1.2)

Dually, if the three upper endpoints are pairwise distinct, then the three
lower endpoints coincide.

**Proof.**  The distinct elements `a,b` have rank one below `x` and both lie
below `x`.  Hence their join is strictly above `a` but at most `x`, so

    a join b = x.

Likewise `a join c=y` and `b join c=z`.  Associativity and commutativity now
give

    x join y = (a join b) join (a join c)
             = a join b join c
             = (a join b) join (b join c) = x join z,

and the same expression equals `y join z`.  Equation (1.1) identifies these
joins with the three upper window endpoints.  Order duality proves the last
assertion.  QED.

No distributivity, semidistributivity, or categorical input occurs here.

## 2. The two-sided `K_4-e` lock cannot occur

Suppose four middle elements `v_1,v_2,v_3,v_4` support five two-middle
rank-two windows, one for each edge of `K_4` with one edge deleted.  Suppose
also that the five lower endpoints are pairwise distinct.  The graph has two
triangles sharing an edge.  Lemma 1.1 says that the three windows in each
triangle have one common upper endpoint.  Because the two triangles share a
window, these two common endpoints are the same.  Thus:

**Theorem 2.1 (one-sided collapse / two-sided exclusion).**  A `K_4-e`
family of two-middle rank-two windows with pairwise distinct lower endpoints
has one common upper endpoint for all five windows.  Consequently such a
family cannot have pairwise distinct upper endpoints.  The dual statement
also holds.

Equivalently, any family of two-middle windows whose lower endpoints and
upper endpoints are both pairwise distinct has a triangle-free graph on its
middle elements.  In particular, five such windows on four middle elements
are impossible.

This proves the requested two-sided exclusion at the abstract graded-lattice
level, strictly before the semidistributive/kappa/tau-exceptional constraints
of `wide(A)` enter.

## 3. Independently checked thickness input for `wide(A)`

The routing consequence below uses one representation-theoretic fact from
`2026-07-12-0022-codex-tau-mutation-uncrossing.md`: every rank-two interval
of `wide(A)` has at least two middle elements when `A` is tau-tilting finite.
I independently checked the cited proof chain.

Inside the upper wide category of an arbitrary rank-two interval, the lower
endpoint has corank two.  Buan--Hanson--Marsh's corank-two lemma constructs a
gen-minimal object `U direct-sum V` with two indecomposable summands
(`references/items/arxiv/2506.21372v1/source/arXiv_v1.tex`, lines 526--538).
Both orderings `(U,V)` and `(V,U)` are TF-ordered (lines 541--543).  The
TF-ordering--tau-exceptional--saturated-chain maps are bijections
(`references/items/arxiv/2209.11734/source/arxiv_v1.tex`, lines 894--903),
so the two orderings give two distinct saturated chains and hence two
distinct middles.  This works inside every wide because, in the tau-tilting
finite case, every wide is tau-perpendicular and inclusion is its
tau-perpendicular order (the same source, lines 835--859).

Thus the thickness input used below has been checked independently; mutation
transitivity is not needed.

## 4. Universal five-demand uncrossing

The following abstract form isolates exactly what is used.

**Theorem 4.1 (five-path theorem).**  Let `L` be a finite graded lattice in
which every rank-two interval has at least two middles.  Let

    a_1,...,a_k in L_p,       b_1,...,b_k in L_q,       k <= 5,

have pairwise distinct sources, pairwise distinct targets, and
`a_h <= b_h` for every `h`.  Then the `k` pairs admit pairwise
vertex-disjoint saturated paths.  In particular this holds in `wide(A)` for
every tau-tilting finite `A`, over any field.

**Proof.**  The case `k<=4` is included for completeness.  Choose arbitrary
individual paths and sweep the interior ranks upward.  When rank `j` is
processed, the already processed rank-`j-1` vertices are pairwise distinct.
For path `h`, freeze all other ranks and let

    E_h = {x : p^h_(j-1) <. x <. p^h_(j+1)}.                (4.1)

The lower endpoints are distinct, so the linear-window lemma from the 0028
note (whose two-line meet/join proof is the same rank argument as (1.1)) says
that `(E_h)` is a linear family: two sets intersect in at most one element.
Thickness gives `|E_h|>=2`.  Every subfamily of at most four linear sets of
size at least two satisfies Hall: for four sets, a union of size at most
three would force four distinct two-subsets of a three-element set, but only
three exist.  Choose an SDR at each rank.  Earlier ranks stay fixed, so the
sweep yields four disjoint paths.

Now route the first four pairs by the preceding paragraph, and call these the
**old paths**.  Choose any path for the fifth pair and insert it by another
bottom-up sweep.  The old four remain pairwise vertex-disjoint throughout:
at a processed rank an SDR keeps their vertices distinct, and all other
ranks are unchanged.

Fix a sweep rank `j`.  Match each old path to its current member of its set
`E_h` in (4.1).  If the new path cannot be inserted by an alternating
augmentation, Hall gives a deficient subfamily `S` containing the new path.
No subfamily excluding it can be deficient because the old current middles
already give an SDR.  Therefore

    |union_(h in S) E_h| = |S|-1.                            (4.2)

The rank-`j-1` vertices of all five paths are distinct, so `(E_h)_(h in S)`
is linear, and every set has size at least two.  The elementary four-set
argument excludes `|S|<=4`.  If `|S|=5`, (4.2) gives five linear sets of
size at least two on four vertices.  Every set must have size two (a
three-set leaves only one outside vertex and permits at most three further
linear two-sets).  Hence the five sets are exactly the five edges of
`K_4-e`.

Their lower endpoints are pairwise distinct.  Theorem 2.1 therefore forces
all five upper endpoints `p^h_(j+1)` to be equal.  This is impossible: the
four old paths are vertex-disjoint, so their four rank-`j+1` vertices are
pairwise distinct.  Hall cannot fail.  An SDR repairs rank `j` without
changing any other rank, and induction completes the insertion.  The sources
and targets were distinct from the outset, so the final five paths are
vertex-disjoint at every rank.  QED.

The insertion form is essential.  A simultaneous bottom-up sweep of five
arbitrary paths may indeed encounter the Boolean one-sided `K_4-e` lock from
the 0028 note, because its unprocessed upper vertices can all coincide.  The
four already-disjoint old paths rule out exactly that coincidence.

## 5. Exact first six-path candidate

Try to insert a sixth path into five old disjoint paths.  The same proof
excludes every locked Hall subfamily of size at most five.  A first possible
lock therefore uses all six paths and has six linear candidate sets on five
middle vertices.

It contains no Berge triangle (three windows intersecting pairwise at three
different middles).  Such a triangle, together with the distinct processed
lower endpoints, would force its three upper endpoints equal by Lemma 1.1;
at least two of its windows belong to old paths, contradicting disjointness
of the old upper vertices.

An elementary small-hypergraph argument now identifies the candidate
completely.  A linear, Berge-triangle-free family of six subsets of a
five-element set, each of size at least two, has every set of size two.  To
see this, a set of size four or five leaves room for at most four further
linear sets.  If a three-set has outside vertices `s,t`, every other set must
use `s` or `t`; two distinct sets using `s` and different vertices of the
three-set form a Berge triangle with the three-set, and similarly for `t`.
An additional set using both `s,t` only lowers the possible count by
linearity.  Thus six sets are impossible in the presence of a three-set.

The candidate family is therefore a triangle-free simple graph with five
vertices and six edges.  Equality in Mantel's bound gives the unique form

    K_(2,3).                                                   (5.1)

This is the exact next frontier, not a claimed occurrence.  A quick lattice-
identity check does not collapse it as the triangle did.  If its bipartition
is `{X,Y}` and `{A_1,A_2,A_3}`, and its six distinct lower endpoints are

    p_i = X meet A_i,          q_i = Y meet A_i,

then the rank argument gives

    X = p_i join p_j,          Y = q_i join q_j,
    A_i = p_i join q_i                    (i != j),           (5.2)

and hence the common higher join identity

    X join Y = A_1 join A_2 = A_1 join A_3 = A_2 join A_3.  (5.3)

All six upper window endpoints lie below the common element in (5.3), and
any two of the three on the `X` side (likewise on the `Y` side) join to it.
Unlike the triangle identity, (5.3) does not force two window endpoints to
coincide in an arbitrary graded lattice.  Excluding (or realizing) this
`K_(2,3)` configuration requires a new lattice/categorical input and is left
as the precise six-path frontier.

## Exact status

- Proved at the abstract graded-lattice level: the requested two-sided
  `K_4-e` lock is impossible.
- Proved using the independently checked rank-two thickness of `wide(A)`:
  every five feasible equal-rank demands can be uncrossed simultaneously.
- Open: the six-path insertion step, whose first lock is exactly (5.1).
  No assertion is made that `K_(2,3)` occurs in `wide(A)` or in an abstract
  graded lattice with all required endpoints distinct.

## Proposed ledger changes

- Add `proved/agent`: triangle-collapse lemma for rank-two windows; a
  two-sided `K_4-e` locked family is impossible in every graded lattice.
- Strengthen the tau-exceptional collision theorem proposed in the 0028 note:
  `k<=4` to `k<=5` feasible source--target pairs admit vertex-disjoint
  saturated paths in `wide(A)` (all tau-tilting finite algebras, arbitrary
  field).
- Record the first unresolved insertion lock exactly: six windows on five
  middles, necessarily the graph `K_(2,3)`; resolving its realizability or
  exchange is the next local frontier.
- No change to the MAIN CONJECTURE status and no ledger edit in this session.
