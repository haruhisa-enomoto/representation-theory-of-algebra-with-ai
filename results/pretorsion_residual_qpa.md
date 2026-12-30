# Pretorsion theories versus residual pairs (QPA audit)

Generated: 2026-07-10T22:57:07+09:00

The algebraic and module-theoretic data are computed by QPA over GF(2).
Python only parses masks and forms the aggregate counts below.

| case | indecs | Q classes | S classes | pretorsion | nonclassical | stable | stable + pretorsion | stable + pretorsion with overlap | partner meets T/F | image phi | principal partner sets? | rad2 head-tail PT? |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---|
| A2_hereditary | 3 | 6 | 6 | 17 | 4 | 5 | 5 | 0 | yes/yes | 5 | no | yes |
| A3_linear_hereditary | 6 | 24 | 24 | 155 | 87 | 14 | 14 | 0 | yes/yes | 15 | no | n/a |
| A3_linear_rad2 | 5 | 18 | 18 | 91 | 39 | 13 | 12 | 0 | yes/yes | 13 | no | no |
| A3_fork_hereditary | 6 | 24 | 24 | 163 | 93 | 14 | 14 | 0 | yes/yes | 14 | no | yes |
| lollipop_rad3 | 7 | 20 | 20 | 91 | 78 | 9 | 5 | 0 | yes/yes | 9 | no | n/a |
| A4_linear_hereditary | 10 | 120 | 120 | 2073 | 1674 | 42 | 42 | 0 | yes/yes | 52 | no | n/a |
| A4_alternating_hereditary | 10 | 120 | 120 | 2441 | 2008 | 42 | 42 | 0 | yes/yes | 43 | no | yes |
| A4_one_flip_hereditary | 10 | 120 | 120 | 2297 | 1875 | 42 | 42 | 0 | yes/yes | 46 | no | n/a |
| commutative_square | 11 | 168 | 168 | 3325 | 2848 | 52 | 46 | 0 | yes/yes | 62 | no | n/a |

The full pair masks and canonical module ordering are in
`data/pretorsion_residual_qpa.json`.
