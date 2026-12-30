# Faithful relative AR-defect hypergraph: FL1 battery, both sides

Script: `experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py`
Date: 2026-07-11T15:28:47+09:00
Field: GF(2) (field-independence UNCHECKED). Right modules; quotient closure
= quotients of direct sums via the canonical trace test Tr_I(y) (never
single-module tests); S-side via joint-kernel rejects r_P(y), computed
directly on the same module list and cross-checked against Q(A^op) duality.
Scope: exactly the nine FL1 battery algebras and their opposites.
Command: `bash tools/uv-run python experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py --cases A4_linear A4_zigzag nak_A4_rad2 res7_k2 --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/33ef1b67-a789-46b1-8a67-50386cc6a099/scratchpad/ext_batch1.json && bash tools/uv-run python experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py --cases A5_linear D5_hereditary crossing --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/33ef1b67-a789-46b1-8a67-50386cc6a099/scratchpad/ext_batch2.json && bash tools/uv-run python experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py --cases nak_A5_rad3 comm_square_tail crossing_tail sb_cycle_pendant --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/e28c3892-ca4b-4200-9a2f-dd033a873ab6/scratchpad/dh_robust.json && bash tools/uv-run python experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py --cases comm_square_tail2 grid_2x3 crossing_two_tails --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/e28c3892-ca4b-4200-9a2f-dd033a873ab6/scratchpad/dh_mixers.json`

Kill edge x -> y means y in Gen(I + x) (Q-side) resp. y in Cogen(P + x)
(S-side), x, y outsiders; addable = no out-edge; f^1 = #addable.
Min covers of y = minimal families of outsiders whose traces (rejects)
jointly cover the defect y/Tr_I(y) (resp. kill the reject r_P(y)).

## Summary

| case | n | m | #X | f1_Q/f1_S | edges Q/S | victims Q/S | covers Q/S | FL1 |
|---|---|---|---|---|---|---|---|---|
| A4_linear | 10 | 4 | 6 | 3/3 | 4/4 | 3/3 | 4/4 | MATCH |
| A5_linear | 15 | 5 | 10 | 4/4 | 10/10 | 6/6 | 10/10 | MATCH |
| A4_zigzag | 10 | 4 | 6 | 5/5 | 1/1 | 1/1 | 2/2 | MATCH |
| nak_A4_rad2 | 7 | 6 | 1 | 1/1 | 0/0 | 0/0 | 0/0 | MATCH |
| D5_hereditary | 20 | 5 | 15 | 8/8 | 21/16 | 10/7 | 37/47 | MATCH |
| crossing | 13 | 7 | 6 | 3/3 | 5/5 | 3/3 | 5/5 | MATCH |
| res7_k2 | 6 | 6 | 0 | 0/0 | 0/0 | 0/0 | 0/0 | MATCH |
| nak_A5_rad3 | 12 | 9 | 3 | 2/2 | 1/1 | 1/1 | 1/1 | MATCH |
| comm_square_tail | 18 | 6 | 12 | 4/4 | 18/18 | 7/7 | 24/19 | MATCH |
| crossing_tail | 18 | 8 | 10 | 4/4 | 13/11 | 6/6 | 13/11 | MATCH |
| sb_cycle_pendant | 10 | 7 | 3 | 2/2 | 1/1 | 1/1 | 1/1 | MATCH |
| comm_square_tail2 | 27 | 7 | 20 | 5/5 | 50/45 | 14/13 | 70/54 | MATCH |
| grid_2x3 | 29 | 9 | 20 | 5/5 | 48/48 | 12/12 | 70/70 | MATCH |
| crossing_two_tails | 24 | 9 | 15 | 5/5 | 29/21 | 10/9 | 29/25 | MATCH |

## Aggregate candidate invariants (Q vs S per case)

| case | fl1 | victim_count | kill_edge_count | defect_dim_multiset | defect_top_dim_multiset | cone_size_multiset | min_cover_size_profile | min_cover_total |
|---|---|---|---|---|---|---|---|---|
| A4_linear | yes | yes | yes | yes | yes | yes | yes | yes |
| A5_linear | yes | yes | yes | yes | yes | yes | yes | yes |
| A4_zigzag | yes | yes | yes | yes | yes | yes | yes | yes |
| nak_A4_rad2 | yes | yes | yes | yes | yes | yes | yes | yes |
| D5_hereditary | yes | NO | NO | NO | NO | NO | NO | NO |
| crossing | yes | yes | yes | yes | yes | yes | yes | yes |
| res7_k2 | yes | yes | yes | yes | yes | yes | yes | yes |
| nak_A5_rad3 | yes | yes | yes | yes | yes | yes | yes | yes |
| comm_square_tail | yes | yes | yes | NO | NO | NO | NO | NO |
| crossing_tail | yes | yes | NO | NO | yes | NO | NO | NO |
| sb_cycle_pendant | yes | yes | yes | NO | yes | yes | yes | yes |
| comm_square_tail2 | yes | NO | NO | NO | NO | NO | NO | NO |
| grid_2x3 | yes | yes | yes | yes | yes | yes | yes | yes |
| crossing_two_tails | yes | NO | NO | NO | NO | NO | NO | NO |

## SigmaTau transport (Ringel Dη = Στ), per algebra

| case | Ringel core bijection | Στ(X_S) all in X_Q | singleton Στ on X_S |
|---|---|---|---|
| A4_linear | True | False | 6/6 |
| A5_linear | True | False | 10/10 |
| A4_zigzag | True | False | 4/6 |
| nak_A4_rad2 | True | False | 1/1 |
| D5_hereditary | True | False | 12/15 |
| crossing | True | False | 5/6 |
| res7_k2 | True | True | 0/0 |
| nak_A5_rad3 | True | False | 3/3 |
| comm_square_tail | True | False | 11/12 |
| crossing_tail | True | False | 9/10 |
| sb_cycle_pendant | True | False | 3/3 |
| comm_square_tail2 | True | False | 17/20 |
| grid_2x3 | True | False | 17/20 |
| crossing_two_tails | True | False | 14/15 |

Full per-outsider details (defects, kill digraphs, minimal covers,
Στ rows) are in the paired JSON.
