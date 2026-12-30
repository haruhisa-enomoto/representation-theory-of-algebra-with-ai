# Representation-directed n=13 boundary controls

Date: 2026-07-16T07:31:14+09:00

Command: `uv run python experiments/op-invariance/representation_directed_n13_boundary.py`

Conventions: right modules; bound-quiver paths are written left-to-right; quotient closure uses traces from arbitrary direct sums; submodule closure uses joint kernels; QPA module indices are zero-based in the certificate.

| case | Tits 1-roots in `[0,4]^5` | indecomposables GF(2)/GF(3) | Hom graph | Q/S profile |
|---|---:|---:|---|---|
| `diamond_extra` | 13 | 13/13 | acyclic | [1, 5, 15, 32, 53, 72, 82, 80, 67, 48, 29, 14, 5, 1] |
| `leaf_path_extra` | 13 | 13/13 | acyclic | [1, 5, 15, 33, 57, 81, 96, 96, 81, 57, 33, 15, 5, 1] |
| `asymmetric_star_one_composite` | 15 | 15/15 | acyclic | [1, 5, 14, 30, 52, 76, 97, 109, 109, 97, 76, 52, 30, 14, 5, 1] |

The two thirteen-object cases have distinct dimension vectors and acyclic nonzero-Hom graphs in both fields, and their direct-sum-safe quotient/submodule profiles agree exactly. The star proposed as a possible thirteen-object case has fifteen roots already in the displayed box and fifteen indecomposables in both fields; the proof note gives a field-independent construction of fifteen actual modules.

This certificate is a finite-field and integral-Tits verification. The accompanying proof note supplies the algebraically closed, field-independent classification and Horn arguments.
