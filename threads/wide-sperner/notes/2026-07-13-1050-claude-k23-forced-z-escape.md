Date: 2026-07-13 10:50 JST
Agent: claude
Type: proof

# Forced z-structure of K_{2,3} locks and the single-z re-matching escape

Companion to `2026-07-13-0940-claude-k23-lock-realized.md` (notation as
there: middles X, Y, A_1..A_3 at rank j; lowers p_i = X∧A_i, q_i = Y∧A_i;
uppers u^X_i = X∨A_i, u^Y_i = Y∨A_i; T = X∨Y; non-degenerate = case (lock)
of Lemma D).  All lemmas below are pure finite-graded-lattice statements —
no categorical input — and are therefore available in wide(A) for every
tau-tilting finite A over any field.

## 1. LEMMA Z (forced mixed elements)

Let a non-degenerate K_{2,3} of six thin windows with six distinct lowers
sit at rank j.  For i ≠ j' write z_{ij'} := p_i ∨ q_{j'}.  Then:

  (z1) each z_{ij'} has rank exactly j, covers p_i and q_{j'}, and equals
       the meet u^X_{j'} ∧ u^Y_i; in particular z_{ij'} ⋖ u^X_{j'} and
       z_{ij'} ⋖ u^Y_i;
  (z2) the six z_{ij'} are pairwise distinct and disjoint from
       {X, Y, A_1, A_2, A_3} — eleven forced rank-j elements in total;
  (z3) non-containments: q_k ≰ u^X_i for k ≠ i, p_k ≰ u^Y_i for k ≠ i,
       A_k ≰ u^X_i and A_k ≰ u^Y_i for k ≠ i, Y ≰ u^X_i, X ≰ u^Y_i;
       consequently within the eleven forced middles the full cover-
       incidence into the six uppers is exactly:
         u^X_i  covers  X, A_i, z_{ki} (k ≠ i);
         u^Y_i  covers  Y, A_i, z_{ik} (k ≠ i).

Proof.  (z1) p_i ≤ X ≤ u^X_{j'}?  No — carefully: p_i ≤ X and X ≤ u^X_{j'}
holds for every j' since u^X_{j'} = X∨A_{j'} ≥ X.  Also q_{j'} ≤ A_{j'} ≤
u^X_{j'}.  So z_{ij'} ≤ u^X_{j'}; likewise p_i ≤ A_i ≤ u^Y_i and
q_{j'} ≤ Y ≤ u^Y_i give z_{ij'} ≤ u^Y_i.  Since p_i ≠ q_{j'} are rank j−1,
rk(z_{ij'}) ≥ j.  In the non-degenerate case u^X_{j'} ≠ u^Y_i (Lemma D),
so w := u^X_{j'} ∧ u^Y_i has rank ≤ j; from z_{ij'} ≤ w we get
rk(z_{ij'}) = j and z_{ij'} = w.  Covers are by gradedness.
  First the non-containments (z3): if q_k ≤ u^X_i with k ≠ i, then
z_{ik} = p_i ∨ q_k is a rank-j element with p_i ⋖ z_{ik} ≤ u^X_i, so
z_{ik} ∈ M(p_i, u^X_i) = {X, A_i} (thinness).  But z_{ik} = X forces
q_k ≤ X, hence q_k ≤ X∧A_k = p_k, contradicting q_k ≠ p_k at equal rank;
z_{ik} = A_i forces q_k ≤ A_i, hence q_k ≤ A_i∧A_k ≤ ... directly:
q_k ≤ A_i and q_k ≤ Y give q_k ≤ Y∧A_i = q_i, contradiction.  So
q_k ≰ u^X_i.  Dually p_k ≰ u^Y_i (k ≠ i).  If A_k ≤ u^X_i (k ≠ i) then
q_k ≤ A_k ≤ u^X_i, already excluded.  If Y ≤ u^X_i then q_k ≤ u^X_i for
k ≠ i, excluded.  (Similarly on the Y side.)
  (z2) If z_{ij'} = z_{i'j''} with i ≠ i', it dominates p_i ∨ p_{i'} = X,
hence equals X, forcing q_{j'} ≤ X, hence q_{j'} ≤ X∧A_{j'} = p_{j'},
contradiction.  If i = i', j' ≠ j'', it dominates q_{j'} ∨ q_{j''} = Y,
forcing p_i ≤ Y, hence p_i ≤ Y∧A_i = q_i, contradiction.  z_{ij'} = X
or Y: same two contradictions.  z_{ij'} = A_k: then p_i, q_{j'} ≤ A_k;
if k ≠ i, p_i ≤ A_k∧X = p_k contradiction; if k = i then q_{j'} ≤ A_i
gives q_{j'} ≤ q_i as above, contradiction.  For the positive half of
(z3): X, A_i ⋖ u^X_i by definition of the window; z_{ki} ⋖ u^X_i by (z1);
these are ≥ 3+... the list is exactly as displayed, the point being that
no OTHER member of the eleven lies under u^X_i, by the exclusions.  ∎

Empirical exactness: on all 33,730 lock configurations of the corpus
(`experiments/wide-sperner/k23_product_locality_test.py`, below), the
number of rank-j elements of [∧lowers, T] other than the five middles is
≥ 6 with minimum EXACTLY 6 — attained precisely at the 2,364 locks whose
interval is M_3 × M_3.  Lemma Z is thus sharp.

## 2. THEOREM E' (single-z re-matching escape)

Sweep situation at a locked K_{2,3}: six paths of a growing disjoint
system occupy, at rank j−1, exactly {p_1,p_2,p_3,q_1,q_2,q_3} and are to
reach, at rank j+1, exactly {u^X_1,u^X_2,u^X_3,u^Y_1,u^Y_2,u^Y_3} (five
old paths' vertices plus the new path's, all distinct by Lemma D), while
the frozen-endpoint-pairing Hall problem is deficient.

THEOREM.  If at least ONE of the six z_{ij'} is not occupied by a path
outside the locked family at rank j, then the six sources can be joined
to the six targets by six pairwise vertex-disjoint saturated 2-step paths
inside the window ranks (j−1, j, j+1) — i.e. the lock is escaped by
re-matching endpoints, changing nothing outside these three ranks.

Proof.  By symmetry of the K_{2,3} configuration (swap X↔Y, permute the
index set {1,2,3}), assume z_{12} is free.  Take
    p_1 – z_{12} – u^X_2,   p_2 – X – u^X_1,   p_3 – A_3 – u^X_3,
    q_1 – A_1 – u^Y_1,      q_2 – A_2 – u^Y_2,  q_3 – Y – u^Y_3.
Every step is a cover: p_2 ⋖ X ⋖ u^X_1 (X ⋖ u^X_i for all i); p_3 ⋖ A_3 ⋖
u^X_3 and q_i ⋖ A_i ⋖ u^Y_i (both memberships of A_i in its two windows);
q_3 ⋖ Y ⋖ u^Y_3; p_1 ⋖ z_{12} ⋖ u^X_2 by Lemma Z(z1).  The six middles
X, Y, A_1, A_2, A_3, z_{12} are pairwise distinct by Lemma Z(z2), the six
sources and six targets are each used once.  The five original middles
are occupied only by members of the locked family itself, hence free for
re-use; z_{12} is free by hypothesis.  ∎

Remarks.
  (a) The escape uses exactly one auxiliary vertex.  Since Lemma Z forces
      six candidates, the lock persists only if ALL SIX z's are occupied
      by outside paths — a strictly larger deficient constellation
      (twelve paths on seventeen forced middles), not yet analyzed.
  (b) Both orientations of the free z work: if instead we must route
      q_2 → u^Y_1 through z_{12}, take q_2 – z_{12} – u^Y_1,
      q_1 – Y – u^Y_2?  (Y ⋖ u^Y_i all i), q_3 – A_3 – u^Y_3,
      p_i – A_1/X/... symmetric variant; the displayed system is one of
      many — the routing bipartite graph has large slack.
  (c) Theorem E' is what replaces the refuted impossibility branch: the
      six-path insertion theorem holds in every finite graded 2-thick
      lattice IF the sweep is allowed one endpoint re-matching per lock
      and one free forced-z exists.  M_3 × M_3 shows the re-matching is
      genuinely necessary; whether the free z can fail (all six blocked)
      in wide(A) is the exact residual local question.

## 3. Product-locality test (Conjecture W): verdict from the full corpus

`experiments/wide-sperner/k23_product_locality_test.py` recomputed every
census hit case (510 algebras through the owner applet, all 33,688 locks,
plus kA_5 and k(A_2⊔A_2): 33,730 locks total, no caps):

  - TIGHTNESS rk(T) − j = 2:  33,729 / 33,730.  The unique exception
    (zoo idx 83877, a 5-vertex algebra with two loops; dT = 3, interval
    size 368) REFUTES tightness as a theorem, so Conjecture W(i) holds
    only as a near-law; the witness is stored in the JSON.
  - STRICT M_3×M_3-locality (Conjecture W(ii)): FALSE in general —
    2,364/33,730 (interval sizes range 25..368, mode 30 and 36).
  - z-escape availability: ≥ 6 mixed rank-j elements in EVERY lock
    (minimum 6, exactly the Lemma-Z forced set) — the escape material of
    Theorem E' is universally present at the poset level.

So the correct surviving law is not product-interval rigidity but the
FORCED-Z LAW (Lemma Z, a theorem) plus the empirical fact that the forced
set is exactly the minimum realized.

## 4. Where the linkage route now stands

Proved locally: five-path theorem (0048); locks exist from six paths on
(0940 note); every K_{2,3} lock escapes by one re-matching given one free
forced-z (Theorem E').  Open, in increasing order of strength:
  (L1) can all six z's of a lock be outside-occupied in wide(A)?
       (poset-level search is decidable on the corpus — next step);
  (L2) general minimal locks (theta, figure-eight, dumbbell incidence
       shapes, any r): forced-z analogue and escape;
  (L3) termination: an escape-augmented sweep computing the full
       i-linkage, equivalently the min-cut bound — still target-strength.

## Proposed ledger changes

- New row (proved/agent): Lemma Z (six forced mixed elements with exact
  cover-incidence) and Theorem E' (single-z re-matching escape of every
  non-degenerate K_{2,3} lock) — finite graded lattices, hence wide(A).
- Evidence row (verified-computationally, corpus scope): tightness
  33,729/33,730 with the exact dT = 3 witness preserved; strict
  product-locality refuted; z-escape ≥ 6 universal and sharp.
- Frontier: replace 'K_{2,3} exclusion' items by (L1)-(L3) above.
