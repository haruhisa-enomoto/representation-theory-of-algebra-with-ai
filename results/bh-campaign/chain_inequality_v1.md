# chain_inequality_v1 — sharp (†) refuted; Δ₃ identity validated; battery BH/U pass

- Script: `experiments/bh-campaign/chain_inequality_check.py`
- Command: `uv run python experiments/bh-campaign/chain_inequality_check.py`
  (run from repo root, 2026-07-12, WSL; GAP/QPA + Rust `op_profile` via
  `subcat.nonsb_op_test.profiles`)
- Data: `data/bh-campaign/chain_inequality_v1.json`
- Source battery: `data/op-invariance/ladder_law_full_verification_v1.json`
  (16 algebras, mesh data + configs)
- Program notes:
  `threads/bh-campaign/notes/2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md`
  (defines (†), Δ₃),
  `threads/bh-campaign/notes/2026-07-12-1950-claude-dagger-refuted.md`
  (findings record).

Conventions: right modules; `C` quotient-closed iff `ind Fac(add C) = C`
(quotients of direct sums); profile `a_k` = #closed sets of size `k`,
`n = |ind A|`; BH at level `k` means `a_k ≥ a_{n−k}`; mesh statistics
0-based QPA knitting order, adjacency counts deduplicated (trivial
valuation). `v` = #simples, `|Q1|` = #quiver arrows, `a(A)` = proj→nonproj
AR adjacencies, `d_y` = #projective AR-in-neighbours of nonprojective `y`,
`d(P)` = #nonprojective AR-out-neighbours of projective `P`,
`Ch` = chord-free chains `(P; y→z)`, `B = Σ_{P∈P∖I} d(P)`,
`U_3` = #uniserial length-3 modules (extracted by inverting the audited
rank-3 formula on the true `a_3`),
`(†): Ch ≤ Σ_x C(in_x,2) + Σ_y C(d_y,2) + U_3 + B`,
`Δ₃ = a_3 − a_{n−3}`.

## Results (all 16 battery algebras)

Checks F2, FC2, FC3 (level-2/corank-2/corank-3 closed formulas vs true
profiles), DELTA3 (exact difference identity), OUTPAIR_DOM
(`Σ C(d(P),2) ≤ Σ C(out,2)`), U3_nonneg, BH_full, U_full (full-profile
bottom-heaviness and unimodality): **pass 16/16, both-side agreement at the
four extreme levels asserted**.

| tag | n | v | Q1 | a(A) | Ch | U3 | B | (†) rhs | (†) slack | Δ₃ |
|---|---|---|---|---|---|---|---|---|---|---|
| A3_fork | 6 | 3 | 2 | 2 | 4 | 0 | 2 | 4 | 0 | 0 |
| A3_line | 6 | 3 | 2 | 2 | 2 | 1 | 1 | 2 | 0 | 0 |
| A3_rad2 | 5 | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| D4_star | 12 | 4 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 |
| lollipop_dual | 7 | 2 | 2 | 2 | 3 | 1 | 2 | 3 | 0 | 0 |
| crossing | 13 | 5 | 4 | 4 | 4 | 2 | 2 | 5 | 1 | 1 |
| kx4 | 4 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 0 |
| kx5 | 5 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 0 |
| nak2c3 | 6 | 2 | 2 | 2 | 2 | 2 | 0 | 2 | 0 | 0 |
| loop_two_exits | 11 | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 |
| comm_square | 11 | 4 | 4 | 3 | 6 | 0 | 2 | 4 | **−2** | 2 |
| A4_line | 10 | 4 | 3 | 3 | 4 | 2 | 2 | 4 | 0 | 0 |
| A4_mixed | 10 | 4 | 3 | 3 | 5 | 0 | 3 | 5 | 0 | 0 |
| A5_zigzag | 15 | 5 | 4 | 4 | 8 | 0 | 4 | 8 | 0 | 0 |
| poset_n5_a | 18 | 5 | 5 | 4 | 8 | 0 | 4 | 6 | **−2** | 4 |
| poset_n5_b | 19 | 5 | 5 | 4 | 8 | 1 | 4 | 7 | **−1** | 4 |

## Findings

1. **Sharp (†) is REFUTED**: fails exactly on the three algebras with
   level-2 slack `|Q1| − a(A) = 1` (comm_square, poset_n5_a, poset_n5_b).
2. **BH at level 3 holds on the whole battery** (Δ₃ ≥ 0 with the exact
   decomposition `Δ₃ = (|Q1|−a(A))(v−1) + [ΣC(out,2)−ΣC(d(P),2)] + (†)slack`
   verified numerically, 16/16).
3. On 12 of the 13 level-2-tight algebras (†) holds with **equality**
   (crossing is the sole exception, slack +1) — evidence for an exact
   transport `Ch − B ↔ in-pairs ⊔ d_y-pairs ⊔ uniserial-3s` with a
   trackable defect.
4. Empirical sharper law on this scope:
   `Ch − B − [ΣC(in,2) + ΣC(d_y,2) + U_3] ≤ 2·(|Q1| − a(A))`.
5. New BH/unimodality data points beyond ledger row 4 populations:
   the two poset incidence algebras (n = 18, 19), A4_mixed, A5_zigzag,
   crossing — zero failures.
