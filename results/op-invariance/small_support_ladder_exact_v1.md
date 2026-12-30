# Exact small-support (k <= 3) ladder certificate

Date: 2026-08-14T22:19:14.934704+09:00

Command: `bash tools/uv-run python experiments/op-invariance/small_support_ladder_certificate.py --write-certificate`

Conventions: one to three distinct labelled vertices; loop-free valuation-one arrows; right-module AR translation; undefined internal tau means the translate lies outside the set.

The program exhausts the R1--R8 over-approximation of all rooted induced patterns on at most three vertices and certifies parts (1) and (2) of the paper's small-support classification and the wall-triple predecessor-set property.

| vertices | terminating rooted | isomorphism classes | killed | killed classes |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 | 0 |
| 2 | 7 | 4 | 0 | 0 |
| 3 | 153 | 30 | 18 | 3 |

Marked wall triples audited at k = 3: `18`.

Violations of S1, S2, S3: `0`.
