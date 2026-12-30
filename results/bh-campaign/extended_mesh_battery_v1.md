# extended_mesh_battery_v1 — six new algebras: PP-law confirmed at r_u = 3; global INT-law REFUTED (v2_bislack); species taxonomy

- Script: `experiments/bh-campaign/extended_mesh_battery.py`
- Command: `uv run python experiments/bh-campaign/extended_mesh_battery.py`
  (repo root, 2026-07-12, WSL; GAP/QPA GF(2) mesh extraction + Rust
  profiler via `subcat`)
- Data: `data/bh-campaign/extended_mesh_battery_v1.json` (configs, mesh
  with module lengths, profiles, strata triples, checks)
- Program notes: `threads/bh-campaign/notes/2026-07-12-2050-claude-pp-law-and-assembly.md`
  (statements under test),
  `threads/bh-campaign/notes/2026-07-12-2135-claude-int-refuted-species-taxonomy.md`
  (findings record).

Conventions as in `results/bh-campaign/chain_inequality_v1.md`; internal
chains split epi/mono by total length (`len u > len m` ⟺ epi). New configs
chosen to stress specific predictions; all six rep-finite (engine-verified).

| tag | n | v | Q1 | a(A) | B | pp | int_epi | int_mono | dyp | inp | U3 | slack | Δ3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a4_branch | 10 | 4 | 3 | 3 | 3 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| d4_sink | 12 | 4 | 3 | 3 | 3 | 6 | 0 | 0 | 3 | 3 | 0 | 0 | 0 |
| a5_line | 15 | 5 | 4 | 4 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| nak3c4 | 12 | 3 | 3 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| nak2c4 | 8 | 2 | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| v2_bislack | 9 | 2 | 3 | 2 | 1 | 0 | 2 | 1 | 0 | 1 | 0 | 1 | 0 |

## Findings

1. **Five hand predictions confirmed exactly**: d4_sink realizes PP-law
   equality with a triply-shared radical summand (pp = 6 = dyp 3 + inp 3);
   a4_branch's branching uniserial `[1/3/4]` is matched by exactly one epi
   chain; a5_line/nak3c4/nak2c4 have `int_epi = U_3` on the nose, B and
   injectivity boundary effects as predicted.
2. **Global INT-law (`Ch_int ≤ U_3 + 2(|Q1|−a(A))`) is REFUTED** by
   v2_bislack (3 > 2), and so is the epi↔U_3 dichotomy (2 epi chains,
   U_3 = 0): the two epi chains sit at the NON-LOCAL radical summand, and
   the mono chain sits at a SIMPLE summand and consumes the in-pair.
   The correct species invariant is local/non-local (and length) of `u`,
   not epi/mono.
3. **BH holds on all six** (full profile), with `Δ₃ = 0` exactly —
   including v2_bislack, the first data point in the `v = 2` + slack
   residual case, where every budget slot (in-pair, slack·(v−1), out-pair
   surplus) is consumed exactly.
4. Non-local summand law stays perfect: exactly `2(ℓ(top u) − 1)` chains
   per non-local `u` — now 4/4 witnesses (comm_square, poset_n5_a/b,
   v2_bislack).
