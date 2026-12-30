# Independent whole-closure audit

Date: 2026-08-27T11:55:09+09:00
Agent: codex/whole_proof_audit
Status: proved/agent as an independent proof audit
Audited commit: `eb7583df`

## Verdict

PASS.  The repaired characteristic-not-two proof establishes the complete
normed multiplicative-basis, radical-layer, standardness, and nonbasic
matrix-amplification closure.  No load-bearing theorem from BGRS, Bongartz,
Jans, Bongartz--Gabriel, or Lean remains.

## 1. Weak zigzags and contour exactness

- Crown exclusion is used only in standard linearized ray categories.
  Mildness excludes low crowns through a profound one-ray quotient, and
  finite-state repetition converts an infinite low zigzag into a low crown.
- The four- and six-crowns in the join proof are low.  Every composite in the
  efficient-tackle boundary walk has a displayed nonzero context, so all
  efficiency comparisons remain low.
- The maximal profound-ray quotient strictly decreases the tackle--ray
  measure and creates no new low tackle.  The profound-arrow base case is
  valid.
- In the nontrivial two-class correction, equal companion weights are
  necessary and sufficient.  The opposite signs printed in BGRS §8.6(c)
  would leave the value `2c` on the surviving companion contour.

## 2. Nondeep selector and finite completeness

The initial audit found one gap: the two overlapping four-object windows in
the long-arm argument did not see a possible reverse layer between their two
nonshared vertices.  The repair passed regression.

- In the directed orientation, the layer is isolated by `rs=sr=0`.  The
  enlarged 26-path target passes all 128 naturality equations for the same
  coefficient Hom retraction.
- In the returning orientation, the existing ray `q=ka=bl`, its nonzero
  endpoint descendants `rq,qr`, cancellation, and endpoint-chain
  comparability exclude the new reverse arrow.
- After this repair the bounded bridge is exhaustive: the supplementary
  diamond arrows, both long-arm orientations, pair overlaps, and third-
  diamond extensions cover the stated finite boundary.
- The global correction order—private diamond arrows, vertex-disjoint folds,
  then one-anchor bridge paths—preserves all singular zero pairs and handles
  mixed support incidence.

## 3. Final assembly

- Minimal-counterexample mildness is not circular: standardness is invoked
  only for smaller proper algebra quotients after zero detection identifies
  their ray quotients.
- Contour exactness removes the residual scalar function.  The endpoint ray
  calculus makes the resulting ray transversal a basis of every radical
  power, and its multiplication table gives `k ray(A)≅A`.
- For a nonbasic algebra, decorated rectangular matrix units form a normed
  basis and

  ```text
  rad(A)^m = ⊕_(i,j) M_(n_j×n_i)(e_j rad(B)^m e_i).
  ```

  The semisimple matrix-unit blocks and the amplified radical are separated
  correctly.

## 4. Fresh verification

The independent audit reran and passed:

- the QPA preflight over `GF(5)`;
- the 21-path diamond presentation and 19 supplementary certificates;
- the 221 overlap certificates;
- the long-arm target dimensions `25,26,28` and naturality counts
  `120,128,73`;
- all four exact-cleaving tests; and
- the targeted Ruff check.

QPA is only a finite-dimension cross-check.  The normal forms, Hom
retractions, Tits vectors, and exhaustive censuses are integral and
field-independent.

## Canonical implications

- The mathematical campaign closure is `proved/agent`.
- The former unverified discovery Claim 43 is outside the dependency closure
  and is removed during claim-catalog consolidation.
- Remaining work is canonical consolidation and owner review, not a
  mathematical proof gap.
