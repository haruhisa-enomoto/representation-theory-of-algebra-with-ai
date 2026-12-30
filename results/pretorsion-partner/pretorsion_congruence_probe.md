# Congruence lattices of PT(A): exploratory data

Generated: 2026-07-12T19:59:54+09:00

Exact command: `bash tools/uv-run python experiments/pretorsion-partner/pretorsion_congruence_probe.py` (cases: A2_hereditary A3_linear_hereditary A3_linear_rad2 A3_fork_hereditary lollipop_rad3)

| case | #JIcon PT = LQ + LS | anchoring (low/up/both/neither) | Con PT | Con LQ x Con LS |
|---|---|---|---:|---:|
| A2_hereditary | 6 = 3 + 3 | 3/3/0/0 | 28 | 64 |
| A3_linear_hereditary | 12 = 6 + 6 | 6/6/0/0 | 244 | 4096 |
| A3_linear_rad2 | 10 = 5 + 5 | 5/5/0/0 | 196 | 1024 |
| A3_fork_hereditary | 12 = 6 + 6 | 6/6/0/0 | 280 | 2560 |
| lollipop_rad3 | 14 = 7 + 7 | 7/7/0/0 | 512 | 5632 |

Every join-irreducible congruence of PT(A) is witnessed on
exactly one boundary; counts split as #JIcon(L_Q) + #JIcon(L_S);
|Con(PT)| < |Con(L_Q)| x |Con(L_S)| in every case (cross-forcing).
Signed-label checks (Theorems C/E of the 21:10 note): every cover
changes one coordinate and the middle by one indecomposable; the
principal congruence depends only on the signed label (+M / -M);
all 2#ind labels occur and give pairwise distinct congruences.
Scope: the listed cases only (small complete censuses).
