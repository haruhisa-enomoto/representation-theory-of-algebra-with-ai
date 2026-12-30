# Partner lattices and pair-poset invariants

Generated: 2026-07-11T17:07:42+09:00
Inputs: data/pretorsion_residual_qpa.json, data/pretorsion_residual_qpa_a5_linear.json, data/pretorsion-partner/pretorsion_census_dynkin_d.json

Section A: partner lattice P_T per fixed T (see script docstring).

| case | #T | analyzed | all lattices | distributive | graded | max size |
|---|---:|---:|---|---:|---:|---:|
| A2_hereditary | 6 | 6 | yes | 6/6 | 6/6 | 6 |
| A3_linear_hereditary | 24 | 24 | yes | 24/24 | 24/24 | 24 |
| A3_linear_rad2 | 18 | 18 | yes | 18/18 | 18/18 | 18 |
| A3_fork_hereditary | 24 | 24 | yes | 20/24 | 24/24 | 24 |
| lollipop_rad3 | 20 | 20 | yes | 20/20 | 20/20 | 20 |
| A4_linear_hereditary | 120 | 120 | yes | 120/120 | 120/120 | 120 |
| A4_alternating_hereditary | 120 | 120 | yes | 92/120 | 120/120 | 120 |
| A4_one_flip_hereditary | 120 | 120 | yes | 120/120 | 120/120 | 120 |
| commutative_square | 168 | 168 | yes | 120/168 | 168/168 | 168 |
| A5_linear_hereditary | 720 | 715 | yes | 715/715 | 715/715 | 384 |
| D4_0in_hereditary | 192 | 192 | yes | 96/192 | 192/192 | 192 |
| D4_1in_hereditary | 192 | 192 | yes | 140/192 | 192/192 | 192 |
| D4_2in_hereditary | 192 | 192 | yes | 168/192 | 192/192 | 192 |
| D4_3in_hereditary | 192 | 192 | yes | 176/192 | 192/192 | 192 |

Section C: the pair-poset PT(A).

| case | #PT | lattice | height | graded | #JI | #MI | 2·indecs | distrib | modular | SD∧ | SD∨ | mode |
|---|---:|---|---:|---|---:|---:|---:|---|---|---|---|---|
| A2_hereditary | 17 | yes | 6 | no | 6 | 6 | 6 | no | no | yes | yes | full |
| A3_linear_hereditary | 155 | yes | 12 | no | 12 | 12 | 12 | no | no | yes | yes | full |
| A3_linear_rad2 | 91 | yes | 10 | no | 10 | 10 | 10 | no | no | yes | yes | full |
| A3_fork_hereditary | 163 | yes | 12 | no | 13 | 12 | 12 | no | no | yes | no | full |
| lollipop_rad3 | 91 | yes | 14 | no | 14 | 16 | 14 | no | no | no | yes | full |
| A4_linear_hereditary | 2073 | yes | 20 | no | 20 | 20 | 20 | no | no | yes | yes | sampled_200000 |
| A4_alternating_hereditary | 2441 | yes | 20 | no | 22 | 22 | 20 | no | no | no | no | sampled_200000 |
| A4_one_flip_hereditary | 2297 | yes | 20 | no | 20 | 22 | 20 | no | no | no | yes | sampled_200000 |
| commutative_square | 3325 | yes | 22 | no | 23 | 23 | 22 | no | no | no | no | sampled_200000 |
| A5_linear_hereditary | - | skipped | | | | | | | | | | |
| D4_0in_hereditary | 6305 | yes | 24 | no | 31 | 26 | 24 | no | no | no | no | sampled_200000 |
| D4_1in_hereditary | 5353 | yes | 24 | no | 27 | 25 | 24 | no | no | no | no | sampled_200000 |
| D4_2in_hereditary | 5353 | yes | 24 | no | 25 | 27 | 24 | no | no | no | no | sampled_200000 |
| D4_3in_hereditary | 6305 | yes | 24 | no | 26 | 31 | 24 | no | no | no | no | sampled_200000 |

ORT tables and full distributions: `data/pretorsion-partner/pretorsion_partner_poset_probe.json`.
