# Weak-OP faithful-filter probe

Date: 2026-07-11 16:56 JST

Script: `experiments/op-invariance/weakop_faithful_filter_probe.py`

Command: `bash tools/uv-run python experiments/op-invariance/weakop_faithful_filter_probe.py`

Conventions: right modules over GF(2); Q side = quotients of direct
sums via trace spans; S side = joint-kernel rejects; faithful filter =
closed sets containing cl_Q(inj) resp. cl_S(proj) (faithful normal
form). Scope: exactly the battery cases listed below (FL1 case library
+ opposite lollipop); flags = saturated chains core -> ind A within
the filter.

| case | n | core | #F_Q = #F_S | profile | phi bij | psi bij | f1 | f2 | flags Q/S |
|---|---:|---:|---|---|---|---|---|---|---|
| A3_zigzag | 6 | 3 | 8 = 8: True | True | True | True | True | True | 6 / 6 |
| D4_hereditary | 12 | 4 | 104 = 104: True | True | False | False | False | False | 4032 / 3360 |
| comm_square | 11 | 5 | 24 = 24: True | True | False | False | True | True | 60 / 60 |
| comm_square_tail | 18 | 6 | 192 = 192: True | True | False | False | False | False | 109560 / 110880 |
| crossing | 13 | 7 | 24 = 24: True | True | False | False | True | True | 60 / 60 |
| crossing_tail | 18 | 8 | 120 = 120: True | True | False | False | False | False | 12600 / 12600 |
| lollipop_r3 | 7 | 4 | 6 = 6: True | True | False | False | True | True | 3 / 3 |
| lollipop_op | 7 | 4 | 6 = 6: True | True | False | False | True | True | 3 / 3 |
| loop_two_exits | 11 | 4 | 52 = 52: True | True | False | False | False | False | 504 / 420 |
| star_tail | 14 | 6 | 104 = 104: True | True | False | False | False | False | 4032 / 3360 |
| bowtie | 11 | 7 | 6 = 6: True | True | False | False | True | True | 2 / 2 |
| string_cycle_beta_delta | 11 | 4 | 36 = 36: True | True | False | False | False | False | 210 / 168 |
| Auslander_kx3 | 21 | 7 | 81 = 81: True | True | False | False | True | True | 13728 / 13728 |
| res7_k2 | 6 | 6 | 1 = 1: True | True | True | True | True | True | 1 / 1 |
| nak_A5_rad3 | 12 | 9 | 6 = 6: True | True | False | False | True | True | 3 / 3 |
| sb_cycle_pendant | 10 | 7 | 6 = 6: True | True | False | False | True | True | 3 / 3 |
| A4_zigzag | 10 | 4 | 44 = 44: True | True | False | False | True | True | 270 / 270 |
| D5_hereditary | 20 | 5 | 1176 = 1176: True | True | False | False | False | False | 169729560 / 90088380 |

Findings: counts and rank profiles agree everywhere; cover (f1),
two-step (f2), and flag data differ on D4_hereditary, D5_hereditary,
loop_two_exits, star_tail, string_cycle_beta_delta, comm_square_tail,
crossing_tail(f1/f2) — so the faithful filters are not
poset-isomorphic, and both tau-shift-close candidate bijections fail
in general. See note
`threads/op-invariance/notes/2026-07-11-1701-weak-op-hereditary-theorem.md`.
