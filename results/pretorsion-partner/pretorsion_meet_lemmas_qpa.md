# Meet-lemmas for partner intersection-closure (QPA)

Generated: 2026-07-11T16:24:27+09:00

For every T in L_Q, every unordered pair of pretorsion partners
F_1, F_2 of T, and every indecomposable X, tests
L1: r_{F_1 cap F_2}(X) = r_{F_1}(X) + r_{F_2}(X)  and
L2: t(X/(r_1+r_2)) = t(X)/(r_1+r_2)  (dimension form; see script
docstring for why dimension equality is module equality).
Computations in QPA over GF(2); pretorsion counts asserted against
ledger row 9.

| case | pretorsion | (T,F1,F2,X) triples | L1 violations | L2 violations |
|---|---:|---:|---:|---:|
| A2_hereditary | 17 | 72 | 3 | 0 |
| A3_linear_hereditary | 155 | 4686 | 294 | 0 |
| A3_linear_rad2 | 91 | 1685 | 62 | 0 |
| A3_fork_hereditary | 163 | 5286 | 397 | 0 |
| lollipop_rad3 | 91 | 2520 | 96 | 0 |

Full data: `data/pretorsion-partner/pretorsion_meet_lemmas_qpa.json`.
