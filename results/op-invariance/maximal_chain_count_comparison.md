# Maximal-chain (rejective-chain) count comparison

Script: `experiments/op-invariance/maximal_chain_count_comparison.py`
Command: `uv run python experiments/op-invariance/maximal_chain_count_comparison.py`
Date: 2026-07-16T06:59:37+09:00
Conventions: right modules over GF(2); zero-based QPA indecomposable indices; quotient closure = ind Fac(add C) on direct sums, submodule closure dual; a maximal chain adds one indecomposable per step with every prefix closed; scope is exactly the listed fixed algebras over GF(2)

| case | n | #maxchains L_Q | #maxchains L_S | equal |
|---|---:|---:|---:|---|
| A2_linear | 3 | 3 | 3 | True |
| A3_linear | 6 | 60 | 60 | True |
| A3_zigzag | 6 | 60 | 60 | True |
| kx2_selfinj | 2 | 1 | 1 | True |
| C3_nakayama_rad2 | 6 | 90 | 90 | True |
| nak_A4_rad2 | 7 | 630 | 630 | True |
| res7_k2 | 6 | 20 | 20 | True |
| lollipop_r3 | 7 | 33 | 35 | False |
| loop_two_exits | 11 | 9240 | 8622 | False |
| string_cycle_beta_delta | 11 | 9130 | 9284 | False |
| bowtie | 11 | 25080 | 25080 | True |
| comm_square | 11 | 55440 | 55440 | True |
| D4_hereditary | 12 | 110880 | 103464 | False |
| crossing | 13 | 3912480 | 3912480 | True |
| star_tail | 14 | 10090080 | 9415224 | False |
| D5_hereditary | 20 | 27488592000 | 24366365200 | False |
