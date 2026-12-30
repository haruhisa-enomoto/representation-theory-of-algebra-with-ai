# Violation-swap pairing with defect data

Script: `experiments/op-invariance/violation_swap_pairing.py`
Command: `uv run python experiments/op-invariance/violation_swap_pairing.py`
Date: 2026-07-16T13:13:08+09:00
Conventions: GF(2); zero-based QPA indecomposable indices; closure families from the direct-sum-safe trace/joint-kernel oracles; covariant modules detect submodule closure, contravariant quotient closure (claim 76); defect = top of Omega^2 of the coordinate quotient with radical depth of each generator in its cover; swap candidates and selection rules as in the module docstring; scope is exactly the listed fixed algebras over GF(2)

| control | `|Q-S|` | rule | unique | ambiguous | none | injective | full bijection |
|---|---:|---|---:|---:|---:|---|---|
| A3_zigzag | 11 | raw | 5 | 6 | 0 | True | False |
| A3_zigzag | 11 | strong | 11 | 0 | 0 | True | True |
| A3_zigzag | 11 | swapped | 5 | 6 | 0 | True | False |
| lollipop_r3 | 9 | raw | 3 | 5 | 1 | True | False |
| lollipop_r3 | 9 | strong | 3 | 0 | 6 | True | False |
| lollipop_r3 | 9 | swapped | 3 | 5 | 1 | True | False |
| string_cycle_beta_delta | 71 | raw | 19 | 40 | 12 | False | False |
| string_cycle_beta_delta | 71 | strong | 33 | 7 | 31 | False | False |
| string_cycle_beta_delta | 71 | swapped | 19 | 40 | 12 | False | False |
| D4_hereditary | 157 | raw | 27 | 97 | 33 | False | False |
| D4_hereditary | 157 | strong | 63 | 50 | 44 | False | False |
| D4_hereditary | 157 | swapped | 27 | 97 | 33 | False | False |
