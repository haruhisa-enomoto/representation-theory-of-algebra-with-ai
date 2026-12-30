# Partner lattices: box characterization in linear type A, and pair-lattice invariants

Date: 2026-07-11
Time: 17:30 JST
Agent: claude
Type: proof

Continuation of threads/pretorsion-partner/notes/2026-07-11-1700-claude-partner-intersection-theorem.md
(cited as NOTE1; its Theorem B, Proposition R, and preliminaries (P0)-(P4)
are used freely). Conventions as in the ledger; everything is conditional
on ledger row 1 (Theorem A) as in NOTE1. Session trigger: owner comment of
2026-07-11 (~17:00) asking for the structure of the partner poset of a
fixed T, its combinatorial description in Weyl coordinates for Dynkin
types, and standard lattice theory of the pair-poset; owner emphasized
free choice of direction.

## 1. The partner poset is a finite lattice

For T ∈ L_Q(A), A rep-finite, order the partner set
P_T = {F ∈ L_S : (T,F) pretorsion} by inclusion. Then P_T is a finite
lattice: meets are intersections (Theorem B), mod A is the top (ledger
row 12), so joins exist (join = intersection of the common upper bounds,
a partner again by Theorem B); the bottom is φ(T). By Proposition R,
F ↦ Z = T∩F is an order-isomorphism onto the family of realized middles
Z(T) := {T∩F : F ∈ P_T}, an intersection-closed family with top T and
bottom Z_min(T) := T ∩ φ(T). ∎ (Answers the first part of the owner's
question; the owner's "maybe without top" resolves positively via row 12.)

Two easy general lemmas used below:

(1a) Z_min(T) = 0 iff T is a torsion class. (If Z_min = 0 then (T,φ(T))
is a pretorsion theory with Z = 0, i.e. a torsion pair, so T is a torsion
class; conversely for torsion T, φ(T) = T^⊥ (row 15) and T∩T^⊥ = 0.)

(1b) NECESSITY LEMMA (any fin.dim. A). Every realized middle Z = T∩F
satisfies (i) Z ⊇ Z_min(T) — because φ(T) ⊆ F gives T∩φ(T) ⊆ T∩F — and
(ii) Z is closed under submodules-lying-in-T: if W ≤ Z₀ ∈ Z and W ∈ T,
then W ∈ F (F submodule-closed), so W ∈ Z. ∎

## 2. Height of the pair-lattice: exactly 2·#indec(A)

PROPOSITION H. For rep-finite A with N indecomposables, the poset PT(A)
(order as in NOTE1 §5) has height exactly 2N.

Proof. Upper bound: along any chain x₀ < x₁ < ⋯ < x_k, the T-side weakly
grows and the F-side weakly shrinks, and each step moves at least one of
them strictly; the T-side can strictly grow at most N times (measured by
the number of indecomposables it contains) and the F-side can strictly
shrink at most N times, so k ≤ 2N.

Lower bound: L_Q is graded by the number of indecomposables: given
T ⊊ T' in L_Q, choose M ∈ T'∖T of minimal dimension; every proper
quotient of M lies in T' and has smaller dimension, hence lies in T by
minimality, so add(T ∪ {M}) is again quotient-closed and covers ⋯ ; thus
there is a chain 0 = T₀ ⊊ T₁ ⊊ ⋯ ⊊ T_N = mod A in L_Q adding one
indecomposable at a time. All (T_i, mod A) are pretorsion (row 12), as
are all (mod A, F_j) for the dual chain in L_S; concatenating
(T₀,mod A) < ⋯ < (T_N, mod A) = (mod A, mod A) = (mod A, F'_N) > ⋯ chain
downward in the F-coordinate to (mod A, 0) gives a chain of length 2N. ∎

(Empirically PT(A) is NOT graded in any census case, so 2N is attained
but not every maximal chain has this length.)

## 3. Box characterization of realizable middles: linear type A

Setting: A = k(1 → 2 → ⋯ → n) linear A_n, indecomposables the interval
modules M[a,b]; submodules of M[a,b] are M[a',b], a' ≥ a (same socle end
b). For T ∈ L_Q call col_b(T) = {M[a,b] ∈ T} the b-th socle column — a
chain under inclusion.

CLAIM (BOX characterization; verified-computationally as SET EQUALITY for
every one of the 870 T's in the linear A_2..A_5 censuses; necessity
proved in general by Lemma 1b). For T ∈ L_Q(A_n linear):

    Z realized for T  ⟺  Z_min(T) ⊆ Z ⊆ T  and  Z is closed under
                          submodules-lying-in-T.

Consequently the partner lattice is an explicit product of chains:

    P_T ≅ ∏_b [ chain of length c_b(T) ],
    c_b(T) = |col_b(T)| − |col_b(Z_min(T))|,
    |P_T| = ∏_b ( c_b(T) + 1 ),

in particular P_T is distributive and graded of height Σ_b c_b(T) with
c-vector as complete invariant. (Membership of Z in the box is one
suffix choice per socle column, above the Z_min suffix; Lemma 1b makes
Z_min ∩ col_b an initial suffix automatically, and the probe asserts
this structurally for all 870 T's.)

Evidence: experiments/pretorsion-partner/pretorsion_linear_a_box_probe.py
(+ paired data/results): set equality 6/6, 24/24, 120/120, 720/720;
count formula same; the same count with top-end columns FAILS for
9/24 (A3), 66/120 (A4), 499/720 (A5) of the T's — the socle convention
is forced, matching the orientation-sensitivity of the F-side (the
ledger's ORT convention note). An independent JI-poset chain
decomposition (scratch, session claude-dc279405) found P_T a product of
chains in 865/865 analyzed cases (the five A5 T's with > 400 partners
were skipped there; the box probe covers all 720).

What remains open for a theorem: sufficiency — i.e. (T, F_Z) is
pretorsion for every box member Z. Given the criterion and the column
structure this looks like a finite check on traces/rejects of interval
modules; proposed as the next proof target. NOT yet attempted: an
intrinsic rule for Z_min(T) itself (equivalently for φ, Frontier 2). Two
naive rules tested by hand and FALSE: "Z_min = (Z1)-closure of the
subs-of-failed-extensions" overshoots already for T = add(S₁,S₂,M[2,3],S₃)
(w = [2,3,1,4]: predicted ⊇ {M[2,3]}, actual Z_min = {S₂}); the
quotient-side variant undershoots the same example.

## 4. The box characterization must fail beyond linear type A

If "realized ⟺ Z_min ⊆ Z ⊆ T + closed under submodules-in-T" held over
an algebra A, then Z(T) would be closed under unions as well as
intersections (both conditions are union-stable), so every P_T would be
distributive. But the recorded probe (§5) shows non-distributive partner
lattices for fork A3 (4 of 24 T's), alternating A4 (28/120),
commutative square (48/168), and all D4 orientations (96/52/24/16 of 192
non-distributive respectively as 0in/1in/2in/3in). So in general
realizability involves at least one further, non-union-stable condition
— consistent with the pretorsion criterion (ii) being about trace
growth, not a closure property. (The witness T-masks are recorded in
data/pretorsion-partner/pretorsion_partner_poset_probe.json,
nondistributive_T_masks.)

## 5. Recorded structure data (all censuses incl. D4)

experiments/pretorsion-partner/pretorsion_partner_poset_probe.py
(+ paired data/results; D4 read from the type-D census file):

- Partner lattices: ALL are lattices (consistency with §1) and ALL are
  GRADED — every T in all 14 cases (870 + 192·4 + controls). Gradedness
  beyond the distributive locus is a new empirical law; conjecture.
- Distributivity of every P_T holds exactly in the cases where every
  indecomposable has simple socle (linear A_n, A3 rad², lollipop,
  one-flip A4): conjecture "all P_T distributive ⟺ L_S(A) distributive
  (CFY's criterion dualized)". The failing cases have non-simple-socle
  indecomposables and the failure counts grow with their number
  (fork 4/24 ... D4 hub-source 96/192).
- Pair-lattice PT(A): height = 2N in all 14 cases (Proposition H); never
  graded; never distributive or modular; semidistributivity is mixed:
  both laws hold for A2, linear A3, rad² A3 (full checks) and linear A4
  (sampled 200k triples); SD∨ fails for fork (full), SD∧ fails for
  lollipop (full) and for one-flip A4 (sampled witness = certain, SD∨
  held in the sample); both fail for alternating A4, comm square, D4
  (sampled witnesses = certain failures). So PT(A) is not semidistributive
  in general, unlike tors A.
- Join-irreducibles of PT(A): #JI ≥ 2N with equality for A2, linear A3,
  rad² A3, linear A4, one-flip A4; excess for fork (13 vs 12),
  alternating (22 vs 20), comm square (23 vs 22), D4 (31/27/25/26 vs 24).
  Indexing JI(PT) (CFY-style: JI(L_Q) ↔ indecs) is open; the JI element
  samples are in the probe JSON.

## 6. Z_min statistics and a corrected reformulation

#distinct Z_min(T) over T ∈ L_Q = 2, 6, 24, 120 = n! for linear A_n,
n = 2..5 (box probe) — new conjecture: exactly n!.

CORRECTION recorded for future agents: #distinct Z_min is NOT |im φ|.
Since φ(T) = {Y : t_T(Y) ∈ Z_min(T)} depends on T through the trace,
distinct (T, Z_min) pairs can give equal or different F's; |im φ| is the
Bell count (row 21: 2, 5, 15, 52, 203) and is a statement about F-masks.
The two statistics coexist: n! counts minimal middles, B_{n+1} counts
minimal partners.

## Proposed ledger changes (await owner)

- New row: partner poset of fixed T is a finite lattice, top mod A,
  bottom φ(T), ≅ realized-middle family (proved/agent — §1, one line from
  rows 12/13/24); Z_min = 0 ⟺ T torsion (1a); necessity lemma (1b).
- New row: BOX characterization for linear A_n — set equality
  verified-computationally (exact scope: all 870 T's, n ≤ 5); necessity
  proved/agent for any fin.dim. A; corollaries (product of chains with
  explicit c-vector, distributive, graded); top-end-column control fails
  (socle convention forced). Open: sufficiency proof; intrinsic Z_min.
- New row: height of PT(A) = 2·#indec — proved/agent (§2); PT(A) not
  graded/distributive/modular in any census case; semidistributivity
  mixed (exact scopes in §5); #JI ≥ 2N data.
- New row: partner lattices graded in all 14 census cases (conjecture:
  always); "all P_T distributive ⟺ every indec has simple socle"
  (conjecture with 14-case evidence).
- New row: #distinct Z_min = n! for linear A_n, n ≤ 5
  (verified-computationally); correction: distinct-Z_min ≠ im φ.
- Frontier additions: box sufficiency proof (linear A); intrinsic Z_min
  rule (subsumes Frontier 2); type-D box analogue (what replaces socle
  columns when socles are non-simple); JI(PT) indexing; n! conjecture.
