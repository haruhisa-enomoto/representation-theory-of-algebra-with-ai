# chain_strata_v1 — chain strata vs budget slots; PP-law and INT-law verified

- Script: `experiments/bh-campaign/chain_strata.py`
- Command: `uv run python experiments/bh-campaign/chain_strata.py` (repo
  root, 2026-07-12; pure post-processing of two committed data files — no
  GAP)
- Data: `data/bh-campaign/chain_strata_v1.json` (includes the full triple
  lists per stratum)
- Inputs: `data/op-invariance/ladder_law_full_verification_v1.json`,
  `data/bh-campaign/chain_inequality_v1.json`
- Program notes: `threads/bh-campaign/notes/2026-07-12-2000-claude-chain-transport-bijection.md`
  (bijection), `threads/bh-campaign/notes/2026-07-12-2050-claude-pp-law-and-assembly.md`
  (PP-law theorem + assembly).

Conventions as in `results/bh-campaign/chain_inequality_v1.md`. Strata of
the transport triples `(P,u,m)`: `bad` (m = P), `pp` (m projective ≠ P),
`int` (m nonprojective). Budgets: `dyp = Σ_y C(d_y,2)`,
`inp = Σ_x C(in_x,2)`, `U3`, `slack = (|Q1|−a(A))(v−1)`,
`outsur = ΣC(out,2) − ΣC(d(P),2)`.

| tag | Ch | B | pp | int | dyp | inp | U3 | slack | outsur |
|---|---|---|---|---|---|---|---|---|---|
| A3_fork | 4 | 2 | 2 | 0 | 1 | 1 | 0 | 0 | 0 |
| A3_line | 2 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| A3_rad2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D4_star | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| lollipop_dual | 3 | 2 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| crossing | 4 | 2 | 0 | 2 | 0 | 1 | 2 | 0 | 0 |
| kx4 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| kx5 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| nak2c3 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 |
| loop_two_exits | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| comm_square | 6 | 2 | 2 | 2 | 1 | 1 | 0 | 3 | 1 |
| A4_line | 4 | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 0 |
| A4_mixed | 5 | 3 | 2 | 0 | 1 | 1 | 0 | 0 | 0 |
| A5_zigzag | 8 | 4 | 4 | 0 | 2 | 2 | 0 | 0 | 0 |
| poset_n5_a | 8 | 4 | 2 | 2 | 1 | 1 | 0 | 4 | 2 |
| poset_n5_b | 8 | 4 | 2 | 2 | 1 | 1 | 1 | 4 | 1 |

## Findings

1. **PP-law `Ch_pp ≤ dyp + inp`: holds 16/16**, with equality on all 15
   algebras except crossing (0 < 1: its single in-pair is never activated —
   `dyp = 0`, no two projectives share a radical summand).
2. **INT-law `Ch_int ≤ U3 + 2(|Q1| − a(A))`: holds 16/16**, with
   `Ch_int = U3` exactly on every level-2-tight algebra, and excess
   2, 2, 1 ≤ 2 on the three slack algebras (tight twice).
3. **Localization of the excess**: in each slack algebra, ALL excess
   internal chains sit at a single pair `(P, u)` with `u` the (unique)
   slack-carrying radical summand, with exactly 2 targets `m`
   (triple lists in the JSON: comm_square `(0,9,·)`; poset_n5_a `(0,13,·)`;
   poset_n5_b `(0,14,·)`). Per-pair pattern across all 16 algebras:
   `#internal chains at (P,u) ≤ ℓ(top u)`-consistent (local `u` carries
   ≤ 1).
4. Crossing's `Δ₃ = 1` is exactly the unactivated in-pair of finding 1 —
   the first structural account of its level-3 palindromy failure.
