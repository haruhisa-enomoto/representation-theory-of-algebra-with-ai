Date: 2026-07-13 09:40 JST
Agent: claude
Type: proof

# The K_{2,3} six-path insertion lock is REALIZED in wide(A); the five-path theorem is sharp

Resolves, negatively, the exact local frontier left by
`2026-07-12-0048-codex-two-sided-lock-and-five-path.md` §5 and recommended as
attack step 2 in `2026-07-12-0102-codex-ultra-campaign-handoff.md` §6
("prove either that it is impossible in representation-finite scope or that a
bounded adjacent-rank backtrack replaces it"): the impossibility branch is
CLOSED.  The K_{2,3} configuration occurs — non-degenerately, with all
endpoint-distinctness demanded by the insertion sweep — in wide(A) for
representation-finite algebras, including CONNECTED HEREDITARY ones, and it
is statistically pervasive in the n = 4, 5 corpus.  Consequently the
bottom-up insertion sweep (frozen-rank repairs, no backtracking) genuinely
locks at six paths inside wide categories, and Theorem 4.1 of the 0048 note
(five feasible demands always routable) is sharp both abstractly and in
representation-finite scope.

Conventions as in the ledger; thin window = rank-two interval with exactly
two middles; for a K_{2,3} configuration at rank j write {X,Y} and
{A_1,A_2,A_3} for the two sides of the bipartition of the five middles,
p_i = X ∧ A_i, q_i = Y ∧ A_i for the six window lower endpoints (rank j−1),
u^X_i = X ∨ A_i, u^Y_i = Y ∨ A_i for the six uppers (rank j+1).

## 1. Dichotomy lemma (uppers: all equal or all distinct)

LEMMA D. Let L be a finite graded lattice and let six thin windows form a
K_{2,3} on five distinct rank-j elements with six pairwise distinct lower
endpoints.  Put T = X ∨ Y.  Then exactly one of:
  (deg)  rk(T) = j+1, and ALL SIX upper endpoints equal T;
  (lock) rk(T) ≥ j+2, and the six upper endpoints are PAIRWISE DISTINCT.

Proof.  As in 0048 (5.2): distinct p_i ≠ p_j both covered-by... both ⋖ X give
X = p_i ∨ p_j; likewise Y = q_i ∨ q_j, A_i = p_i ∨ q_i; hence for i ≠ j
    A_i ∨ A_j = (p_i∨p_j) ∨ (q_i∨q_j) = X ∨ Y = T,
and every upper is ≤ T (u^X_i = X∨A_i with X,A_i ≤ T).  If rk(T) = j+1, each
upper has rank j+1 and is ≤ T, so equals T.  If rk(T) ≥ j+2: a coincidence
u^X_i = u^X_j (i≠j) forces that element ≥ X∨A_i∨A_j = X∨T = T, impossible at
rank j+1; a coincidence u^X_i = u^Y_k forces it ≥ X∨Y = T, impossible.  ∎

Since five of the six paths in an insertion lock are old, globally
vertex-disjoint paths, their five rank-(j+1) vertices are distinct; case
(deg) can never be a lock.  So the object to hunt is exactly case (lock);
Lemma D was machine-checked as a side invariant on every configuration found
below (33,689 lock-type + 48,000+ degenerate; zero exceptions).

Complement (distributive exclusion).  In a DISTRIBUTIVE lattice case (lock)
is impossible.  Proof: realize the interval [0̂, T] inside J(P); with
T = X ∪ Y = A_i ∪ A_j (i ≠ j, by Lemma D's identities), set
C_W := T \ W for W among the five middles.  |C_X| = |T| − |X| = rk gap of
[X, T] ≥ 2 in case (lock).  C_i := C_{A_i} are pairwise disjoint
(C_i ∩ C_j = T \ (A_i∪A_j) = ∅), and |C_X ∩ C_i| = |T \ (X∪A_i)| =
|C_X| − 1 ≥ 1 because rk(X∨A_i) = j+1.  Three pairwise disjoint sets each
missing at most one point of C_X give |C_X| ≥ 3(|C_X| − 1), i.e. |C_X| ≤ 1,
contradiction. ∎  (This is why Boolean/chain-product controls show only
degenerate configurations — verified: B_5 has exactly 10, all degenerate.)

## 2. THEOREM R1 (abstract realization; five-path sharpness)

Let L* = M_3 × M_3 (M_3 = the rank-2 lattice with three atoms), 25 elements,
Whitney (1,6,11,6,1).  Concretely, on the six symbols p_1,p_2,p_3,q_1,q_2,q_3:
elements are ∅; the six singletons; X = {p_*}, Y = {q_*}, A_i = {p_i,q_i},
z_ij = {p_i,q_j} (i≠j); u^X_i = X∪{q_i}, u^Y_i = Y∪{p_i}; T = everything;
ordered by inclusion.  Then:

  (a) L* is a graded lattice and every rank-two interval has ≥ 2 middles
      (the 2-thickness hypothesis of the five-path theorem);
  (b) L* contains exactly 6 non-degenerate K_{2,3} lock configurations
      (36 thin windows), e.g. X, Y with A_1, A_2, A_3;
  (c) the insertion sweep genuinely locks: old paths
      P_1–X–u^X_1, Q_1–A_1–u^Y_1, P_2–A_2–u^X_2, Q_2–Y–u^Y_2, P_3–A_3–u^X_3
      are pairwise vertex-disjoint saturated; the new demand Q_3 → u^Y_3
      through initial path Q_3–Y–u^Y_3 has frozen-rank window {Y, A_3} and
      NO alternating augmentation exists (deficient family = all six paths,
      five middles);
  (d) L* is strongly Sperner, and the locked demand system is escapable by
      endpoint RE-MATCHING: P_i–A_i–u^Y_i (i = 1,2,3) together with
      Q_1–z_{21}–u^X_1, Q_2–z_{32}–u^X_2, Q_3–z_{13}–u^X_3 is a full
      rank-1-to-rank-3 linkage.

Verification: (a),(b),(d) machine-verified exactly (element-by-element
lattice check, gradedness, 2-thickness, the census detector, exact d_k) by
`experiments/wide-sperner/k23_minimal_witnesses.py`
(data/wide-sperner/k23_minimal_witnesses_v1.json); (c) is the two-line Hall
computation above (the six windows are thin, so every mutation alternative
of every path in the family lies in the five occupied middles).

Consequence: the five-path insertion theorem (0048 Thm 4.1) is SHARP in its
own hypothesis class (finite graded 2-thick lattices) — no lattice-identity
argument à la triangle collapse can extend it to six paths.

## 3. THEOREM R2 (representation-finite realization)

  (a) wide(k(A_2 ⊔ A_2)) ≅ M_3 × M_3.  (wide(kA_2) = {0, Filt S_1,
      Filt S_2, Filt[1;2], mod} = M_3 — any two distinct bricks of kA_2
      generate mod kA_2 as a wide subcategory; and wide of a product algebra
      is the product of the wides, since a wide subcategory W of
      mod(A × B) satisfies W = (W ∩ mod A) × (W ∩ mod B), the blockwise
      kernels/images of the canonical idempotent (de)compositions staying in
      W.)  The applet-computed wide poset of the quiver 1→2, 3→4 was
      verified isomorphic to L* by exact backtracking isomorphism, with the
      6 locks found by the detector.  So the lock occurs for a hereditary
      representation-finite (disconnected) algebra over any field.

  (b) CONNECTED hereditary: wide(kA_5), linear quiver 1→2→3→4→5.  The wide
      W = Filt(S_1, S_2, S_4, S_5) is equivalent, as an abelian category,
      to mod k(A_2 ⊔ A_2) (the supports {1,2} and {4,5} are non-adjacent, so
      no Hom or Ext^1 between the blocks), and the lower interval [0, W] of
      wide(kA_5) is wide(W) ≅ M_3 × M_3.  Rank-two intervals and their
      middles are intrinsic to the interval, so all six windows stay thin in
      the ambient lattice and the lock persists verbatim.  Applet
      certification: |wide(kA_5)| = 132 = Cat(6) (hereditary sanity check),
      Whitney (1,15,50,50,15,1), and the detector finds 36 non-degenerate
      K_{2,3} locks (not only the parabolic ones predicted).  Strong Sperner
      itself is not in question here — NC(A_5) is literature-known Sperner —
      which makes the point exactly: THE LOCK IS NOT A PECK OBSTRUCTION,
      it is an obstruction to the frozen-rank insertion ALGORITHM.

## 4. Census: the lock is generic, and shard orders refuse it

`experiments/wide-sperner/k23_thin_window_lock_census.py` (owner applet for
all algebra data; poset-level search exact, no caps hit):

- String zoo, complete n = 4 (654) + n = 5 (183) corpus:
  n=4: 329/654 algebras contain non-degenerate locks (1,961 configurations);
  n=5: 181/183 (!) algebras contain them (31,727 configurations).
  Smallest witnesses: 29-wide posets (e.g. zoo idx 2041).
- Controls: Boolean B_5 and C_3^3: only degenerate configurations (§1).
- Coxeter shard orders Ψ(A3), Ψ(B3), Ψ(H3), Ψ(D4), Ψ(A4), Ψ(B4), Ψ(F4),
  Ψ(H4): ZERO lock configurations — none — although thin windows, thin
  squares with distinct lowers (H4: 6,228) and near-misses (H4: 22,464)
  abound.  Every found configuration poset-wide satisfied Lemma D.

The shard contrast is striking and is recorded as a new open question:
irreducible Coxeter shard orders appear to be K_{2,3}-lock-free (checked
through rank 4 and H4), while wide posets of generic rep-finite algebras at
n ≥ 4 are lock-riddled.  (A conceptual explanation would likely involve the
absence of M_3 × M_3-like "orthogonal product" intervals in irreducible Ψ(W);
note wide(Π_W) for REDUCIBLE W is a product, so reducible shard orders DO
contain locks — e.g. Ψ(A_1^2 × ...) trivially... more precisely
wide(k(A_2⊔A_2)) is itself Ψ-like only in the loose sense; the precise
irreducible question is what is open.)

## 5. Consequences for the campaign architecture

1. Handoff 0102 §6 step 2, branch "impossible in representation-finite
   scope": REFUTED.  Branch "bounded adjacent-rank backtrack": still open,
   but must cope with locks that are PERVASIVE (not exceptional) at n ≥ 5,
   and — by R2(b) — present even in hereditary NC lattices.
2. The lock is escapable in every certified instance by endpoint
   re-matching (§2(d) pattern: route the new demand through a z-element and
   cyclically shift old target assignments).  The correct remaining routing
   statement is therefore genuinely global: flow augmentation with endpoint
   re-matching (= the exact min-cut bound of 2348 §3), not any frozen-rank
   local exchange.  This closes the last "local mechanism" hope of the
   linkage route and re-anchors the campaign target on the min-cut
   formulation: for every rep-finite A, every i < n/2, every vertex cut in
   N_i(wide(A)) has size ≥ w_i.
3. Positive residue worth keeping: in M_3 × M_3 the escape used the six
   z_ij mixed elements — exactly the elements the SMC/κ combinatorics sees
   as the "third fibers" of `2026-07-12-0035` (Filter-Top Rigidity).  A
   quantitative version ("every locked family sits inside a product-like
   local sublattice whose mixed elements provide the augmenting paths")
   is a candidate for the global rerouting theorem, now with a precise
   local model to generalize from.

## 6. Artifacts

- experiments/wide-sperner/k23_thin_window_lock_census.py  (census + detector)
- data/wide-sperner/k23_thin_window_lock_census_v1.json,
  results/wide-sperner/k23_thin_window_lock_census_v1.md
- experiments/wide-sperner/k23_minimal_witnesses.py  (certified witnesses,
  incl. the exact L* ≅ wide(k(A_2⊔A_2)) isomorphism and the kA_5 run)
- data/wide-sperner/k23_minimal_witnesses_v1.json,
  results/wide-sperner/k23_minimal_witnesses_v1.md

## Proposed ledger changes

- New row (proved/agent + verified-computationally): "K_{2,3} insertion-lock
  realization: Lemma D (upper dichotomy), distributive exclusion, and
  Theorems R1/R2 — the six-path insertion lock occurs in wide(A) for
  rep-finite hereditary algebras (M_3×M_3 = wide(k(A_2⊔A_2)); lower
  intervals of wide(kA_5)); five-path theorem is sharp; census: 510/837
  n=4,5 zoo algebras carry locks, all shard orders through H4 carry none."
- Dead ends: add "frozen-rank six-path insertion (no backtracking) as a
  universal linkage mechanism: dead — locks are generic in rep-finite scope
  (this note).  Any continuation of the linkage route must be a global
  flow/cut argument or a re-matching exchange theorem."
- Frontier: replace the 'K_{2,3} exclusion' item by (i) the min-cut bound
  itself; (ii) the product-local rerouting theorem (§5.3); (iii) the new
  open contrast: are irreducible Coxeter shard orders lock-free, and why?
