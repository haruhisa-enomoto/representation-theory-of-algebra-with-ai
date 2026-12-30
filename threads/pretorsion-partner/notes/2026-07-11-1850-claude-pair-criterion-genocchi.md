# The pair criterion on S_{n+1} × S_{n+1}, and Genocchi counts

Date: 2026-07-11
Time: 18:50 JST
Agent: claude
Type: proof

Response to the owner's two comments of 2026-07-11 evening (ledger
Frontier 1d/1e): (1) the pretorsion condition as a condition on a TUPLE
OF PERMUTATIONS via the ORT bijections, with conventions explicit;
(2) the standing of im φ. A byproduct answers Frontier 5 for linear A:
the total pretorsion count is a Genocchi number. Conventions and
conditionality on ledger row 1 as in NOTE1/NOTE3 (notes of 2026-07-11
17:00 and 18:10). A = k(1→2→⋯→n) throughout.

## 1. The pair criterion (corollary of Theorem T1, row 30)

In code coordinates (T ↔ β with M[a,b] ∈ T ⟺ b ≤ β_a; F ↔ α with
M[a,b] ∈ F ⟺ a ≥ α_b):

PROPOSITION P. (T_β, F_α) is a pretorsion theory ⟺ for every d ∈ [1,n]:

    α_d = 1,   or   e := α_d − 1 satisfies
    (a) β_e ≥ d   and   (b) no a′ < e has β_{a′} = d−1.

In words: for each socle column d, either F's d-column is full, or the
last interval excluded from it, M[e,d], must have its row inside T
reaching column d, with no higher row of T stopping exactly at d−1.

Derivation from T1. Every pretorsion (T,F) has F = F_Z for the box
member Z = T∩F, and by T1/Lemma B (NOTE3 §7) the partners of T_β are
exactly the F_Z for Z with column thresholds z_d ∈ E_d ∪ {∞}, z_d ≤ ẑ_d,
where E_d = {a ≤ d : β_a ≥ d}, s_d = min{a : β_a = d−1},
ẑ_d = min{a ∈ E_d : a > s_d}. The column vector of F_Z is
α_d = p_d + 1 with p_d = max{e ∈ E_d : e < z_d} (0 if none). As z_d runs
over its allowed set, p_d runs bijectively over
{0} ∪ {e ∈ E_d : e ≤ s_d} (z_d = min E_d gives 0; z_d = the successor of
e gives e; z_d = ∞, allowed exactly when ẑ_d = ∞, gives max E_d, which
then also satisfies max E_d ≤ s_d). And e ∈ E_d with e ≤ s_d unpacks to
(a) + (b). Since the d-components are independent, the pair condition is
the conjunction over d. ∎

Verification (recorded): experiments/pretorsion-partner/
pretorsion_pair_criterion_probe.py — agreement with the stored censuses
on every one of the 36 + 576 + 14,400 + 518,400 pairs (n = 2..5).

## 2. The ORT dictionaries (owner Frontier 1d)

The repo's ORT bijections (c-sorting-word construction; T side = direct
orientation, F side = OPPOSITE orientation, per the ledger convention
note) have the following closed forms. For w, u ∈ S_{n+1}:

    β_a(w) = n + 1 − ρ_a(w),   where ρ_a(w) = position of the value a
             in the subword of w formed by the values ≥ a;
    α_d(u) = position FROM THE RIGHT of the value d+1 in the subword of
             u formed by the values ≤ d+1
           = ρ_{n+1−d}(w₀ u w₀).

So β is an "insertion code" of w (insert values n+1, n, …, 1; β_a
records where a lands among the larger values), and α is the mirrored
code — the left–right/opposite-orientation bookkeeping the owner
anticipated is exactly the conjugation by w₀ in the second formula.

Status: PROVED for n ≤ 4 by exhaustive comparison with the sorting-word
construction over the full symmetric groups (lib/python/subcat/
test_ort_linear_a.py — promoted, with the ORT machinery, to
lib/python/subcat/ort_linear_a.py since three scripts now share it);
also verified against all 870 + 870 stored subcategory masks (n ≤ 5).
For all n: the closed forms are clearly the right statement, and a
general proof (induction along the sorting word) is mechanical but not
yet written — recorded as verified-computationally.

## 3. THE PERMUTATION-PAIR THEOREM (answering the owner's question)

Combining §1 and §2: for (w, u) ∈ S_{n+1} × S_{n+1},

    (T_w, F_u) is pretorsion ⟺ for every d ∈ [1, n]: either the value
    d+1 is rightmost among the values ≤ d+1 in u, or e := α_d(u) − 1
    satisfies   ρ_e(w) ≤ n+1−d   and   ρ_{a′}(w) ≠ n+2−d for all a′ < e.

(End-to-end verification, permutations only, no module input: the same
probe, all 533,412 pairs, exact.) Structural consequences in
permutation language:

- The partner set of a fixed w is a BOX in the α-code: for each d
  independently, α_d(u) ∈ {1} ∪ {e+1 : e ∈ E_d(β(w)), e ≤ s_d(β(w))}.
  It is therefore NOT generally an interval in the weak order — the box
  coordinates are the insertion code, not reduced words — but it is a
  product of chains as a poset (row 30), with top u = identity
  (F = mod A) and bottom the permutation of φ(T_w).
- The total count over all pairs is the Genocchi number (§4).

The owner's original expectation — a condition directly on the tuple of
permutations — thus holds with the codes ρ_a(w), α_d(u) as the
translation device; whether the criterion admits a slicker pattern- or
inversion-theoretic phrasing is open (Frontier 1d stays open for that
refinement only).

## 4. The census sequence is Genocchi (Frontier 5, linear A)

By T1, #PT(kA_n^lin) = Σ_T #partners = Σ_β ∏_{d=1}^n (1 + c_d(β)),
c_d(β) = #{a ∈ E_d : a ≤ s_d} — an explicit sum formula (a THEOREM,
conditional as always on row 1). Evaluating (recorded in the same
probe): 3, 17, 155, 2073, 38227, 929569, 28820619, 1109652905 for
n = 1..8. This matches the census values (n ≤ 5) — and it is OEIS
A110501, the UNSIGNED GENOCCHI NUMBERS OF THE FIRST KIND:

    #PT(k A_n linear) = |G_{2n+4}|   (verified n ≤ 8; conjectured all n).

Genocchi numbers G_{2m} (2t/(e^t+1) = Σ G_m t^m/m!; G_{2m} =
2(2^{2m}−1)|B_{2m}| with B = Bernoulli) count Dumont permutations of
four kinds on 2m−2 letters, super-rook placements, staircase SSYT, etc.
So the thread's census sequence 17, 155, 2073, 38227 — carried since the
first censuses — is the Genocchi sequence. A proof of the identity
Σ_β ∏(1+c_d) = |G_{2n+4}| (e.g. via the Gandhi-polynomial recurrence or
a bijection with Dumont permutations) is delegated to a proof agent at
the time of writing; whatever returns will be recorded in a follow-up
note. Status of the identification now: verified-computationally, n ≤ 8,
8-term match with A110501.

Companion counts for one algebra kA_n^lin (all conditional on row 1):
  torsion pairs = Catalan C_{n+1};  |im φ| = Bell B_{n+1} (row 21);
  #PT = Genocchi |G_{2n+4}| (this note);  |L_Q| = |L_S| = (n+1)!;
  #distinct minimal middles = n! (conjecture, row 33).

## 5. What im φ is (owner Frontier 1e)

Honest standing of the Bell theorem: B_{n+1} counts the IMAGE of φ —
the set of distinct subcategories arising as minimal partners — not the
total number of pretorsion theories (that is Genocchi, §4) and not a
fiber. The full picture of the map φ: L_Q → L_S:

- im φ ↔ set partitions of [n+1] (Theorem T2, explicit bijection).
- FIBERS: T2's key lemma translates to module language as: the fibers
  φ⁻¹(F) are closed under JOINS in L_Q (coordinatewise max of β = union
  of row-prefixes = join in L_Q), so every F ∈ im φ has a canonical
  LARGEST T with φ(T) = F. This is a genuinely categorical statement
  about φ. The fiber sizes sum to (n+1)!.
- A fully intrinsic characterization of im φ inside L_S — not passing
  through "∃T" — is open; T2's Proposition 7 gives an intrinsic
  combinatorial one-pass test on the α-code, which is a start
  (Frontier 1e stays open for the categorical version).

## Proposed ledger changes (await owner)

- New row: PROPOSITION P (pair criterion) + ORT dictionaries + the
  permutation-pair theorem (§§1-3): criterion proved/agent (corollary
  of row 30); dictionaries verified-computationally (exhaustive n ≤ 4
  against the sorting-word construction via lib tests; masks n ≤ 5);
  answers owner Frontier 1d up to a possible slicker phrasing.
- New row: #PT(kA_n^lin) = Σ_β ∏(1+c_d) — proved/agent (corollary of
  row 30); = \|G_{2n+4}\| (OEIS A110501) verified-computationally n ≤ 8;
  Genocchi identity proof in progress. Resolves Frontier 5 for linear A
  modulo that identity.
- New row: fibers of φ are join-closed in L_Q with canonical maximum
  (proved/agent — translation of NOTE3 §6 Lemma 4); fiber sizes sum to
  (n+1)!.
- Promote note: lib/python/subcat/ort_linear_a.py now hosts the shared
  ORT machinery + dictionaries with tests; new experiments import it.
- Frontier 1d: narrow to "slicker pattern-theoretic phrasing";
  Frontier 1e: narrow to "categorical characterization of im φ";
  Frontier 5 (linear A): narrow to the Genocchi identity proof + q-refinements
  (does the (\|T\|,\|F\|) or \|Z\| grading match a known q-Genocchi?).
