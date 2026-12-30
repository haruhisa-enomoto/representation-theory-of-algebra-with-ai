# Global irreducibles of PT(A): exact verification

Generated: 2026-07-12T18:50:08+09:00

Exact command: `bash tools/uv-run python experiments/pretorsion-partner/pretorsion_global_irreducibles_probe.py`

Verified in every stored complete census (GF(2)):
JI(PT) = {(Gen M, mod A)} u {(psi(F),F) : F copoint of L_S};
MI(PT) = {(mod A, Cogen M)} u {(T,phi(T)) : T copoint of L_Q};
every lower cover of (psi(F),F) has first coordinate psi(F).

| case | pairs | #ind | JI = ind + copoints(L_S) | MI = ind + copoints(L_Q) |
|---|---:|---:|---|---|
| A2_hereditary | 17 | 3 | 6 = 3 + 3 | 6 = 3 + 3 |
| A3_linear_hereditary | 155 | 6 | 12 = 6 + 6 | 12 = 6 + 6 |
| A3_linear_rad2 | 91 | 5 | 10 = 5 + 5 | 10 = 5 + 5 |
| A3_fork_hereditary | 163 | 6 | 13 = 6 + 7 | 12 = 6 + 6 |
| lollipop_rad3 | 91 | 7 | 14 = 7 + 7 | 16 = 7 + 9 |
| A4_linear_hereditary | 2073 | 10 | 20 = 10 + 10 | 20 = 10 + 10 |
| A4_alternating_hereditary | 2441 | 10 | 22 = 10 + 12 | 22 = 10 + 12 |
| A4_one_flip_hereditary | 2297 | 10 | 20 = 10 + 10 | 22 = 10 + 12 |
| commutative_square | 3325 | 11 | 23 = 11 + 12 | 23 = 11 + 12 |
| A5_linear_hereditary | 38227 | 15 | 30 = 15 + 15 | 30 = 15 + 15 |
| D4_0in_hereditary | 6305 | 12 | 31 = 12 + 19 | 26 = 12 + 14 |
| D4_1in_hereditary | 5353 | 12 | 27 = 12 + 15 | 25 = 12 + 13 |
| D4_2in_hereditary | 5353 | 12 | 25 = 12 + 13 | 27 = 12 + 15 |
| D4_3in_hereditary | 6305 | 12 | 26 = 12 + 14 | 31 = 12 + 19 |
