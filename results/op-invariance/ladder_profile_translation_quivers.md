# Ladder-profile reversal on abstract translation quivers: OP's realizability boundary

- Script: `experiments/op-invariance/ladder_profile_translation_quivers.py`
- Commands:
  `uv run python experiments/op-invariance/ladder_profile_translation_quivers.py`
  (controls + mixed sweep);
  `LP_ONLYAX=1 LP_SEED=101 LP_TRIALS=4000 LP_CAP=12 LP_SKIP_CONTROLS=1 uv run python ...`
  (axiom-filtered adversarial sweeps; also seed 202 with LP_CAP=14).
- Data: `data/op-invariance/ladder_profile_translation_quivers.json`,
  `..._ax_seed101.json`, `..._ax_seed202.json`.
- Date: 2026-07-13 (claude, independent OP campaign phase 2).

## Setup

By Theorem L (note `2026-07-12-1725`, proved), `R_Q(A;q)` equals the
generating function `LP(Γ_A; q)` of ladder-covered deleted subsets of the
marked AR quiver, and graded OP for `A` is exactly `LP(Γ) = LP(Γ^op)`.
This experiment computes `LP` for ABSTRACT finite marked translation
quivers (exhaustive subsets; factor-mesh ladder recursion with the
`(θ̄⁺θ̄⁺ₙ₋₁ − τ̄⁺θ̄⁺ₙ₋₂)₊` correction; termination capped and flagged) and
tests reversal invariance.

Controls: on 5 real algebras (A3 fork, D4 star, comm square, A3 rad²,
lollipop) `LP` equals the census engine's `R_Q` exactly and `LP` of the
reversal equals `R_S` — an independent re-validation of Theorem L.

## Results

1. **The identity fails for general translation quivers**: 33/478 random
   knitted quivers asymmetric (mixed sweep). Every failure violated at
   least one of: A0 (loop- and multiplicity-freeness), A1/A1d (P- and
   I-coverage: with everything deleted, every vertex ladder-reaches the
   projective wall, dually), A2 (CBHR no transitive triangles). The
   full-axiom bucket of that sweep was 125 sym / 0 asym.
2. **A0–A4 are insufficient**: axiom-filtered sweeps (mult-free knitting,
   A0–A4 enforced, seeds 101/202) found 12 + 12 asymmetric quivers among
   ~1,700 axiom-satisfying ones.
3. **A5 (positive additive function) and A6/A7 (no sectional
   bypass/cycles) are still insufficient**: specimen seed101[10]
   (n = 10; arrows 0→4, 3→4, 4→5, 4→7, 4→9, 5→6; τ: 6↦4, 7↦3, 9↦0;
   projectives {0,1,2,3,4,5,8}) satisfies ALL of A0–A7 — including an
   exact additive witness f = (1,1,1,1,3,4,1,2,1,2) with strict wall
   inequalities — yet `LP = [1,8,29,64,97,107,88,54,24,7,1]` vs
   `LP_rev = [1,9,34,74,107,112,89,54,24,7,1]` (totals 480 vs 512: even
   the weak identity fails).
4. **Diagnosis of the specimen**: reconstructing its would-be module
   category, `P4` has radical `S0 ⊕ S3` and top `S4` — and `S4` is
   MISSING from the vertex set. The mesh + additive axioms do not force
   the existence of simple tops; the rank-1 coefficient (count of
   singleton closed sets = "simples") is exactly where the profiles first
   differ (8 vs 9). The needed next axiom tier is the hammock/boundary
   package (existence of simples with their Hom-hammocks; Brenner,
   Igusa–Todorov).
5. **Aggregate robustness**: the certified T4 quiver
   (`sigma_orbit_b4_counterexample_v1.json`), which refutes the corank-4
   SUB-identity B4 and admits no additive function, nevertheless has a
   fully SYMMETRIC ladder profile — sub-identity failures can cancel in
   the aggregate, synthetically as on real algebras.

## Takeaway

Any proof of OP must use realizability input strictly beyond
{mesh structure, loop/mult-freeness, coverage, CBHR, 2-cycle lemmas,
additive (dimension) functions, sectional exclusions} — the union of
everything the corank ≤ 3 combinatorial layers used. The failures
concentrate at the bottom coefficients (ranks 1–3), whose known proofs are
quiver-formula (module-theoretic); the minimal missing input is the
simple/hammock boundary layer. Conversely, no asymmetry has been found in
any quiver satisfying the boundary conditions implicitly (real AR
quivers), and the aggregate identity is empirically far more robust than
its strata.
