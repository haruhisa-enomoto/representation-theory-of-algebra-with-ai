# Orbit-graded faithful identity: tau-orbit content of both faithful strata

Script: `experiments/faithful-coefficient/faithful_orbit_graded_qpa.py`
Date: 2026-07-11T15:28:43+09:00
Field: GF(2). Right modules; Q-side trace closure, S-side reject closure,
both strata and the tau-orbits on ONE module list per algebra (no cross-
list identification). gamma(C) = per-orbit element counts of a faithful
closed set C. Scope: exactly the listed algebras.
Command: `bash tools/uv-run python experiments/faithful-coefficient/faithful_orbit_graded_qpa.py --cases lollipop_r3 A3_zigzag --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/e28c3892-ca4b-4200-9a2f-dd033a873ab6/scratchpad/og_anchor.json && bash tools/uv-run python experiments/faithful-coefficient/faithful_orbit_graded_qpa.py --cases D4_hereditary comm_square loop_two_exits star_tail bowtie string_cycle_beta_delta res7_k2 nak_A4_rad2 --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/e28c3892-ca4b-4200-9a2f-dd033a873ab6/scratchpad/og_batch1.json && bash tools/uv-run python experiments/faithful-coefficient/faithful_orbit_graded_qpa.py --cases Auslander_kx3 A4_linear A5_linear A4_zigzag D5_hereditary crossing --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/e28c3892-ca4b-4200-9a2f-dd033a873ab6/scratchpad/og_batch2.json && bash tools/uv-run python experiments/faithful-coefficient/faithful_orbit_graded_qpa.py --cases nak_A5_rad3 comm_square_tail crossing_tail sb_cycle_pendant --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/e28c3892-ca4b-4200-9a2f-dd033a873ab6/scratchpad/og_robust.json && bash tools/uv-run python experiments/faithful-coefficient/faithful_orbit_graded_qpa.py --cases comm_square_tail2 grid_2x3 crossing_two_tails --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/e28c3892-ca4b-4200-9a2f-dd033a873ab6/scratchpad/og_mixers.json`

| case | n | m | strata Q/S | F_Q=F_S | level0 gamma | full gamma | breaking ranks |
|---|---|---|---|---|---|---|---|
| A3_zigzag | 6 | 3 | 8/8 | yes | yes | yes | - |
| D4_hereditary | 12 | 4 | 104/104 | yes | yes | *** NO *** | [7, 8, 9] |
| comm_square | 11 | 5 | 24/24 | yes | yes | yes | - |
| lollipop_r3 | 7 | 4 | 6/6 | yes | yes | yes | - |
| loop_two_exits | 11 | 4 | 52/52 | yes | yes | *** NO *** | [7, 8] |
| star_tail | 14 | 6 | 104/104 | yes | yes | *** NO *** | [9, 10, 11] |
| bowtie | 11 | 7 | 6/6 | yes | yes | yes | - |
| string_cycle_beta_delta | 11 | 4 | 36/36 | yes | yes | *** NO *** | [6, 7, 8] |
| Auslander_kx3 | 21 | 7 | 81/81 | yes | yes | yes | - |
| A4_linear | 10 | 4 | 24/24 | yes | yes | yes | - |
| A5_linear | 15 | 5 | 120/120 | yes | yes | yes | - |
| A4_zigzag | 10 | 4 | 44/44 | yes | yes | yes | - |
| nak_A4_rad2 | 7 | 6 | 2/2 | yes | yes | yes | - |
| D5_hereditary | 20 | 5 | 1176/1176 | yes | yes | *** NO *** | [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17] |
| crossing | 13 | 7 | 24/24 | yes | yes | yes | - |
| res7_k2 | 6 | 6 | 1/1 | yes | yes | yes | - |
| nak_A5_rad3 | 12 | 9 | 6/6 | yes | yes | yes | - |
| comm_square_tail | 18 | 6 | 192/192 | yes | *** NO *** | *** NO *** | [6, 7, 8, 9, 10, 11, 12, 13, 14, 15] |
| crossing_tail | 18 | 8 | 120/120 | yes | *** NO *** | *** NO *** | [8, 9, 10, 11, 12, 13, 14, 15] |
| sb_cycle_pendant | 10 | 7 | 6/6 | yes | yes | yes | - |
| comm_square_tail2 | 27 | 7 | 1920/1920 | yes | *** NO *** | *** NO *** | [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24] |
| grid_2x3 | 29 | 9 | 1920/1920 | yes | yes | yes | - |
| crossing_two_tails | 24 | 9 | 720/720 | yes | *** NO *** | *** NO *** | [9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21] |

level0 gamma = orbit content of the minimal faithful cores agrees;
full gamma = multisets of orbit-content vectors of the two strata agree
(the orbit-graded faithful identity). Full per-vector data in the JSON.
