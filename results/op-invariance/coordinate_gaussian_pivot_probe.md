# Coordinate Gaussian-pivot controls

Date: 2026-07-11T19:39:14+09:00

Command: `bash tools/uv-run python experiments/op-invariance/coordinate_gaussian_pivot_probe.py`

Conventions: `GF(2)`, right modules; QPA deterministic module numbering.  Fac uses
all Hom-image spans, hence quotients of arbitrary finite direct sums; Sub uses
independent joint-kernel criterion.

Interpretation: legal Gaussian unit pivots equal C; success means the same C is also S-closed, equivalently its coordinate ideal is left-projective.

| case | #ind | #Q closed | pivot successes (=bi-closed) | pivot failures | smallest failure |
|---|---:|---:|---:|---:|---|
| A3_zigzag | 6 | 24 | 13 | 11 | `[1, 4]` |
| D4_hereditary | 12 | 192 | 35 | 157 | `[5, 6]` |
| lollipop_r3 | 7 | 20 | 11 | 9 | `[1, 3]` |

The pivot extraction is therefore frozen to the input coordinate set and
succeeds only on the bi-closed locus.  In particular it fails on `11/24`
quotient-closed hereditary A3 states, `157/192` hereditary D4 states, and
`9/20` lollipop states.

Scope: three fixed mandatory controls, not a census.
