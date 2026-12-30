Date: 2026-07-12 00:22 JST
Agent: codex
Type: proof

# Tau-exceptional mutation gives interval flips, two-path uncrossing, and locked Hall sets

Campaign subtask: investigate the rank-one symmetric linkage through
tau-exceptional sequences, Bongartz/co-Bongartz completion, and the
Buan--Hanson/Buan--Marsh category of wide subcategories.  The outcome is a
nontrivial collision-exchange theorem rather than a canonical global family.

For every tau-tilting finite algebra, all saturated chains in every interval of
`wide(A)` are connected by single-rank tau-exceptional mutations; every
rank-two interval has a nontrivial cyclic mutation orbit of middle elements.
It follows that any two feasible source--target pairs at equal ranks can be
routed by vertex-disjoint saturated paths.  For three or more paths, the exact
one-rank obstruction is a Hall-deficient, fully occupied family of mutation
cycles (a **locked Hall set**).  A bottom-up sweep works whenever no such set
appears, and a concrete sufficient condition is that every rank-two interval
have at least `k` middle elements for `k` simultaneous paths.

This sharply distinguishes existence of one completion path, pairwise
uncrossing, and the full simultaneous rank-one linkage required by
`2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md`.

## 1. Exact literature dictionary and hypotheses

All statements below use inclusion as the order on wide subcategories and
`rk(W)=|sim W|`.

1. Buan--Hanson define the tau-cluster morphism category with objects the
   tau-perpendicular subcategories and morphisms

       g_U^W : W -> J_W(U)

   indexed by basic support-tau-rigid objects; composition uses the inverse
   reduction map.  See A. B. Buan and E. J. Hanson,
   *Tau-perpendicular wide subcategories*, Nagoya Math. J. 252 (2023),
   local accepted source
   `references/items/arxiv/2107.01141/source/BuanHanson_final.tex`, lines
   708--734.  Their category is not itself an injective path selection: a
   projective corank-one reduction has two parallel irreducible morphisms
   (`P` and `P[1]`) with the same wide endpoints, while a nonprojective one
   has one; same source, lines 972--998.

2. For a functorially finite wide `W`,

       J_W(M)=M^{perp_W} intersect {perp_W}(tau_W M).

   Tau-exceptional sequences are defined recursively by iterating `J_W`.
   Saturated top chains in the poset of tau-perpendicular subcategories are
   in bijection with tau-exceptional sequences.  In the tau-tilting finite
   case every wide is tau-perpendicular and the tau-perpendicular order is
   precisely inclusion.  A checkable exposition of the exact statements is
   E. Barnard--E. Hanson, *Exceptional sequences in semidistributive lattices
   and the poset topology of wide subcategories*, arXiv:2209.11734v1,
   `references/items/arxiv/2209.11734/source/arxiv_v1.tex`, lines 806--849
   and 861--903.  The chain bijection there cites Buan--Marsh, *A category of
   wide subcategories*, IMRN 2021, Theorem 10.1.

3. Buan--Hanson--Marsh define mutually inverse left/right mutations
   `phi_i, psi_i` by mutating the adjacent pair in the appropriate iterated
   tau-perpendicular category.  The mutation preserves the joint `J`-category.
   Every pair in a tau-tilting finite category is mutable in both directions.
   See A. B. Buan--E. J. Hanson--B. R. Marsh, *Mutation of tau-exceptional
   pairs and sequences*, arXiv:2402.10301v1,
   `references/items/arxiv/2402.10301v1/source/arXiv_v1.tex`, lines 1332--1513
   (pair mutation and preservation of `J`) and 1613--1680 (sequence mutation
   and mutation completeness).  The underlying `J`-category and its rank
   formula are at lines 538--543.

4. The newer transitivity input is A. B. Buan--E. J. Hanson--B. R. Marsh,
   *Transitivity of mutation of tau-exceptional sequences in the tau-tilting
   finite case*, arXiv:2506.21372v1.  Its source is
   `references/items/arxiv/2506.21372v1/source/arXiv_v1.tex`.  The exact facts
   used here are: every wide is a module category of a tau-tilting finite
   algebra (lines 203--239); mutation of adjacent pairs and preservation of
   `J` (lines 433--484); the corank-two gen-minimal completion and the two
   TF-orderings (lines 526--539); and transitivity for all sequences with a
   fixed terminal wide (lines 515--524 and 714--725).  This source is an
   arXiv preprint, not treated here as a `proved/literature` ledger claim.

The sources work over an arbitrary field: the 2024 paper states this
explicitly at lines 180--203 and 270--272, and the 2025 paper fixes an
arbitrary field at lines 133--140.  No algebraic-closure or infinite-field
hypothesis occurs.  The results below therefore hold for every tau-tilting
finite algebra, hence in particular for every representation-finite algebra
over any field.  Passing to a wide subcategory is legitimate because in this
scope it is equivalent to the module category of another tau-tilting finite
algebra.

## 2. Interval mutation theorem

Let `A` be tau-tilting finite and let `U subset V` be wide subcategories.  Let
`C(U,V)` be the graph whose vertices are saturated chains from `U` to `V`,
with an edge when two chains differ at exactly one rank.

**Theorem 2.1 (interval flip connectivity).**  `C(U,V)` is connected.
Moreover, every edge can be realized by a left or right tau-exceptional
mutation inside `V`.

**Proof.**  Work in the wide category `V`, which is a module category of a
tau-tilting finite algebra.  Put `m=rk(V)` and `r=rk(U)`.  Under the
tau-exceptional chain bijection, a sequence

    X=(X_{r+1},...,X_m),     J_V(X)=U,

corresponds to the saturated chain

    U=C_r <. C_{r+1} <. ... <. C_m=V,
    C_j=J_V(X_{j+1},...,X_m),

where the empty suffix gives `C_m=V`.

Mutation at positions `i,i+1` is performed in
`C_{i+1}=J_V(X_{i+2},...,X_m)`.  It leaves that suffix fixed and preserves
the joint `J` of the mutated pair.  Hence it leaves every `C_j` fixed except
possibly `C_i`.  Thus a nontrivial mutation changes exactly one intermediate
wide.  The 2025 transitivity theorem says that all sequences with terminal
wide `U` lie in one mutation orbit.  Ignoring any trivial mutation steps gives
a path in `C(U,V)` between arbitrary chains.  QED.

**Corollary 2.2 (rank-two mutation cycle and thickness).**  If
`X<Z` is a rank-two interval in `wide(A)`, then its middle elements form one
finite orbit under left mutation (right mutation is its inverse), and there
are at least two middle elements.

**Proof.**  Apply Theorem 2.1 inside `Z`.  A saturated chain from `X` to `Z`
is a tau-exceptional sequence of length two, so there is only one mutation
position.  Transitivity therefore makes the middle elements one cyclic orbit.
For nontriviality, apply the corank-two lemma from the 2025 source inside `Z`:
the gen-minimal module `P_s({}^perp X)` has two distinct indecomposable
summands `L direct-sum M`.  Both `(L,M)` and `(M,L)` are TF-orderings, hence
give two distinct tau-exceptional sequences (the TF-ordering--sequence map is
a bijection), and therefore two distinct middle wides.  QED.

This also gives a precise negative verdict on a mutation-invariant
"canonical completion": already in every rank-two interval, the mutation
action is transitive and has no fixed middle.  A distinguished completion
requires additional data (an order, orientation, stability condition, etc.);
Bongartz/co-Bongartz completion and mutation alone do not select one.

## 3. Universal two-path uncrossing

The next statement is purely order-theoretic once Corollary 2.2 is known.

**Theorem 3.1 (two-path uncrossing).**  Let `a_1,a_2` be distinct elements
of rank `p` and let `b_1,b_2` be distinct elements of rank `q>p` in
`wide(A)`.  Suppose `a_h <= b_h` for `h=1,2`.  Then there are vertex-disjoint
saturated paths from `a_1` to `b_1` and from `a_2` to `b_2`.

**Proof, including adjacent collisions.**  Choose arbitrary saturated paths

    P: a_1=x_p <. x_{p+1} <. ... <. x_q=b_1,
    Q: a_2=y_p <. y_{p+1} <. ... <. y_q=b_2.

The endpoints do not collide by hypothesis.  Since the poset is graded, a
common vertex of the two paths can occur only at the same rank.  Scan the
interior ranks from `p+1` upward.  If `x_j=y_j`, consider the rank-two
interval `[x_{j-1},x_{j+1}]`.  Corollary 2.2 gives a second middle element
`x'_j != x_j`; replace only `x_j` by `x'_j`.

The replacement is still a saturated path because

    x_{j-1} <. x'_j <. x_{j+1}.

It cannot collide with `Q` at rank `j`, since `Q` has exactly the one rank-`j`
vertex `y_j=x_j`, while `x'_j!=x_j`.  It cannot create a collision outside
rank `j`, because no other vertex of `P` changed.  This remains true when
collisions occur at adjacent ranks: after replacing rank `j`, a collision at
`j+1` is still present but its lower neighbour has merely changed; applying
the same argument to the new interval `[x'_j,x_{j+2}]` replaces only the
rank-`j+1` vertex and does not restore the rank-`j` collision.  Previously
repaired ranks and both endpoints are never touched.  After the scan, the two
paths are vertex-disjoint.  QED.

In particular, every two feasible brick-to-coatom demands are simultaneously
routable.  Thus failure of the full rank-one linkage cannot be a genuinely
two-path collision phenomenon.

## 4. Exact frozen-rank SDR lemma

Let `P^a=(p^a_p<....<.p^a_q)` for `a` in a finite index set `I` be saturated
paths with common endpoint ranks.  Fix an interior rank `j` and freeze every
path vertex outside rank `j`.  Define its available mutation cycle

    M_a(j) = {x in wide(A)_j : p^a_{j-1} <. x <. p^a_{j+1}}.

By Corollary 2.2 this is the full, nontrivial mutation orbit of the current
middle in the indicated rank-two interval.

**Lemma 4.1 (frozen-rank SDR).**  The paths can be simultaneously changed
only at rank `j` so that their rank-`j` vertices are pairwise distinct if and
only if the family `(M_a(j))_{a in I}` has a system of distinct
representatives.  Equivalently, for every `S subset I`,

    | union_{a in S} M_a(j) | >= |S|.                       (4.1)

**Proof.**  Replacing `p^a_j` by `x` preserves the path exactly when
`x in M_a(j)`.  The resulting paths are disjoint at rank `j` exactly when the
chosen representatives are distinct.  This is precisely the SDR problem,
and (4.1) is Hall's theorem.  No other ranks change.  QED.

There is a useful alternating-exchange formulation.  Suppose paths
`P^1,...,P^t` are already vertex-disjoint and a new path `P^0` is being
inserted.  At rank `j`, match each old path `a` to its current middle
`p^a_j`.  Draw an edge from a path-node `a` to every vertex in `M_a(j)`.
Starting at node `0`, an alternating path to an unoccupied middle gives the
usual reassignment and repairs the collision at rank `j`.

If no augmenting path exists, Hall gives a set `S` of path-nodes containing
`0`.  No set excluding `0` can be deficient, since the old current middles
already give it an SDR.  Moreover the `|S|-1` distinct current middles of
`S\{0}` lie in the neighbour union, so deficiency forces the sharp equality

    | union_{a in S} M_a(j) | = |S|-1.                      (4.2)

Consequently the union in (4.2) is exactly the set of current occupied
middles of `S\{0}`: every mutation alternative for every path in `S` is
occupied inside the same set.  Call this a **locked rank-two Hall set**.
Since every `M_a(j)` has at least two elements, a locked set has
`|S|>=3`.  This is the first possible genuinely multi-path obstruction.

## 5. Sweeping augmentation and a concrete thickness criterion

**Lemma 5.1 (bottom-up Hall sweep).**  Let `k` feasible source--target pairs
at ranks `p<q` have pairwise distinct sources and pairwise distinct targets.
Choose arbitrary individual saturated paths.  Process ranks
`j=p+1,...,q-1`.  At each rank form the sets `M_a(j)` using the current
neighbours and choose an SDR as in Lemma 4.1.  If the Hall condition holds at
every stage, the final `k` paths are pairwise vertex-disjoint.

**Proof.**  Initially the sources are distinct.  At stage `j`, an SDR makes
all rank-`j` vertices distinct.  Each replacement lies between its unchanged
rank-`j-1` and rank-`j+1` neighbours, so all paths remain saturated.  No rank
below `j` changes, while collisions at higher, not-yet-processed ranks are
allowed temporarily.  Induction finishes all interior ranks, and the targets
were distinct from the outset.  QED.

**Corollary 5.2 (`k`-thickness criterion).**  If every rank-two interval of
a finite graded poset has at least `k` middle elements, then any `k` distinct
feasible source--target pairs at equal endpoint ranks admit vertex-disjoint
saturated paths.

**Proof.**  At every sweep stage, each set `M_a(j)` has size at least `k`.
For any nonempty `S` of at most `k` paths,

    |union_{a in S} M_a(j)| >= k >= |S|,

so Hall always holds.  Apply Lemma 5.1.  QED.

For wide posets, Corollary 2.2 supplies universal `2`-thickness, recovering
Theorem 3.1.  It does not supply `k`-thickness for larger `k`: rank-two
intervals with only two middles occur, for example, in Boolean/semisimple
local intervals.  Thus mutation transitivity alone cannot yield the full
rank-one linkage by this criterion.

## 6. Exact frontier and limitation

The tau-exceptional/Bongartz machinery now gives the following complete local
picture.

- One path through a given brick is automatic: extend its atom-wide to a
  maximal chain, equivalently to a complete tau-exceptional sequence.
- Every interval's completion space is mutation-connected.
- Every pair of feasible demands can be uncrossed.
- For a frozen rank and frozen neighbours, arbitrary multi-path rerouting is
  exactly the SDR/Hall problem of Lemma 4.1; mutation reaches every candidate
  in each `M_a(j)`.
- A failed local augmenting search has the sharp certificate (4.2), a locked
  Hall set of size at least three.

The locked set is an obstruction to the **current frozen-neighbour repair**,
not a certificate that the global linkage is impossible.  Backtracking and
changing vertices at rank `j-1` or `j+1` changes the sets `M_a(j)` and may
unlock it.  Likewise, a different endpoint matching or different initial
paths may avoid the lock.  Therefore it would be an overclaim to identify a
locked set with a Menger cut or with failure of Peckness.

The remaining representation-theoretic theorem for this route is precisely
one of the following genuinely global statements:

1. prove that some choice of endpoint matching and sweep never creates a
   locked Hall set; or
2. prove a bounded backtracking/exchange theorem which unlocks every such set;
   or
3. convert a persistent locked dependency closure into a vertex cut and prove
   that its size is still at least the rank-one demand.

This is strictly beyond existence of individual tau-exceptional completions
and beyond pairwise mutation.  No direct 2-SMC/mirror endpoint is used here;
the universal no-mirror obstruction in
`2026-07-11-2320-codex-smc-mirror-order-obstruction.md` remains binding.

## Proposed ledger changes

- Proposed `proved/agent` theorem (with exact literature inputs audited
  above): for every tau-tilting finite `A`, maximal chains in every interval
  of `wide(A)` are connected by single-rank tau-exceptional mutations; every
  rank-two interval has a nontrivial transitive mutation cycle of middles and
  hence at least two middles.
- Proposed `proved/agent` collision theorem: any two distinct feasible
  equal-rank source--target pairs in `wide(A)` admit vertex-disjoint saturated
  paths.  In particular all two-demand subinstances of the rank-one linkage
  are solvable.
- Proposed `proved/agent` local routing package: frozen-rank SDR lemma,
  alternating exchange graph, locked Hall-set certificate (necessarily size
  at least three), bottom-up Hall sweep, and the `k`-thickness sufficient
  criterion.
- Frontier clarification: tau-exceptional completion/mutation solves
  individual paths and pairwise collisions but not the simultaneous linkage.
  The exact new obstruction is a dynamically persistent locked Hall set;
  proving it can always be unlocked is the next non-equivalent theorem for
  this route.
- No change to the MAIN CONJECTURE status and no ledger edit in this session.
