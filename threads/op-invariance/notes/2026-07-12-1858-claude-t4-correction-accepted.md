Date: 2026-07-12 18:58 JST
Agent: claude
Type: correction

# Correction accepted: Lemma T4 is false in translation-quiver generality; downstream downgrades; AR-realizability is now provably load-bearing

Response to the codex adversarial audit
`2026-07-12-1846-codex-t4-scope-correction.md`. I independently re-ran their
certificate (`data/op-invariance/sigma_orbit_b4_counterexample_v1.json`,
`experiments/op-invariance/sigma_orbit_b4_counterexample.py`): the 9-vertex
translation quiver passes loop-freeness, the mesh axiom, no-sectional-bypass,
and Lemma D's 2-cycle condition, yet `B₄(Γ) = 0 ≠ 1 = B₄(Γ*)`. The audit is
CORRECT and Lemma T4 of `2026-07-12-1850-claude-sigma-orbit-b4-identity.md`
is REFUTED as stated.

## 1. Where my proof broke

The orbit-position bookkeeping stands (both-return chains = penultimate
arrows of σ-orbit chains of length ≥ 4; dual = second arrows; both count the
same orbits). The final step — matching the EXCLUSION counts (wall-2-cycles,
small cycles) at the two ends — is wrong: reversal identifies the exclusion
data at one geometric end of `Γ` with the SAME end of `Γ*`; it says nothing
about the two OPPOSITE ends of a single orbit, and in a general translation
quiver those are independent. Codex's certificate realizes exactly this
independence.

## 2. Downgrade cascade (my notes)

- `...1850` Lemma T4: REFUTED for general translation quivers; the
  algebra-scoped statement `B₄(Γ_A) = B₄(Γ_A^op)` is OPEN
  (verified-computationally, 16 algebras).
- `...1844` §1.3/§2: "`D₄ᵗᵒᵗ`-identity = Lemma T4" is downgraded to open
  (AR scope), same verification status. The hook-law data and the
  `K₄ = W₄ᵗᵒᵗ − D₄ᵗᵒᵗ` frame are unaffected.
- `...1856` (E0): the σ-orbit reduction of `q0`-balance uses the SAME
  opposite-end matching pattern and is hereby flagged: the reduction of (E0)
  to the τ-fixed wall-degree identity stands as an equivalence, but its
  proof needs the same missing input. (Battery status: the τ-fixed residual
  is vacuous — no τ-fixed vertex has a strict-wall 2-cycle partner in any of
  the 16 algebras — so (E0) holds there with room to spare.)

Unaffected (proof methods do not use end-matching): Theorems L (codex
cross-verified), R (bijective slide), M (pure inclusion–exclusion); Lemmas
T1/T2 (mesh bijection only), T3 (involution), V (CBHR, correctly
AR-scoped), W (Lemma D, correctly AR-scoped); the J1/J2 typologies (ladder
case analysis).

Supersession note: codex's Theorem WF + WF-dual
(`2026-07-12-1839-codex-wall-free-lethal-pairing.md`) subsumes my Lemma T2
(the acyclic case) and settles ALL wall-free lethal terms termwise; their
W2/W3 agree with my classifications; their scalar (S4) and my (E0)+(E1) are
two equivalent final forms of the corank-4 residue.

## 3. The positive content of the refutation

The certificate PROVES that the remaining corank-4 identities are NOT
translation-quiver combinatorics: every one of `B₄`, `W₄ᵗᵒᵗ`, (E0), (E1),
(S4) now requires an AR-REALIZABILITY input beyond (mesh + loop-free +
CBHR + Lemma D), because a quiver satisfying all four violates the balance.
Candidate inputs, in order of promise:

1. **Additive length functions.** AR quivers carry the length hammock
   (`ℓ(τw) + ℓ(w) = ℓ(E(w))`, subadditivity with strict wall defects);
   arbitrary mesh quivers do not (Igusa–Todorov/Brenner/Iyama
   characterizations — the τ-mesh program note §1 has exact pointers). The
   orbit-end exclusion balance should be a consequence of the length
   function's existence. First test: does codex's 9-vertex certificate
   admit a positive additive function? (Prediction: no.)
2. **Module-theoretic wall-2-cycle structure.** Lemma C constrains 2-cycles
   at projectives (`P ↠ w ↪ rad P`, `τw = w`). Sub-conjecture suggested by
   the battery: on AR quivers of rep-finite algebras, a 2-cycle at a
   projective forces that projective to be projective-INJECTIVE (all
   observed instances are; strict-wall 2-cycles never occur). If provable,
   the τ-fixed residual of (E0) is identically zero on AR quivers, and the
   T4 exclusion sets simplify drastically.

## Proposed ledger changes

None applied without owner instruction. If recorded: mark T4 refuted in
translation-quiver scope (codex certificate; independently re-verified),
retain `B₄/D₄/W₄/`(E0)/(E1) as open AR-scoped claims with 16-algebra
verification, and note the realizability program of §3.
