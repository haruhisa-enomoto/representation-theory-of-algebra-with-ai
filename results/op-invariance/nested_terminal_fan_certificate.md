# Nested terminal-fan certificate

Date: 2026-07-13 14:27 JST

Script: `experiments/op-invariance/nested_terminal_fan_certificate.py`.

Command: `bash tools/uv-run python experiments/op-invariance/nested_terminal_fan_certificate.py`.

Conventions: right modules; algebraically closed type-A ORT controls use the complement grading; QPA controls use GF(2), Fac(add C), joint-kernel Sub, and literal opposite presentations.

ORT scope: all 49 orientation-compatible nested three-line contractions with 2<=|H1|<=5, one-vertex exterior arms, and every H2 terminal subpath whose attachment cut points out of H2.

All ORT tensor checks pass: **True**.

QPA scope: three fixed monomial string algebras over GF(2), with 17, 24, and 27 indecomposables; the last has four maximal lines.

All QPA Fac/Sub/Fac(op) checks pass: **True**.

The ORT contraction retains the full state on the larger overlap
until the nested leaf is attached; it is not a product of scalar
one-interface fibers.  The QPA controls enumerate actual modules
and use direct-sum-safe Fac and joint-kernel Sub closure.

| case | indecomposables | closed sets | exact match |
|---|---:|---:|:---:|
| nested_432 | 17 | 2400 | True |
| nested_554_mixed | 24 | 21600 | True |
| nested_5543_four_line | 27 | 86400 | True |
