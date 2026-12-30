# Exact QPA verification of derived-bimodule linearization, weight-graded `d = 1` shortening, automatic return counits, and `2`-term presilting spheres (`ARC-Q06`)

- **Date:** 2026-12-10T12:43:04+09:00
- **Thread:** `auslander-reiten-counterexample`
- **Question:** [ARC-Q06](../../threads/auslander-reiten-counterexample/QUESTIONS.md#arc-q06)
- **Supporting proof note:** [All-field wandering Serre orbits, derived-bimodule linearization, and automatic return counits](../../threads/auslander-reiten-counterexample/notes/2026-12-10-124304-all-field-wandering-serre-orbits-and-derived-bimodule-linearization.md)
- **Evidence status:** `verified-computationally` in the exact finite scopes listed below (over `ℚ`, `𝔽₂`, and `𝔽₃`).

## 1. Research question and exact computed scope

This computation verifies four finite-dimensional instances of Theorems 1, 2, Corollary 3, and Theorem 4 of the `ARC-Q06` proof note across the fields `ℚ`, `𝔽₂`, and `𝔽₃`:

1. **Family 1 — Derived-bimodule linearization `R = [B_1, 0; J, B_2] ⇝ R_{ord}` (Theorem 2):**
   For `B = k(1 \xrightarrow{a} 2)` (`dim B = 3`, `gldim B = 1`) and the `2`-term perfect `(B, B)`-bimodule complex `J = (S_2 ⊗_k e_1 B)[+1] ⊕ (S_1 ⊗_k e_1 B)[0]` (`H^{−1}(J) ≠ 0` and `H^0(J) ≠ 0`, `m = dim H^{−1}(R) = 1`), `1`-step scalar-vertex shortening produces an ordinary `22`-dimensional `5`-vertex `8`-arrow algebra `R_{ord}` (matching `(m + 2) dim H^0(R) + 1 = 3 · 7 + 1 = 22`, with an oriented `2`-cycle `v_1 ⇄ v_5`). Over each of `ℚ`, `𝔽₂`, and `𝔽₃`:
   - QPA confirms `gldim(R_{ord}) = 3 < ∞` (cross-checked over `𝔽₂` and `𝔽₃` against `StructureConstantsAlgebra.as_quiver_algebra()`).
   - Across all `9` ordered pairs `(X, Y)` of indecomposable `B`-modules `{S_1, S_2, P_1}` (`36` degree-`0..3` `Ext`-vectors per field, `108` across `ℚ`, `𝔽₂`, `𝔽₃`), QPA confirms full faithfulness of `i_1` and `j_2`, semi-orthogonality `Ext^{0..3}_{R_{ord}}(j_2(X), i_1(Y)) = [0, 0, 0, 0]`, and the mixed bimodule formula `Ext^{0..3}_{R_{ord}}(i_1(X), j_2(Y)) = Ext^{0..3}_B((J ⊗^L_B X)[1], Y)` (for example `Ext^{0..3}_{R_{ord}}(i_1(S_1), j_2(S_2)) = [0, 0, 2, 0]`).

2. **Family 2 — Weight-graded `d = 1` square-zero shortening and quasi-Veronese base `∇` (Theorem 1(2) and Corollary 3):**
   For `B_0 = k(1 \xrightarrow{a} 2)` in weight `0` and the singular `d = 1` weight-`1` bimodule shift `J = (S_1 ⊗_k e_1 B_0)[+1]` (`J^2 = 0`), `1`-step shortening produces a `10`-dimensional `3`-vertex ordinary square-zero extension `A = A_0 ⊕ A_1` (`dim A_0 = 5`, `dim A_1 = 5`, `(A_1)^2 = 0`). Over `ℚ`, `𝔽₂`, and `𝔽₃`, QPA confirms `gldim(A_0) = 1 < ∞` while `gldim(A) > 10` (`exceeds_bound`, reflecting `D_{sg}(Q) ≃ D_{sg}(A) ≠ 0`), and confirms that the `6`-vertex `20`-dimensional symmetric-transfer quasi-Veronese base `∇ = [A_0, A_1 ⊕ D(A_1); 0, A_0]` satisfies `gldim(∇) = 3 = 2 gldim(A_0) + 1 < ∞`.

3. **Family 3 — Automatic counit invertibility from abstract return isomorphisms (Theorem 4(1)):**
   Over `B_3 = k(1 \xrightarrow{a} 2 \xrightarrow{b} 3)` (`dim B_3 = 6`, `gldim B_3 = 1`) with the exact endofunctor adjunction `(F^L, F)` (`F = (−) e'` and `F^L = (−) ⊗_{B_2} e' B_3` for `e' = e_1 + e_2`, where `F(S_3) = 0` and `F^L(F(S_2)) ≅ P_2 ≇ S_2`), QPA verifies natively via `ModuleHomomorphism` across `ℚ`, `𝔽₂`, and `𝔽₃`:
   - On the `9`-dimensional multi-summand non-brick module `X = P_1 ⊕ P_2 ⊕ S_1 ⊕ P_1` (`dim End_{B_3}(X) = 10`, non-commutative and non-semisimple), `F^L(F(X)) ≅ X` and the canonical counit `ε_X : F^L(F(X)) → X` is an isomorphism (`ker ε_X = 0`, `coker ε_X = 0`).
   - Adjoining the `F`-annihilated summand `S_3` gives `X' = X ⊕ S_3` (`dim 10`) with `F^L(F(X')) ≅ X ≇ X'` and `dim coker(ε_{X'}) = 1`; on `S_2`, `dim ker(ε_{S_2}) = 1`.

4. **Family 4 — `8`-dimensional `4`-vertex radical-square-zero algebra `B_8` realizing `2`-term presilting `Λ_k(u_{−1})` (Theorem 4(4)):**
   On `B_8 = k(1 \xrightarrow{a} 2 \xrightarrow{u} 3 \xrightarrow{b} 4, 1 \xrightarrow{c} 4) / (a u, u b)` (`dim B_8 = 8`), QPA confirms across `ℚ`, `𝔽₂`, and `𝔽₃` that `gldim(B_8) = 3`, `Loewy length = 2`, and the `2`-term projective complex `X_0 = (P_2 ⊕ P_4 → P_1 ⊕ P_3)` in cohomological degrees `[−1, 0]` has `dim H^{−1}(X_0) = 1` (`≅ S_3`), `dim H^0(X_0) = 3` (`M = H^0(X_0)` indecomposable, nonprojective, and `τ`-rigid with `dim τ M = 3` and `Hom_{B_8}(M, τ M) = 0`), Hom-cochain dimensions `(1, 4, 3)` in degrees `(−1, 0, +1)`, and derived endomorphism cohomology `dim H^n RHom_{B_8}(X_0, X_0) = (1, 1, 0, 0, 0)` for `n ∈ {−1, 0, 1, 2, 3}` (`χ_{B_8}(X_0, X_0) = 0`).

## 2. Mathematical conventions and encodings

- The proof note uses finite-dimensional left modules.
- In Families 1 and 2, paper left `A`-modules are encoded as QPA right `A^{op}`-modules with row matrix actions and path multiplication in traversal order. Integral split Gabriel presentations (`rad / rad^2` and path-evaluation kernels) are extracted from the integral `1`-step shortening multiplication tables so the identical bound quiver is instantiated in QPA over `ℚ`, `𝔽₂`, and `𝔽₃`, and cross-checked over `𝔽₂` and `𝔽₃` against QPA's native `StructureConstantsAlgebra.as_quiver_algebra()`.
- In Families 3 and 4, calculations run directly on QPA's native `Hom`-finite right module categories `mod(B_3)` and `mod(B_8)` using `MatrixModule`, `ModuleHomomorphism`, and `ModuleComplex`.

## 3. Program, invocation, environment, and output artifact

- **Script:** `experiments/auslander-reiten-counterexample/verify_serre_returning_orbits_q06.py`
- **Invocation (from repository root):**
  ```bash
  uv run python experiments/auslander-reiten-counterexample/verify_serre_returning_orbits_q06.py
  ```
- **Deterministic execution:** fully deterministic (zero randomness or heuristic sampling); runtime `0.080s`.
- **Engine and environment:** `qpa-rust 0.2.1` (`import qpa`), Python `3.12.11`, Linux WSL2 `x86_64`.
- **Local machine-readable output (`data/` is git-ignored):**
  - Path: `data/auslander-reiten-counterexample/serre-returning-orbits-q06.json`
  - Size: `27,701` bytes
  - SHA-256: `31cbc2782a94b820b62e7ab747c69e797379f3bb5bcdda77e7813f7198fb81f0`
