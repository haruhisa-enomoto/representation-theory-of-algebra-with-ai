Date: 2026-07-11 23:48 JST
Agent: codex
Type: proof

# Symmetric-rank linkages characterize Peck posets

This is the sharper successor to
`2026-07-11-2341-codex-adjacent-matching-obstruction.md`.  That note's proofs
remain valid, especially the warning that one profile-exact adjacent path
cover is already an SCD.  The campaign consequence is improved here: one does
**not** need a common chain cover.  It is enough to find a separate disjoint
path packing for each pair of symmetric ranks.  A generic weighted cover
operator makes the separate certificates simultaneous.

## 1. Exact criterion

Let `P` be a finite graded rank-symmetric poset of height `n`, with rank sets
`P_i`.  For `0 <= i < n/2`, call an **i-linkage** a family of `|P_i|`
pairwise vertex-disjoint saturated paths in the cover DAG, each starting in
`P_i` and ending in `P_{n-i}`.  Since the two endpoint ranks have equal size,
an i-linkage uses every vertex of both endpoint ranks exactly once.

**THEOREM (symmetric-linkage criterion).**  A finite rank-symmetric graded
poset `P` is Peck if and only if it has an i-linkage for every
`0 <= i < n/2`.

The linkages for different `i` are completely independent.  In particular,
the criterion is strictly less compatible than SCD/profile-exact-chain
methods: paths chosen for one symmetric pair need not coexist with paths for
another pair.

### Checked literature input

R. P. Stanley, *Quotients of Peck Posets*, Order **1** (1984), 29--34,
states that `P` is Peck iff there are cover-supported linear maps
`phi_i: V_i -> V_{i+1}` whose composites

    phi_{n-i-1} ... phi_i : V_i -> V_{n-i}

are invertible for every `i<n/2`.  The exact statement and hypotheses are in
`references/derived/text/stanley-quotients-of-peck-posets.txt`, lines 33--63
(the paper attributes this criterion to its reference [13], Stanley 1980).
The vector spaces there are over `C`, which is all the argument below needs.

## 2. Generic determinant proof

Assign an algebraically independent variable `z_e` to every cover edge `e`
of `P`, and work over `R=C[z_e:e in E]`.  Define the generic order-raising
map

    U(x) = sum_{x <. y} z_{xy} y.

For `d=n-2i`, the `(y,x)` entry of `U^d: R P_i -> R P_{n-i}` is

    sum_{pi:x -> y} product_{e in pi} z_e,                    (2.1)

where the sum is over saturated paths.  Expand the determinant `D_i` of this
matrix.  The Lindstrom--Gessel--Viennot tail-switching involution cancels every
tuple of paths having a common vertex: at the first intersection, swap the
two tails, preserving the edge monomial and reversing the endpoint
permutation sign.  Thus

    D_i = sum_F sgn(F) product_{e in F} z_e,                  (2.2)

summed over vertex-disjoint i-linkages `F`.

There is no cancellation among the surviving terms.  With independent edge
variables, two terms could have the same monomial only if their unions use
the same edge set; a disjoint union of directed paths uniquely determines its
path components and endpoint permutation.  Consequently

    D_i is nonzero  <=>  an i-linkage exists.                 (2.3)

If every i-linkage exists, every `D_i` is a nonzero polynomial, hence their
finite product is nonzero in the integral domain `R`.  Because `C` is
infinite, there is a common specialization of all cover variables at which
every `D_i` is nonzero.  The specialized maps satisfy Stanley's criterion, so
`P` is Peck.

Conversely, if `P` is Peck, Stanley's criterion supplies one specialization
at which each determinant is nonzero.  Hence no `D_i` is the zero polynomial,
and (2.3) supplies every i-linkage.  This proves the theorem. ∎

Remarks on possible failure modes, all excluded here:

- The cover DAG is acyclic and strictly rank-increasing, so LGV tail swaps
  remain directed paths and cannot create a repeated vertex.
- Algebraic independence of individual cover variables is essential for the
  no-cancellation conclusion; constant/unit weights would not suffice.
- No single linkage family must work for two values of `i`.  Commonality is
  imposed only after passing to the determinant polynomials, by a generic
  coefficient specialization.
- The coefficient field for the operator is auxiliary combinatorial linear
  algebra.  It need not equal the ground field of an algebra whose wide poset
  is being studied.

## 3. Exact Hall/Menger obstruction

For fixed `i`, form the vertex-capacitated network `N_i(P)` on ranks
`i,...,n-i`:

- split every poset vertex `v` into `v_in -> v_out` of capacity 1;
- direct every cover edge upward, from `v_out` to `w_in`;
- connect a source to every `P_i` vertex and every `P_{n-i}` vertex to a sink,
  all with capacity 1.

Integral max-flow/Menger gives

    an i-linkage exists  <=>  maxflow N_i(P) = |P_i|          (3.1)

    <=> every P_i--P_{n-i} vertex cut has size >= |P_i|.

Combining (3.1) with §1 gives an exact flow characterization of Peckness for
rank-symmetric posets.  It is not NMP: demands are integral, paths may use all
intermediate ranks, and a different flow is allowed for each `i`.

For height 5, for example, the only nontrivial requirements are:

- one maximal chain (`i=0`, automatic in a bounded graded poset);
- a four-layer packing from all of `P_1` to all of `P_4` (`i=1`);
- a perfect matching between `P_2` and `P_3` (`i=2`).

The outer packing and middle perfect matching need not be compatible.  This is
exactly the flexibility absent from an SCD search.

The `(1,3,4,3,1)` lattice in the preceding note fails already at `i=1`:
the two sources `b,c` can reach only the single terminal `w` in rank 3, so no
three-path `P_1`--`P_3` linkage exists.  This is the precise Menger obstruction
behind its 2-Sperner failure.

## 4. P1-localized linkage escape theorem

Suppose now that `P` is partitioned into induced Boolean fibers
`F_C ~= B_{m_C}` spanning ranks `r_C,...,r_C+m_C`, as in P1 for `wide(A)`:

    r_C=rk(C),  m_C=n-|supp C|,
    center(F_C)=n/2+delta(C).

Fix `i<n/2` and put

    s_C(i) = binom(m_C, i-r_C),
    t_C(i) = binom(m_C, n-i-r_C),                           (4.1)

again using zero outside the binomial range.  These are the numbers of
source- and target-rank vertices in the fiber.  Rank symmetry gives

    sum_C s_C(i) = |P_i| = |P_{n-i}| = sum_C t_C(i).

A fixed SCD of each Boolean fiber contains a vertex-disjoint saturated path
family joining the smaller of its two slices into the larger.  Indeed, for
two Boolean levels `d<e`, if `binom(m,d)<=binom(m,e)` then `d+e<=m`, so every
SCD chain meeting level `d` also meets level `e`; the reverse inequality is
dual.  Taking these subchains in all fibers gives a partial integral flow
`f_i^0` of value

    q_i^0 = sum_C min(s_C(i),t_C(i)).                         (4.2)

Its unmatched-source and unmatched-target totals are equal:

    D_i = sum_C (s_C-t_C)_+
        = sum_C (t_C-s_C)_+
        = (1/2) sum_C |s_C-t_C|.                             (4.3)

Source surplus occurs exactly in fibers centered below the global middle
(`delta(C)<0`), and target surplus exactly in fibers centered above it
(`delta(C)>0`); centered fibers have equal slices.  When both slices are
nonempty this follows algebraically from

    (i-r_C)+(n-i-r_C)-m_C
      = |supp C|-2 rk(C) = -2 delta(C),

and the same conclusion at an absent boundary slice is immediate from the
fiber interval's position.

Let `R_i(f_i^0)` be the ordinary residual network of the vertex-split flow
network after installing `f_i^0`.

**P1 linkage-escape theorem.**  An i-linkage exists iff the residual network
can augment `f_i^0` by `D_i` units, equivalently iff its maximum additional
flow equals (4.3).

**Proof.**  The Boolean SCD argument proves that `f_i^0` exists.  A full
i-linkage is exactly an integral flow of value `|P_i|=q_i^0+D_i`.  The
standard residual-flow theorem says that such a flow exists iff the residual
network admits additional flow `D_i`. ∎

This is the symmetric-rank analogue of the adjacent-seam escape theorem in
the preceding note.  It identifies the precise remaining transport:
surplus lower-rank endpoints in negative-deviation fibers must be rerouted to
surplus upper-rank endpoints in positive-deviation fibers.  Residual paths may
reverse pieces of the initial Boolean flow and pass through any number of
third fibers.  Thus it neither assumes nor needs direct routing between a core
and one chosen P2/SMC mirror--exactly the flexibility demanded by the observed
failure of direct two-fiber routing.

Combining §§1 and 4:

> `wide(A)` is Peck iff, for every `i<n/2`, the P1 residual network routes all
> `D_i` units in (4.3).

This last equivalence is target-strength, so it is an exact obstruction, not
a completed reduction: proving those residual flows for all representation-
finite `A` remains the independent theorem needed.

## 5. Wide-category handles and stress tests

At `i=1`, every linkage must first cross ranks 1--2.  The simple-partner
partial-SDR theorem of the preceding note gives collision-free T1 first edges
for every non-full brick; only full/T1-stuck bricks require immediate
transverse escape.  This localizes the first-layer part of `N_1`, although
downstream vertex cuts can still obstruct the full symmetric linkage.

The criterion survives the campaign's first-contact tests:

- `Psi(D4)` has a verified SBD (ledger row 4), hence an SCD and therefore all
  symmetric linkages, while still failing NMP.
- The three target-class NMP killers have exact symmetric/unimodal Whitney
  vectors and verified strong-Sperner saturation in
  `2026-07-11-2318-codex-n45-exact-sperner-census.md`; by the checked Stanley
  criterion they necessarily satisfy all symmetric linkages.  A direct
  path-packing census is preferable as independent structural evidence and is
  being handled separately by the campaign coordinator.

The useful next theorem is therefore not “ordinary adjacent matchings always
exist.”  It is the **symmetric-linkage theorem for wide categories**:

> for every representation-finite `A` and every `i<n/2`, every vertex cut in
> `N_i(wide(A))` has size at least `w_i`;

or, in P1 form, every residual deficit (4.3) can be routed through transverse
T1/T2 wide containments.  Any proposed categorical proof can now be audited
against an explicit min-cut obstruction rather than against an SCD-sized
compatibility demand.

## Proposed ledger changes

- Proposed new proved/agent theorem (using the exact checked Stanley
  criterion): a finite rank-symmetric graded poset is Peck iff it has a full
  vertex-disjoint saturated path linkage between every pair of symmetric
  ranks.  Evidence/proof: this note §§1--3 (generic cover variables + LGV +
  common infinite-field specialization).
- Proposed new proved/agent theorem: P1 linkage-escape theorem, with exact
  deficit `D_i=(1/2) sum_C |s_C(i)-t_C(i)|` and residual max-flow criterion;
  source surplus is precisely negative-deviation fibers, target surplus
  positive-deviation fibers.
- Proposed frontier replacement for this route: prove the symmetric-linkage
  min-cut bound for `wide(A)` in representation-finite scope.  Direct
  two-mirror-fiber routing is not required; third-fiber residual paths are
  intrinsic to the correct statement.
- No change to the MAIN CONJECTURE status: the final residual-flow statement
  is equivalent to the target and still needs an independent categorical
  proof.
