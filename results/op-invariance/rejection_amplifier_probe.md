# Singleton-rejection amplifier probe

Date: 2026-07-11 21:10 JST

Script: `experiments/op-invariance/rejection_amplifier_probe.py`

Command: `bash tools/uv-run python experiments/op-invariance/rejection_amplifier_probe.py`

Conventions: split basic algebras over GF(2), right modules; quotient closure
uses spans of all Hom images from arbitrary direct sums, and submodule closure
uses joint kernels.  Each base is radical-square-zero.  The insertion makes
all paths `a_k b_k` equal; their common value is the singleton socle ideal.

| case | separated graph of base | ind B -> ind A | #closed B -> A | rooted equality | recurrences | OP(A) |
|---|---|---:|---:|---|---|---|
| one_arm | 2A2 + 2A1 | 5 -> 6 | 18 -> 24 | True | True | True |
| two_arm | A3 + A3 + 2A1 | 10 -> 11 | 144 -> 168 | True | True | True |
| two_arm_asymmetric_tail | A3 + A4 + 3A1 | 14 -> 15 | 720 -> 840 | True | True | True |
| three_arm | 2D4 + 2A1 | 21 -> 22 | 4608 -> 4800 | True | True | True |
| three_arm_asymmetric_tail | D4 + D5 + 3A1 | 29 -> 30 | 46080 -> 48000 | True | True | True |

The two tail rows are the asymmetric controls: the marked projective and
injective sit in separated components of different Dynkin types, so their
equality is not induced by an automorphism interchanging those components.
All coefficient arrays are stored in the paired JSON certificate.
