# Faithful relative AR-defect hypergraph: FL1 battery, both sides

Script: `experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py`
Date: 2026-07-11T14:19:33+09:00
Field: GF(2) (field-independence UNCHECKED). Right modules; quotient closure
= quotients of direct sums via the canonical trace test Tr_I(y) (never
single-module tests); S-side via joint-kernel rejects r_P(y), computed
directly on the same module list and cross-checked against Q(A^op) duality.
Scope: exactly the nine FL1 battery algebras and their opposites.
Command: `bash tools/uv-run python experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py --cases A3_zigzag D4_hereditary comm_square lollipop_r3 loop_two_exits --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/33ef1b67-a789-46b1-8a67-50386cc6a099/scratchpad/dh3_batch1.json && bash tools/uv-run python experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py --cases star_tail bowtie string_cycle_beta_delta Auslander_kx3 --out-json /tmp/claude-1000/-mnt-c-AI-subcat-research/33ef1b67-a789-46b1-8a67-50386cc6a099/scratchpad/dh3_batch2.json`

Kill edge x -> y means y in Gen(I + x) (Q-side) resp. y in Cogen(P + x)
(S-side), x, y outsiders; addable = no out-edge; f^1 = #addable.
Min covers of y = minimal families of outsiders whose traces (rejects)
jointly cover the defect y/Tr_I(y) (resp. kill the reject r_P(y)).

## Summary

| case | n | m | #X | f1_Q/f1_S | edges Q/S | victims Q/S | covers Q/S | FL1 |
|---|---|---|---|---|---|---|---|---|
| A3_zigzag | 6 | 3 | 3 | 3/3 | 0/0 | 0/0 | 0/0 | MATCH |
| D4_hereditary | 12 | 4 | 8 | 7/7 | 4/3 | 4/3 | 7/7 | MATCH |
| comm_square | 11 | 5 | 6 | 3/3 | 4/4 | 2/2 | 5/5 | MATCH |
| lollipop_r3 | 7 | 4 | 3 | 2/2 | 1/1 | 1/1 | 1/1 | MATCH |
| loop_two_exits | 11 | 4 | 7 | 6/6 | 4/3 | 4/3 | 7/7 | MATCH |
| star_tail | 14 | 6 | 8 | 7/7 | 4/3 | 4/3 | 7/7 | MATCH |
| bowtie | 11 | 7 | 4 | 1/1 | 5/5 | 3/3 | 5/5 | MATCH |
| string_cycle_beta_delta | 11 | 4 | 7 | 3/3 | 5/6 | 3/3 | 6/9 | MATCH |
| Auslander_kx3 | 21 | 7 | 14 | 2/2 | 40/40 | 12/12 | 40/40 | MATCH |

## Aggregate candidate invariants (Q vs S per case)

| case | fl1 | victim_count | kill_edge_count | defect_dim_multiset | defect_top_dim_multiset | cone_size_multiset | min_cover_size_profile | min_cover_total |
|---|---|---|---|---|---|---|---|---|
| A3_zigzag | yes | yes | yes | NO | yes | yes | yes | yes |
| D4_hereditary | yes | NO | NO | NO | NO | NO | NO | yes |
| comm_square | yes | yes | yes | yes | yes | yes | yes | yes |
| lollipop_r3 | yes | yes | yes | NO | yes | yes | yes | yes |
| loop_two_exits | yes | NO | NO | NO | NO | NO | NO | yes |
| star_tail | yes | NO | NO | NO | NO | NO | NO | yes |
| bowtie | yes | yes | yes | yes | yes | yes | yes | yes |
| string_cycle_beta_delta | yes | yes | NO | NO | yes | NO | NO | NO |
| Auslander_kx3 | yes | yes | yes | yes | yes | yes | yes | yes |

## SigmaTau transport (Ringel Dη = Στ), per algebra

| case | Ringel core bijection | Στ(X_S) all in X_Q | singleton Στ on X_S |
|---|---|---|---|
| A3_zigzag | True | False | 2/3 |
| D4_hereditary | True | False | 7/8 |
| comm_square | True | False | 6/6 |
| lollipop_r3 | True | False | 1/3 |
| loop_two_exits | True | False | 6/7 |
| star_tail | True | False | 7/8 |
| bowtie | True | False | 3/4 |
| string_cycle_beta_delta | True | False | 4/7 |
| Auslander_kx3 | True | False | 12/14 |

Full per-outsider details (defects, kill digraphs, minimal covers,
Στ rows) are in the paired JSON.
