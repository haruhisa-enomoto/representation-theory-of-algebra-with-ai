# Computation: q-Gandhi label/path variance split

Date: 2026-08-12T05:38:17.846813+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Decompose rank variance into expected conditional label variance and
variance of the conditional path mean in both q-Gandhi families, at
the exact ranks in the machine-readable artifact.

## Implementation

- Program: `experiments/type-a-pretorsion-combinatorics/label_shape_variance_split.py`
- Backend: normalized floating weighted-path moment transfer
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/label_shape_variance_split.py`
- Seed: none; the computation is deterministic

## Predicted limits

- label noise: `0.008443431970`
- path-shape noise: `0.006136970306`
- total: `0.014580402276`

| family | `n` | label / `n^3` | shape / `n^3` | total / `n^3` |
|:--|--:|--:|--:|--:|
| pretorsion | 40 | 0.010390130 | 0.007026252 | 0.017416382 |
| image_closed | 40 | 0.010060312 | 0.006795481 | 0.016855793 |
| pretorsion | 80 | 0.009405029 | 0.006576232 | 0.015981262 |
| image_closed | 80 | 0.009243286 | 0.006460879 | 0.015704165 |
| pretorsion | 160 | 0.008921300 | 0.006355233 | 0.015276534 |
| image_closed | 160 | 0.008841269 | 0.006297612 | 0.015138882 |
| pretorsion | 320 | 0.008681607 | 0.006245288 | 0.014926894 |
| image_closed | 320 | 0.008641811 | 0.006216605 | 0.014858416 |

## Result

Both families approach the same three constants.  The identity
`total = label + shape` holds by construction at every displayed
rank.  This is a bounded numerical check; the all-rank asymptotic
decomposition follows from the sine-arch path concentration and
the exact q-integer label moments.

Machine-readable artifact:
`data/type-a-pretorsion-combinatorics/label_shape_variance_split_v1.json`.
