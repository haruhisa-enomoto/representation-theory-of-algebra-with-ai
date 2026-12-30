# Complete classical tilted-D4 OP probe

Date: `2026-07-12T01:00:06+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/tilted_d4_complete_op_probe.py`

Conventions: right modules over `GF(2)`; every target is the opposite
endomorphism algebra of a basic classical tilting module for hereditary
`D4` with source-star orientation. Fac uses all direct-sum Hom images and
Sub uses the independent joint-kernel test.

- Classical tilting modules: `20` (complete).
- OP matches: `20/20`.
- Targets with 12 indecomposables: `17`; common profile
  `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]`.
- Targets with 11 indecomposables: `3`; common non-palindromic profile
  `[1, 4, 10, 18, 25, 29, 28, 23, 16, 9, 4, 1]`.

The source list is exhaustive among four-summand basic modules: QPA
tests every 4-subset of the 12 hereditary D4 indecomposables with
`TiltingModule(-,1)`. This is a complete fixed D4 result, not a theorem
for all tilted Dynkin algebras.

| tilt indices | target indecs | closed sets | OP |
|---|---:|---:|---|
| `[1, 2, 3, 4]` | 12 | 192 | MATCH |
| `[1, 2, 3, 12]` | 12 | 192 | MATCH |
| `[1, 2, 4, 11]` | 12 | 192 | MATCH |
| `[1, 2, 11, 12]` | 12 | 192 | MATCH |
| `[1, 3, 4, 10]` | 12 | 192 | MATCH |
| `[1, 3, 10, 12]` | 12 | 192 | MATCH |
| `[1, 4, 10, 11]` | 12 | 192 | MATCH |
| `[1, 10, 11, 12]` | 12 | 192 | MATCH |
| `[2, 6, 11, 12]` | 11 | 168 | MATCH |
| `[3, 7, 10, 12]` | 11 | 168 | MATCH |
| `[4, 8, 10, 11]` | 11 | 168 | MATCH |
| `[5, 6, 7, 8]` | 12 | 192 | MATCH |
| `[6, 7, 8, 9]` | 12 | 192 | MATCH |
| `[6, 7, 9, 12]` | 12 | 192 | MATCH |
| `[6, 8, 9, 11]` | 12 | 192 | MATCH |
| `[6, 9, 11, 12]` | 12 | 192 | MATCH |
| `[7, 8, 9, 10]` | 12 | 192 | MATCH |
| `[7, 9, 10, 12]` | 12 | 192 | MATCH |
| `[8, 9, 10, 11]` | 12 | 192 | MATCH |
| `[9, 10, 11, 12]` | 12 | 192 | MATCH |
