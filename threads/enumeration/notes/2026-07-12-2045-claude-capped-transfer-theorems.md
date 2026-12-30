Date: 2026-07-12 20:45 JST
Agent: claude
Type: proof

# Capped realizability and transfer-matrix laws for Nakayama pretorsion counts

Companion to the computation note `2026-07-12-2030` (tables, engine,
scopes). Everything pretorsion-flavoured is conditional on
pretorsion-partner row 1 (Theorem A), as is the entire linear-A theory it
extends. NOTE3 := pretorsion-partner note `2026-07-11-1810` (Theorem T1
and its §7 proof); N1850/N1920 := the pair-criterion/Genocchi notes of
2026-07-11.

Throughout: A_{n,l} = k(1→2→⋯→n)/rad^l, 2 ≤ l; indecomposables are the
intervals I_l = {M[a,b] : b−a+1 ≤ l}; T ∈ L_Q(A_{n,l}) ↔ row-prefix
vector β with β_a ∈ {a−1} ∪ [a, min(n, a+l−1)] (Lemma 0 below); F ∈ L_S
↔ column vector α with α_d ∈ [lo(d), d+1], lo(d) := max(1, d−l+1).
Capped combinatorics:

    E_d = {a ∈ [lo(d), d] : β_a ≥ d}           (socle column of T at d),
    s_d = min{a ≥ lo(d) : β_a = d−1}            (∞ if none),
    Z0(T) = add{ M[a,d] ∈ T : s_d < a }         (columns {a ∈ E_d : a > s_d}).

Note E_d needs no explicit cap: β_a ≥ d forces a ≥ d−l+1 by the lifespan
bound β_a ≤ a+l−1. The cap in s_d is REAL and is the whole story: a row
with β_{a'} = d−1 and a' = d−l exactly (a full-lifespan row, "dying of
old age") is invisible to s_d because the would-be witness interval
M[a', d] has length l+1 and does not exist in A_{n,l}.

## 0. |L_Q| product laws (unconditional)

LEMMA 0. (i) L_Q(A_{n,l}) = { add{M[a,b] : b ≤ β_a} } over capped row
vectors β, so |L_Q(A_{n,l})| = ∏_{a=1}^n (min(n−a+1, l) + 1); dually for
L_S. (ii) For the cyclic Nakayama Λ(n,k) = kQ~_n/rad^k (k ≤ n):
L_Q(Λ(n,k)) = { add{M(a,j) : j ≤ β_a} } over β ∈ {0,…,k}^n, so
|L_Q(Λ(n,k))| = (k+1)^n; dually for L_S.

Proof. (i) mod A_{n,l} is the full subcategory add I_l ⊆ mod kA_n,
closed under submodules, quotients and finite sums; NOTE3 §7 Lemmas
1.1–1.5 restrict verbatim (all modules occurring are subquotients of
existing intervals). (ii) Every indecomposable is a uniserial arc
M(a,j); its quotients are the arcs M(a,j'), j' ≤ j (same top). If
⊕M_i ↠ N with N = M(a,j), some component M_i → N is onto: the images
are submodules of the uniserial N, i.e. a chain, and their sum is N;
the top of N is then hit by one component, and a submodule of a
uniserial module containing its top is the whole module. Hence
quotient-closed = per-top prefix sets, independent across the n tops. ∎

(Verified: the engine's |L_Q| equals these products at every grid point,
computation note §3.)

## 1. Theorem N1 (capped realizability, box and pair criterion)

THEOREM N1. For additive summand-closed Z ⊆ T ∈ L_Q(A_{n,l}):

  (T, F_Z) is a pretorsion theory with T ∩ F_Z = Z
      ⟺  Z is column-closed in T and Z ⊇ Z0(T),

with F_Z = {Y : t_T(Y) ∈ Z}. The minimal partner is φ(T) = F_{Z0(T)},
with column vector α_d = p_d + 1, p_d = max{e ∈ E_d : e < z_d} (0 if
none, z_d = min Z0-column). The partner lattice of T is the product of
chains with |P_T| = ∏_d (1 + c_d), c_d = #{a ∈ E_d : a ≤ s_d}, and

  (SUM)   #PT(A_{n,l}) = Σ_β ∏_{d=1}^n (1 + c_d(β)).

  (PAIR)  (T_β, F_α) is pretorsion ⟺ for every d: α_d = lo(d), or
          e := α_d − 1 satisfies β_e ≥ d and no a' ∈ [lo(d), e) has
          β_{a'} = d−1.

STATUS: proved/agent (this note; conditional on pretorsion row 1), by
the adaptation of NOTE3 §7 below. Machine verification (recorded,
`experiments/enumeration/nakayama_capped_box_check.py` + paired
data/results): the full realizability equivalence tested against the
honest engine for EVERY (T, Z) with Z ⊆ T summand-closed — 1,500,240
pairs over (n,l) ∈ {(3,2),(4,2),(4,3),(5,2),(5,3),(5,4),(6,2),(6,3)} —
plus the α-formula and the box count for every T: zero failures.
(SUM) additionally reproduces the brute #PT at all 13 stored points
including (7,2), (7,3).

PROOF (adaptation of NOTE3 §7). mod A_{n,l} = add I_l is a full
subcategory of mod kA_n closed under subquotients and sums. Wherever a
§7 argument manipulates only subquotients of already-present intervals,
it restricts verbatim; the only steps requiring inspection are those
that CONSTRUCT a witness interval from indices. Checklist:

- §7 Lemmas 1.1–1.8, Lemma A, Lemma B: verbatim. (Lemma B's (⇒) witness
  M[a',d] is a submodule of M[a,d] ∈ T; traces/rejects only involve
  maps between existing intervals, so Lemma 1.6/1.7 hold with the capped
  E_d.)
- §7 Prop 4.1–4.4 (reduction of the criterion at X = M[c,d] ∈ I_l to
  condition (♦): no e' ∈ [c, e) with β_{e'} ≥ b₂): every module in the
  §3 analysis — t = M[e,d] ⊆ X, its quotients M[e,b], the rejects
  M[b+1,d], X/r = M[c,b₁], the traces M[m_b, b] — is a subquotient of X
  or t, hence exists. Verbatim with capped E_b.
- §7 Theorem 5.2, direction (∗) ⟹ criteria. Let X = M[c,d] ∈ I_l with
  X ∉ F, e = min(E_d ∩ [c,d]), b₂ as in §7, and suppose (♦) fails: some
  e' ∈ [c, e) has β_{e'} ≥ b₂. Then:
  (1) e' ∉ E_d (else it beats e), so b := β_{e'} ≤ d−1. Note e' ≥ c ≥
      lo(d) = d−l+1 since X exists — e' is automatically inside the
      capped window at d.
  (2) (∗) at column d for a = e < z_d gives e ≤ s_d. If β_{e'} = d−1
      then, since e' ≥ lo(d), e' competes in the capped minimum s_d,
      forcing s_d ≤ e' < e — contradiction. So b ≤ d−2.
  (3) b ≥ b₂ ≥ e−1, so b+1 ∈ [e, d−1]. KEY WINDOW FACTS:
      (3a) M[e, b+1] exists and e ∈ E_{b+1}: β_e ≥ d > b+1, and the
           lifespan bound for row e' (β_{e'} = b ≤ e'+l−1) gives
           e ≥ e'+1 ≥ b−l+2 = lo(b+1)+... precisely e ≥ (b+1)−l+1, so
           e lies in the capped window at column b+1.
      (3b) e' is a CAPPED stopper for column b+1: we must rule out that
           e' "dies of old age", i.e. e' < (b+1)−l+1. But e' ≥ c ≥
           d−l+1 > b−l+1 (using b ≤ d−2 from (2)), i.e. e' ≥ b−l+2 =
           lo(b+1) when b+1 ≥ l+1 (and trivially e' ≥ 1 = lo(b+1)
           otherwise). Hence s_{b+1} ≤ e' < e in the CAPPED definition.
  (4) (∗) at column b+1 for a = e > s_{b+1} gives e ≥ z_{b+1}, so b+1
      competes in b₂'s maximum: b₂ ≥ b+1 > b ≥ b₂ — contradiction.
  So (♦) holds and Prop 4.4 closes this direction.
- §7 Theorem 5.2, direction criteria ⟹ (∗). If a ∈ E_d, a > s := s_d
  (finite), a < z_d: the witness X = M[s, d] EXISTS in A_{n,l} — this is
  exactly what the capped definition of s_d guarantees (s ≥ lo(d), so
  the interval has length ≤ l). The rest is verbatim: e = min(E_d ∩
  (s, d]) = ẑ_d ≤ a < z_d so X ∉ F; e' := s has β_s = d−1 ≥ b₂ (b₂ ≤
  d−1 always, as z_d > e rules b = d out), so (♦) fails and a criterion
  fails at X.
- Lemma 5.1, the α-formula, box structure, and the derivations of
  (SUM)/(PAIR) from the box (as in N1850 §1, §4): verbatim with capped
  E_d, s_d and the capped coordinate ranges. ∎

REMARK (the mechanism). The single difference from the hereditary
criterion is the cap in s_d: a row ending at d−1 blocks partner choices
at column d only if it could have reached d, i.e. only PREMATURE deaths
obstruct; full-lifespan deaths are invisible. This is why the naive
criterion undercounts (69 vs 91 already at (3,2)).

## 2. Theorem N2 (linear transfer) and Theorem N3 (torsion transfer)

Scan formulation (generalizing N1920 Step 1). Scanning d = 1..n, a
capped β is equivalent to free per-step choices: at step d, every alive
row of age l dies (forced, of old age), every alive row of age < l may
die (premature), and the newborn row d is alive or born dead. The state
after step d is the set of ages (distinct, in {1..l}) of alive rows:
2^l states.

RANK LEMMA (capped). The factor 1 + c_d of (SUM) depends only on the
transition: c_d = #{alive rows strictly older than the oldest premature
death at step d}; if the only stopper is the newborn (born dead),
c_d = #E_d; if there is no stopper, c_d = #E_d.
(Proof: c_d = #{a ∈ E_d : a ≤ s_d}; alive rows have distinct birth
indices; s_d is the birth index of the oldest premature death, and
"index < s_d" = "strictly older"; the newborn-dead stopper has the
largest index d, so all alive rows count; s_d = ∞ counts all of E_d.)

THEOREM N2. Let M_l be the resulting 2^l × 2^l transfer matrix (weights
= summed factors). Then #PT(A_{n,l}) = (row sum of M_l^n applied to the
initial state ∅). Consequently the sequence n ↦ #PT(A_{n,l}) satisfies
the linear recurrence of the nonzero factor p_l of charpoly(M_l) for
all n > deg x-part; computed exactly (recorded experiment
`experiments/enumeration/nakayama_transfer_dp.py`, sympy over ℚ):

  l=2: p_2 = x² − 5x − 2          (order 2; a(n) = 5a(n−1) + 2a(n−2))
  l=3: p_3 = x⁴ − 7x³ − 8x² − 16x − 4
  l=4: p_4 = x⁸ − 9x⁷ − 20x⁶ − 78x⁵ − 276x⁴ − 204x³ + 8x² + 88x + 16
  l=5: p_5 = x¹⁶ − 11x¹⁵ − 40x¹⁴ − 228x¹³ − 1680x¹² − 8580x¹¹
             − 14080x¹⁰ − 10960x⁹ + 13280x⁸ + 27808x⁷ + 26848x⁶
             + 50416x⁵ + 28864x⁴ + 2368x³ + 128x² + 1792x + 256

with charpoly(M_l) = x^{2^l − 2^{l−1}} · p_l, deg p_l = 2^{l−1}, and the
minimal recurrences verified to hold from n = 1 on 40 exact terms.
Patterns: deg p_l = 2^{l−1}; [x^{deg−1}]-coefficient = −(2l+1); constant
= ±2^{2^{l−2}}. STATUS: proved/agent conditional on N1 (the DP is an
exact evaluation of (SUM); Cayley–Hamilton gives the recurrence);
sequences: 3, 17, 91, 489, 2627, 14113, 75819, 407321, 2188243, … (l=2);
first 12 terms per l in the recorded results file.

THEOREM N3 (torsion). #tors(A_{n,l}) = #{T : Z0(T) = 0} (capped N1 makes
Z_min = Z0, and Z = 0 partners exist iff Z0 = 0). Per column this is the
0/1 factor "every alive row is strictly older than the oldest premature
stopper", giving a 0/1-weighted transfer M_l^tors on the same states.
Exact minimal recurrences (same experiment):

  l=2: a(n) = 2a(n−1) + a(n−2)                       (PELL: 2,5,12,29,70,…)
  l=3: a(n) = 2a(n−1) + a(n−2) + 2a(n−3)             (OEIS A077938)
  l=4: a(n) = 2a(n−1) + a(n−2) + 2a(n−3) + 5a(n−4)   (not in OEIS)
  l=5: a(n) = 2a(n−1) + a(n−2) + 2a(n−3) + 5a(n−4) + 14a(n−5)

CONJECTURE C1 (Catalan transfer law). For every l ≥ 2 the torsion
sequence satisfies a(n) = 2a(n−1) + Σ_{j=2}^{l} C_{j−1} a(n−j) with
Catalan numbers C_m — i.e. generating function with denominator
1 − 2x − Σ_{j=2}^l C_{j−1} x^j. Proved for l ≤ 5 (exact minimal
polynomials above); the l → ∞ limit recovers the Catalan generating
function, consistent with #tors(A_{n,l}) = C_{n+1} for l ≥ n.
LITERATURE CAUTION: torsion classes of Nakayama algebras are a studied
object; a source check is required before any novelty claim for the
torsion column (the PT/im φ/L_I columns concern pretorsion theory,
2024–25, and are safe from classical overlap but still need the check
against CFY-adjacent papers).

## 3. Conjecture C2 (cyclic trace law) and verified instances

CONJECTURE C2. For cyclic Nakayama Λ(n,k), 2 ≤ k ≤ n:
#PT(Λ(n,k)) = tr(M_k^n) and #tors(Λ(n,k)) = tr((M_k^tors)^n).

Verified instances (engine brute force vs exact traces; recorded in the
transfer-DP experiment):

  k=2: PT 29, 155, 833, 4475, 24041 = tr(M_2^n), n = 2..6  (5/5)
       tors 6, 14, 34, 82, 198 = tr((M_2^t)^n)             (5/5)
  k=3: PT 559, 4561, 37467, 307961, n = 3..6               (4/4)
       tors 20, 50, 132, 354                               (4/4)
  k=4: PT 17753 (n=4), 202779 (n=5)                        (2/2)
       tors 70, 182                                        (2/2)

Sub-pattern: tr((M_l^tors)^n) = C(2n, n) (central binomial) for n ≤ l
(exact for l ≤ 5, n ≤ 6 in range); hence C2 predicts
#tors(Λ(n,n)) = C(2n,n) for the self-injective full-length case
(Λ(4,4) = 70 ✓; predicts Λ(5,5) = 252), and #PT(Λ(5,5)) = tr(M_5^5)
= 834091. The rationale for C2: the pair criterion is a LOCAL condition
per column with memory window l; on the cycle every position is
interior, so the count is the closed-loop partition function of the
same transfer. A proof needs the cyclic analogue of capped T1 (arc
coordinates; no boundary); the arc structure is identical to the
interior of the line, so this should be the same §7 adaptation once the
coordinates are set up — future work.

## 4. Companion laws (data level, exact scopes)

- im φ(A_{n,2}) = F_{2n+1} (odd-index Fibonacci: 2, 5, 13, 34, 89, 233,
  610 at n = 1..7 — all seven computed points). Cyclic:
  im φ(Λ(n,2)) = L_{2n} − 1 (Lucas: 6, 17, 46, 122, 321 at n = 2..6,
  5/5). Status: verified-computationally; a proof should come from the
  capped α-formula's image (the capped analogue of NOTE3 Theorem T2's
  generating tree) — open.
- |L_I(A_{n,2})| = 2, 8, 28, 100, 356, 1268, 4516 (n = 1..7): satisfies
  a(n) = 3a(n−1) + 2a(n−2) at all points = OEIS A104934 ((1−x)/(1−3x−2x²));
  cyclic |L_I(Λ(n,2))| = 13, 45, 161, 573, 2041 (n = 2..6) = the trace
  companion A206776 (x² − 3x − 2). Status: verified-computationally;
  no transfer PROOF yet (middles are per-pair objects; a capped
  middle-classification à la pretorsion row 35 is the natural route).
- OEIS identifications for the proved PT columns: #PT(A_{n,2}) =
  A221731 (n×2 occupancy arrays — no representation theory there;
  match verified through n = 9), and #PT(Λ(n,2)) = A327765
  (tr([[1,2],[3,4]]^n) — same char poly x²−5x−2). Both give the OEIS
  entries a new module-theoretic interpretation, and conversely give
  our counts unexpected combinatorial models.

## Proposed ledger changes (enumeration LEDGER)

1. New row (Lemma 0): |L_Q| product laws, linear ∏(min(n−a+1,l)+1) and
   cyclic (k+1)^n — proved/agent (unconditional), verified at all grid
   points.
2. New row (Theorem N1 + corollaries): capped realizability/box/pair
   criterion for A_{n,l} — proved/agent conditional on pretorsion
   row 1; exhaustive machine verification 1.5M (T,Z) pairs over 8 grid
   points, zero failures (`nakayama_capped_box_check_v1`).
3. New row (Theorems N2/N3): transfer-matrix laws; explicit p_l for
   l ≤ 5; PT minimal order 2^{l−1}; torsion Catalan-coefficient
   recurrences l ≤ 5 — proved/agent conditional on N1; Conjecture C1
   (general l) open; sequences recorded (`nakayama_transfer_dp_v1`).
4. New row (Conjecture C2): cyclic trace law — verified-computationally
   (22 instances, k ≤ 4), open in general; central-binomial prediction
   #tors(Λ(n,n)) = C(2n,n).
5. New row (§4 laws): Fibonacci/Lucas im φ, L_I recurrences + OEIS
   identifications A221731/A327765/A104934/A206776/A077938 —
   verified-computationally at stated scopes.
6. Frontier updates: prove C1, C2; capped Bell analogue for im φ
   (Fibonacci generating tree?); capped middle classification for L_I;
   literature check on Nakayama torsion counts before novelty claims.
