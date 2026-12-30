# Three-geometry interaction probe (L_Q, L_S, L_I)

Script: `experiments/image-closed/li_three_geometry_interaction.py`
Command: `bash tools/uv-run python experiments/image-closed/li_three_geometry_interaction.py`
Date: 2026-07-16

Conventions: see script docstring (printed in full in the JSON).

| case | n | LQ/LS/LI | K1 | K2 | K3 | K4 up/low/surv | mu sub/max | K5 | Gq/Gs/Gh acyclic | K7 shuffle | cdim q/s/h | Car q/s/h |
|---|---|---|---|---|---|---|---|---|---|---|---
| A2_linear | 3 | 6/6/8 | yes | yes | yes | yes/yes/yes | yes/yes | yes | True/True/True | all-shuffle | 2/2/3 | 1/1/0 |
| A3_linear | 6 | 24/24/56 | yes | yes | yes | yes/yes/yes | yes/yes | yes | True/True/True | all-shuffle | 3/3/5 | 1/1/2 |
| A3_sink | 6 | 24/24/64 | yes | yes | yes | yes/yes/yes | yes/NO | yes | True/True/True | all-shuffle | 3/4/6 | 2/1/0 |
| A3_source | 6 | 24/24/64 | yes | yes | yes | yes/yes/yes | yes/NO | yes | True/True/True | all-shuffle | 4/3/6 | 1/2/0 |
| A4_linear | 10 | 120/120/608 | yes | yes | yes | yes/yes/yes | yes/yes | yes | True/True/True | CE! | 4/4/7 | 1/1/2 |
| A4_sink3 | 10 | 120/120/784 | yes | yes | yes | yes/yes/yes | yes/NO | yes | True/True/True | CE! | 4/5/8 | 2/1/3 |
| A4_zigzag | 10 | 120/120/880 | yes | yes | yes | yes/yes/yes | yes/NO | yes | True/True/True | no CE found | 5/5/10 | 2/2/4 |
| loop_x3 | 3 | 4/4/4 | yes | yes | yes | yes/yes/yes | yes/yes | yes | True/True/True | all-shuffle | 1/1/1 | 1/1/1 |
| nakayama_lin_n3_r2 | 5 | 18/18/28 | yes | yes | yes | yes/yes/yes | yes/yes | yes | True/True/True | all-shuffle | 3/3/4 | 1/1/2 |
| nakayama_cyc_n3_r2 | 6 | 27/27/45 | yes | yes | yes | yes/yes/yes | yes/yes | yes | True/True/True | CE! | 3/3/6 | 1/1/2 |
| nakayama_cyc_n3_r3 | 9 | 64/64/178 | yes | yes | yes | yes/yes/yes | yes/yes | yes | True/True/True | CE! | 3/3/6 | 1/1/2 |
| looptrap_r2 | 5 | 12/12/20 | yes | yes | yes | yes/yes/yes | yes/NO | yes | True/True/True | CE! | 2/3/4 | 2/1/1 |
| looptrap_r3 | 7 | 20/20/40 | yes | yes | yes | yes/yes/yes | yes/NO | yes | False/True/True | CE! | 2/3/4 | 2/1/2 |
| looptrap_r4 | 9 | 30/30/70 | yes | yes | yes | yes/yes/yes | yes/NO | yes | False/True/False | CE! | 2/3/4 | 2/1/2 |
| looptrap_r5 | 11 | 42/42/112 | yes | yes | yes | yes/yes/yes | yes/NO | yes | False/True/False | CE! | 2/3/4 | 2/1/2 |
| d4_subspace | 12 | 192/192/2816 | yes | yes | yes | yes/yes/yes | yes/NO | yes | True/True/False | no CE found | 7/6/13 | 3/2/5 |
| two_socket_trap | 11 | 96/96/736 | yes | yes | yes | yes/yes/yes | yes/NO | yes | True/True/False | CE! | 6/5/11 | 3/2/5 |

Minimal-section monotonicity and LM-chain SS flags per case are in the JSON payload.
