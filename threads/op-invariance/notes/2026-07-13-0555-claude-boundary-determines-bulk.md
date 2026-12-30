Date: 2026-07-13 05:55 JST
Agent: claude
Type: computation

# Boundary-determines-bulk: no middle-only asymmetry found in 2,524 axiom-satisfying translation quivers; the BDB reduction of OP

Independent OP campaign phase 2, continuation of
`2026-07-13-0520-claude-op-realizability-boundary.md`. Artifacts: same
experiment, new data
`data/op-invariance/ladder_profile_translation_quivers_ax_seed303.json`,
`..._ax_seed404.json` (first-diff tracking added to the script).

## Finding

Across all axiom-filtered sweeps to date (seeds 101/202/303/404; 2,524
quivers satisfying A0-A4 = loop/mult-freeness, P/I-coverage, CBHR,
2-cycle lemmas; sizes up to n = 14), 68 have asymmetric ladder profiles,
and in EVERY case the asymmetry touches an extreme coefficient:

- 67/68 first differ at rank 1 or rank 2 (kept-size ≤ 2);
- the single bulk-opening specimen (seed404 trial 929, n = 13: profiles
  agree at ranks ≤ 3) differs at coranks 2, 3, 4 on the top end — and
  admits no positive additive function (A5 fails).

**No specimen differs only in the middle**: agreement at (ranks ≤ 2 AND
coranks ≤ 2) already forced full agreement on every quiver tested;
a fortiori for the boundary (ranks ≤ 3, coranks ≤ 4).

## The BDB reduction

> **Conjecture BDB.** For finite translation quivers satisfying A0-A4:
> if the ladder profiles of Γ and Γ^op agree at ranks ≤ 3 and coranks
> ≤ 4, they agree everywhere.

Status: verified-computationally exactly on the sweep scope above; a
target-strength reduction (checklist item 3 acknowledged: BDB is
stronger than the remaining gap of OP). Its structural value: combined
with the PROVED coefficient theorems for real algebras (ranks ≤ 3 = row
10; coranks ≤ 3 = row 29, corank 4 modulo the recorded write-up debts),
BDB would give OP outright — with ALL module-theoretic input confined to
the already-proved boundary layers, and the middle a pure
translation-quiver implication. Equivalently: under mesh axioms,
asymmetry cannot hide in the middle of the profile — it must leak to an
end. This matches the corank-campaign experience (sub-identity failures
compensate aggregately; certified in the T4 full-profile symmetry) and
gives the precise form of "the boundary theorems are the hard part, and
they are done".

## Next instruments

1. Adversarial search for middle-only specimens (targeted constructions,
   not just random knitting): any hit refines BDB's hypotheses (likely
   adding A5); continued misses justify a proof attempt.
2. Proof attempt shape: a first-difference propagation argument — show a
   minimal middle disagreement under A0-A4 forces an extreme
   disagreement (transfer/telescope machinery; Theorem R's rooted
   symmetry as the backbone).

## Proposed ledger changes

If the owner records this: annotate the realizability-boundary row
(previous note) with: "BDB refinement: across 2,524 axiom-satisfying
quivers, no middle-only asymmetry; single rank-side-clean specimen fails
at coranks 2-4 and lacks additive functions; Conjecture BDB (with the
proved boundary theorems) implies OP."
