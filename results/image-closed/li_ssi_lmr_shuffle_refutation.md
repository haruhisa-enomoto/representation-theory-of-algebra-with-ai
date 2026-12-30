# Refutation certificates: SS-I, SS-I', LM-R, shuffle Q1

Script: `experiments/image-closed/li_ssi_lmr_shuffle_refutation.py`
Date: 2026-07-16

- **W1 (SS-I refuted).** `L_I(looptrap_r4)` has 30 left-modular elements out of 70 and **no** left-modular maximal chain (exact search over cover chains).

- **W2 (LM-R refuted).** `Z_2 = mod(Λ₄/rad²)` is image-closed but not left-modular in `L_I(looptrap_r4)`: with `x = {S_v, M_ρ¹, M_ρ², N₃}` and `y = x ∪ {N₂}`, `(x ∨ Z₂) ∧ y = y` while `x ∨ (Z₂ ∧ y) = x`. `Z_1` and `Z_3` are left-modular there.

- **W3.** `Γ_h` 2-cycles: `N₁ ⇄ N₂` (looptrap_r4) and `X_02 ⇄ H` (hereditary D4 subspace).  For D4, `L_Q` and `L_S` are supersolvable by direct LM-chain computation, so supersolvability of both constituents does not pass to the join geometry `L_I`.

- **W4 (Q1 refuted, looptrap_r2).** The basic-word word `S_u, N_1, M_rho1, S_v, M_a` of `L_I` admits no deletion-reason 2-coloring (32 colorings checked exhaustively).
- **W5 (Q1 refuted, nakayama_cyc_n3_r2).** The basic-word word `M(1,2), M(1,1), M(2,1), M(2,2), M(3,1), M(3,2)` of `L_I` admits no deletion-reason 2-coloring (64 colorings checked exhaustively).
- **W6 (Q1 refuted, A4_linear).** The basic-word prefix `M[1,3], M[2,3], M[2,4], M[4,4], M[2,2]` of `L_I` admits no deletion-reason 2-coloring (32 colorings checked exhaustively).
