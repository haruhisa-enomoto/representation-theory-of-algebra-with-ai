# extended_mesh_battery_v2 — S1 constant pinned at ℓ(top u); branch law confirmed; v ≤ 2 equality refuted

- Script: `experiments/bh-campaign/extended_mesh_battery_v2.py` (uses the
  promoted `lib/python/subcat/armesh.py`; unit test
  `lib/python/subcat/test_armesh.py`)
- Command: `uv run python experiments/bh-campaign/extended_mesh_battery_v2.py`
  (repo root, 2026-07-12)
- Data: `data/bh-campaign/extended_mesh_battery_v2.json`
- Program notes: `2026-07-12-2358-claude-s2-correction-branch-law.md`,
  `2026-07-13-0005-claude-species-laws-consolidated.md`

Conventions as in `results/bh-campaign/chain_inequality_v1.md`; per-(P,u)
internal chain lists printed by the script.

| tag | n | v | Q1 | a(A) | B | pp | int_epi | int_mono | dyp | inp | U3 | Δ3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| diamond3 | 22 | 5 | 6 | 4 | 3 | 6 | 3 | 0 | 3 | 3 | 0 | 8 |
| d5_sink | — | — | — | — | — | — | — | — | — | — | — | CAPPED (rep-infinite) |
| comm_square_tail | 18 | 5 | 5 | 4 | 3 | 2 | 3 | 0 | 1 | 1 | 2 | 4 |
| nak3c5 | 15 | 3 | 3 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 3 | 0 |
| v2_bislack3 | 14 | 2 | 3 | 2 | 2 | 0 | 1 | 2 | 0 | 1 | 1 | 1 |

## Findings

1. **S1 constant pinned**: diamond3's non-local radical summand
   (`u = rad P_0`, top of length 3) carries EXACTLY 3 = ℓ(top u) internal
   chains — refutes 2(ℓ−1) = 4 as the sharp value (they coincide at
   ℓ = 2, which the previous 4 witnesses all had). Sharp conjectured law:
   `#internal chains at non-local (P,u) ≤ ℓ(top u)`; since
   `ℓ ≤ 2(ℓ−1)` for ℓ ≥ 2, the weaker bound and the Δ₃ assembly
   arithmetic survive unchanged.
2. **Branch law (S2′) holds throughout**: every local u in the battery
   carries ≤ ℓ(top rad u) internal epi chains (nak3c5, comm_square_tail,
   incl. a radical summand SHARED by two projectives carrying one chain
   for each).
3. **v ≤ 2 ⟹ a₃ = a_{n−3} is REFUTED**: v2_bislack3 (v = 2, slack 1)
   has Δ₃ = 1 (BH holds). The v = 2 residual case of the assembly is a
   genuine inequality case, not an equality law.
4. d5_sink (four arms into a sink = 4-subspace quiver) is rep-infinite —
   consistent with rep-finiteness bounding shared-radical multiplicity.
5. All structural checks (F2, FC2, PP-law, full-profile BH) pass on the
   four rep-finite algebras.
