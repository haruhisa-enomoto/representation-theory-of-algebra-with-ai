Date: 2026-07-13 12:30 JST
Agent: claude
Type: proof

# THE SIX-PATH THEOREM: the exchange move defeats the realized K_{2,3} lock

Third note of this session (after `2026-07-13-0940-claude-k23-lock-realized.md`
and `2026-07-13-1050-claude-k23-forced-z-escape.md`).  Outcome: the six-path
insertion question of `2026-07-12-0048-...md` §5 is RESOLVED POSITIVELY,
although (by the 0940 note) the frozen-window sweep genuinely locks:

THEOREM 6P.  Let L be a finite graded lattice in which every rank-two
interval has at least two middles (true for wide(A), every tau-tilting
finite A, any field — note 2026-07-12-0022 Cor 2.2).  Let a_1..a_6 be
pairwise distinct elements of rank p, b_1..b_6 pairwise distinct of rank
q > p, with a_h <= b_h for all h.  Then there are six pairwise
vertex-disjoint saturated paths a_h -> b_h' for SOME permutation
(b_h') of the targets.  (As with all linkage applications, only the
source and target SETS matter; the frozen pairing is not preserved —
and by the 0940 realization it cannot be.)

Combined with the 0940 realization theorem, the pair of results is sharp
on both sides: the frozen-endpoint six-path statement is FALSE in wide(A)
(M_3 x M_3 = wide(k(A_2 u A_2)) locks), while the free-endpoint statement
is TRUE in every 2-thick graded lattice.  Since linkages only need the
free-endpoint form, the symmetric-linkage route survives at six paths.

Conventions as in the two prior notes.  For the K_{2,3} lock at rank j:
middles X, Y, A_1, A_2, A_3; windows e^X_i = [p_i, u^X_i] with middle set
exactly {X, A_i}, e^Y_i = [q_i, u^Y_i] with exactly {Y, A_i}; all six
lowers pairwise distinct; N(S) = {X, Y, A_1, A_2, A_3}.

## 1. LEMMA X (exchange augmentation; general form)

Setting: insertion sweep at rank j, paths 0 (new), 1..k (old, globally
disjoint); rank-(j-1) vertices of all paths pairwise distinct; frozen
windows E_h = M(l_h, u_h); the frozen alternating augmentation fails,
giving the Hungarian family S (0022 note (4.2)): 0 in S,
|N(S)| = |S| - 1, N(S) = union of the E_h = the set of current rank-j
vertices of the paths of S.

Let e != f in S share a middle w (|E_e cap E_f| = 1 by linearity) with
u_e != u_f, and suppose:
 (X1) there is z in M(l_e, u_f) with z != w, z not in N(S), and z not
      the rank-j vertex of any path outside S;
 (X2) no T subset S \ {e, f} is "tight at w": |N(T)| = |T| with
      w in N(T).
Then the insertion at rank j completes.

Proof.  [l_e, u_f] contains the chain l_e <. w <. u_f, so it is a
rank-two interval; 2-thickness guarantees |M(l_e, u_f)| >= 2, i.e. a
candidate z != w always EXISTS — (X1) only demands its availability.
Re-route: path e keeps its segment up to l_e, continues l_e <. z <. u_f,
and adopts f's old upper segment from u_f; path f keeps its lower
segment, continues l_f <. w <. u_e (w covers l_f since w in E_f, and
w <. u_e since w in E_e), and adopts e's old upper segment.  Assign the
remaining paths S \ {e, f} (including 0, unless 0 in {e,f}, which only
helps) by a perfect matching onto N(S) \ {w} inside their frozen
windows: sizes match (|S|-2 each), and Hall holds because a violating
T would satisfy |N(T) \ {w}| < |T| <= |N(T)|, forcing |N(T)| = |T| and
w in N(T), excluded by (X2); |N(T)| >= |T| for every proper T because
smaller deficient families are excluded by the five-path analysis
(<= 4 by the linear-Hall lemma, = 5 by the two-sided K_4-e exclusion,
both under the sweep's endpoint conditions).  At rank j the vertices in
use are now z, w, the matching image (contained in N(S) \ {w}), and the
outside paths' vertices — pairwise distinct by (X1).  Ranks < j are
untouched; at ranks > j the multiset of occupied vertices is unchanged
(e and f exchanged upper segments).  All k+1 paths now have distinct
vertices at every rank <= j, and the sweep proceeds.  QED.

## 2. K_{2,3} locks satisfy the hypotheses spontaneously

Let S be a six-window K_{2,3} lock (the forced shape of any size-6
deficient family, 0048 §5).  By Lemma D (note 0940) and the old paths'
disjointness at rank j+1, all six uppers are pairwise distinct, so EVERY
adjacent pair has u_e != u_f.  There are nine adjacent pairs (three
A-type sharing A_i, three X-type sharing X, three Y-type sharing Y).

(a) For every adjacent pair (e, f) sharing w:
        M(l_e, u_f) ∩ N(S) = {w},
    i.e. every 2-thickness candidate z automatically avoids the five
    occupied middles.  Proof for the A-type pair (e^X_1, e^Y_1), w = A_1
    (the others are symmetric): let c in M(p_1, u^Y_1), c a lock middle.
    c = X: X <= u^Y_1 is excluded by note 1050 (z3).  c = Y: Y >= p_1
    forces p_1 <= Y ∧ A_1 = q_1, contradicting p_1 != q_1 at equal rank.
    c = A_2: A_2 >= p_1 forces p_1 <= X ∧ A_2 = p_2, contradiction; A_3
    likewise.  Hence c = A_1 = w.  For the X-type pair (e^X_1, e^X_2),
    w = X: c = A_1 needs A_1 <= u^X_2, excluded by (z3); c = A_2 needs
    p_1 <= X ∧ A_2 = p_2, contradiction; c = A_3 both; c = Y needs
    p_1 <= Y, hence p_1 <= Y ∧ A_1 = q_1, contradiction.  QED (a).

(b) No tight-at-w sets.  A-type, w = A_i: none of the other four
    windows contains A_i in its (exact, thin) middle pair, so w never
    lies in N(T).  X-type, w = X, say (e,f) = (e^X_1, e^X_2): a tight T
    must contain e^X_3 (the only remaining window whose pair contains
    X); writing T = {e^X_3} ∪ {e^Y_m : m in M}, we get
    |N(T)| = 2 + [M nonempty] + |M \ {3}| and |T| = 1 + |M|, and
    equality is impossible for every M.  Y-type symmetric.  QED (b).

## 3. Proof of THEOREM 6P

Route five of the pairs by the five-path theorem (0048 Thm 4.1); insert
the sixth by the bottom-up sweep.  At a stuck rank j, the Hungarian
family S has |N(S)| = |S| - 1 and S contains the new path; sizes <= 5
are excluded (as cited in §1), so S is all six paths and is a K_{2,3}
lock by 0048 §5.  Since S exhausts the system there are NO outside
paths, and the current occupied set at rank j is exactly N(S); by §2(a)
any 2-thickness candidate z for any adjacent pair lies outside N(S),
hence is unoccupied: (X1) holds.  (X2) holds by §2(b).  Lemma X
completes the insertion at rank j; the sweep terminates by induction on
ranks, yielding six disjoint saturated paths connecting the source set
to the target set.  QED.

Remark 1 (sharpness of the method).  The realized lock (0940 Theorem R1,
verified frozen lock in M_3 x M_3) shows the permutation of targets in
6P is unavoidable: with the frozen pairing the statement is false.  This
is the first rank where the linkage route NEEDS non-local moves, exactly
as predicted by the naive-mirror/packet obstructions.

Remark 2 (seven paths and beyond).  For seven paths, stuck families have
size 6 (an outside path may now occupy candidate z's — but §2(a) plus
Lemma Z give at least six distinct candidates z_ij outside N(S), and one
outside path blocks at most one of them, so size-6 locks still escape)
or size 7.  Size-7 families: a window of size >= 3 in a linear,
Berge-triangle-free deficient family of 7 on 6 middles is impossible
(counting: a 3-set leaves three outside vertices; crossing pairs through
a common outside vertex at distinct 3-set points form Berge triangles,
capping the family at 6), so the middle graph is a triangle-free
bicyclic graph with 7 edges on 6 vertices: theta(1,3,3) or theta(2,2,3),
both containing 4-cycles.  Their (a)/(b)-style analysis is the exact
next step; the pattern (exchange within a square of the lock) is
expected to persist.  The C_4-free danger shapes start at r = 8
(theta(2,3,3)); a corpus census for them is running as
`experiments/wide-sperner/general_lock_shape_census.py`.

## 4. Corpus verification of the exchange calculus

`experiments/wide-sperner/k23_product_locality_test.py` (v2; data pair
`data/wide-sperner/k23_product_locality_v2.json`,
`results/wide-sperner/k23_product_locality_v2.md`) re-checked every
K_{2,3} lock in the complete n = 4, 5 corpus plus kA_5 and k(A_2 u A_2):
33,730 locks; the Lemma-X exchange (adjacent pair with distinct uppers +
z outside the five middles + Hall on the remaining four windows) is
feasible at ALL 33,730, including the unique non-tight (dT = 3) witness.
Tightness rk(X v Y) - j = 2 holds at 33,729/33,730; strict M_3 x M_3
product-locality holds at only 2,364 (Conjecture W(ii) of note 0940 §5.3
is refuted as a general law; the correct uniform facts are Lemma Z +
§2(a) above).

## 5. Route map after this session

For each i < n/2, the i-linkage (hence Peck, by 2348) now reduces to:
  (M)  Endpoint matching: a perfect matching in the comparability
       bipartite graph wide(A)_i vs wide(A)_{n-i}.  OPEN — new named
       sub-conjecture (Conjecture M).  Holds throughout the corpus
       (implied by the 837/837 SCDs); fails in the abstract 0034
       lattice, so it genuinely needs wide-structure; spot checks of
       Hall slack (kA_5, the dT=3 witness algebra, Psi(D4)) show
       perfect matchings with healthy up-degree margins.
  (E)  Insertion completes for every k up to w_i: proved for k <= 6
       (this note); open for k >= 7, where the residual questions are
       the finitely many lock shapes per size (Remark 2) and outside-
       path occupancy of exchange candidates.
The five-path theorem's pure-lattice ceiling is now passed: 6P still
needs only 2-thickness, but the frozen form is false, so any further
progress must (and now can) use the exchange calculus.

## Proposed ledger changes

- New row (proved/agent): THEOREM 6P — six feasible equal-rank demands
  with distinct sources and distinct targets admit vertex-disjoint
  saturated paths, in every finite graded 2-thick lattice, hence in
  wide(A) for every tau-tilting finite A over any field; free-endpoint
  form is essential (frozen form refuted by the realized lock, note
  0940).  Ingredients: Lemma X (exchange augmentation), K_{2,3}
  spontaneous-hypotheses lemma (§2).
- Evidence row (verified-computationally): Lemma-X exchange feasibility
  at all 33,730 corpus locks (v2 data pair).
- Frontier: (i) seven-path step via theta(1,3,3)/theta(2,2,3) analysis;
  (ii) Conjecture M (symmetric comparability matching) as the second
  pillar; (iii) C_4-free shape census (running) for the general-r
  landscape.
