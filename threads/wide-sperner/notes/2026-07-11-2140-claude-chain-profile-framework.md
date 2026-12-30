Date: 2026-07-11 21:40 JST
Agent: claude
Type: proof

# The chain-profile framework: reduction, merge calculus, and the n=3 escape pattern

Campaign working theory (rep-finite scope). Contains: (§1) a proved
reduction of strongly-Sperner to a chain-profile statement; (§2) the merge
calculus over the P1 core fibration; (§3) the n=3 instance: reformulation
of the matching criterion and the OPEN Confinement Lemma as an escape-Hall
problem on the semibrick graph, with a sharp empirical pattern (small-scale
verified) and the resulting conjecture ladder; (§4) proof obligations.

## 1. Profile-exact chain partitions (proved reduction)

LEMMA 1.1 (elementary, proved). Let P be finite graded with Whitney vector
w. If P admits a chain partition whose length profile is conjugate to the
sorted Whitney vector — i.e. #{chains of length ≥ j} = w_(j) (j-th largest
Whitney number) for all j — then P is strongly Sperner. Proof: for any
k-family F and any chain C, |F ∩ C| ≤ min(|C|, k); summing over the
partition gives d_k ≤ Σ_C min(|C|,k) = Σ_{j≤k} w_(j) by the profile
identity; ≥ holds via the k largest levels. ∎

Crucially, NOTHING about the positions or saturation of the chains is
required — only their lengths. This is strictly weaker than SCD/SBD/nested
CDs and is the flexibility the SBD program lacked. For symmetric unimodal
P the demanded profile is the SCD profile: c^dem(n+1−2i) = w_i − w_{i−1}
(i ≤ n/2).

PROOF TARGET (Main Lemma). wide(Λ) admits a profile-exact chain partition
for every rep-finite Λ. By Lemma 1.1 + known symmetry/unimodality this
gives Peck, resolving the conjecture affirmatively.

## 2. Merge calculus over the core fibration

By P1 (row 5/6; to be independently re-verified before final assembly),
wide(Λ) is partitioned into induced Boolean fibers B_{m(C)} over cores C
(m(C) = n − |supp C|), spanning ranks [rk C, rk C + m(C)]. Deviation
δ(C) := rk C − |supp C|/2; the fiber is centered about n/2 + δ(C). P2 =
within each support class F, core ranks pair off symmetrically about
|F|/2.

- Supply: fiberwise SCDs give chains of length m(C)+1−2i with multiplicity
  N(m(C), i) = C(m,i) − C(m,i−1).
- If ALL fibers are centered (δ ≡ 0), supply = demand exactly: wide(Λ) is
  strongly Sperner outright. (Checked: the out-fork witness has cores =
  zero core + four rank-1 support-2 cores, all fibers centered — its
  (1,8,14,8,1) verdict is explained structurally; the fork difficulty of
  the SBD program does not exist at the chain level.)
- Deviant cores (δ ≠ 0) are the entire difficulty. Merging = concatenating
  chains across fibers along comparabilities of wide(Λ). Cover relations
  are of types (T1) add a joinand, (T2) subdivide a joinand = PEELING SES
  on the module side (thread conventions; Barnard/CJR calculus). Deviant
  fibers must be recoupled to their P2 mirrors through disjoint transverse
  chains — "alternating paths across fibers", as the status doc predicted
  for the block-level exchange. At the chain level the demand is only a
  DISJOINT SYSTEM of merge paths, a Hall-type condition, not a block
  surgery. Exchange-rule machinery is NOT used or needed.

## 3. n = 3: escape-Hall reformulation and the observed pattern

Terminology fix recorded: in the n=3 package "full brick" = HERMIT = brick
Hom-connected to every other brick = isolated vertex of the semibrick
complex (status doc face-poset paragraph). NOT "sincere". (Every hermit is
sincere though: a non-sincere brick pairs with an avoided simple.)

3.1 REFORMULATION (from the proved matching criterion, row 8). Let Γ =
semibrick graph (vertices: bricks; edges: 2-element semibricks). Rank
symmetry w_1 = w_2 gives #V(Γ) = #E(Γ). Strongly Sperner ⟺ the atom–coatom
membership graph has a perfect matching ⟺ there is a system of distinct
representatives bricks → coatoms with B ∈ rep(B). Pair-incidences (B ∈
S(C)) alone give an SDR iff Γ has no tree component; hermits are singleton
trees. Deficiencies must be rescued by proper filtered memberships
(B ∈ C, B ∉ S(C)), and any such membership strictly descends: dim of the
filtered brick strictly exceeds the dims of the pair members it is
filtered by. The open Confinement Lemma (status §4) = exactly the Hall
condition for these escapes.

3.2 OBSERVED PATTERN (verified on 6 algebras via the applet: the status
worked example (5-arrow rad²-zero cycle), hereditary zigzag, 1⇄2+arm,
double cycle 1⇄2⇄3 rad²-zero, hereditary A3, gentle cycle; scratch script
.research-scratch/wide-sperner/.../n3_hermit_study.py):

  - every hermit M has udeg EXACTLY 2, both homes MIXED: M ∈ μ(B₁), μ(B₂);
  - each home is a 2-step PEEL: an SES with factors {brick B_i, simple};
    hermits with simple top peel by socle-simples (quotient-peels), with
    simple socle by top-kernels (sub-peels);
  - {B₁, B₂} is itself a semibrick — a DEEP pair;
  - M ↦ Filt(B₁,B₂) is a bijection hermits → deep coatoms in every case
    (consistent with #deep = #hermits, Theorem 1);
  - the perfect matching is then canonical up to orientation: M → μ(B_i),
    displaced B_i → deep(M); global consistency = an orientation of the
    "deep-pair graph" Δ (vertices: bricks in deep pairs, edges: deep
    pairs) with ≤ 1 chosen edge per vertex, which exists iff no component
    of Δ has #E > #V. Observed Δ so far: paths/matchings (trees), fine.
  - The canonical 2-SMC bijection (applet /pair/2_smc) does NOT realize
    the hermit↦deep matching (worked example: two hermits map to deep
    pairs, two map to simple-pairs; membership fails) — ruled out as the
    mechanism.

3.3 CONJECTURE LADDER (n=3, rep-finite; to test at scale on the zoo, then
prove):
  C1 (peel existence): every hermit admits a 2-step peel; stronger form:
     every home of a hermit is a 2-step peel, and udeg(hermit) = 2.
  C2 (deep pairing): the two peel bricks of a hermit form a deep pair.
  C3 (injectivity/orientability): hermit ↦ deep pair is injective —
     empirically bijective — and Δ admits the required orientation.
  C1–C3 ⇒ perfect matching ⇒ n=3 case of the conjecture (via row 8,
  whose proof, with Theorem 1/Trapping, must be independently re-verified
  before assembly).

Useful proved fragments along the way: a brick's filtration in any home
has top factor ≠ bottom factor (else a nonzero non-iso endo through the
common factor); bricks in Filt(B) are exactly {B}; hermits are sincere;
at n=3 top- and socle-supports of a brick are disjoint, so one of
top/socle is isotypic.

## 4. Proof obligations, priority order

  O1. C1–C2 for general rep-finite n=3 (not just string; the QPA rad²-zero
      non-SB sweep is the stress data). Levers: hermiticity is a GLOBAL
      condition (connected to all Λ-bricks); Im-factorization through
      socle/top peels; the n=2 reduction inside a home (M is a sincere
      brick, hermit-in-C, with isotypic C-top and C-socle).
  O2. C3 / Δ-orientability.
  O3. The n ≥ 4 merge theorem for deviant core pairs (generalizing C1–C3:
      "generalized hermits" = cores with δ < 0; peels generalize to T2
      subdivisions; P2 pairs the books numerically).
  O4. Independent re-verification of the inputs: P1/P2 (rows 5–6), the
      matching criterion + Theorem 1 + Trapping (row 8/30 sources), before
      any completed assembly is claimed.

## Proposed ledger changes

None yet (working theory + small-scale verification only; no row-level
status changes). This note is the campaign's theory baseline; the zoo and
QPA sweeps (running) are its scale tests.
