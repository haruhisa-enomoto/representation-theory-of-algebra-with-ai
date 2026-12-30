# Defect-cocycle suffix-window probe (weak OP, q=1)

Date: 2026-07-12

Script: `experiments/op-invariance/defect_window_probe.py` (exact command: `uv run python experiments/op-invariance/defect_window_probe.py`).
Data: `data/op-invariance/defect_window_probe_v1.json`.

Conventions: Right modules over GF(2); quotient/submodule closure of direct sums (Gen-criterion), Horn premises = engine minimal source masks (lib/python/subcat/nonsb_op_test.py); module indexing = QPA AR-knitting order (projectives first). Window numbers among NONZERO-defect nodes only, so each reported window is a lower bound for the true window; a reported window equal to the level is a certified no-compression level.

defect(sigma) = #(Q-closed extending sigma) - #(S-closed extending sigma) over partial in/out assignments along a module order. A transfer-matrix / suffix-window conservation proof of weak OP requires bounded windows.

| case | n | #L_Q = #L_S | knitting windows (level:window) | verdict |
|---|---|---|---|---|
| A3_fork | 6 | 24 | 1:1, 2:1, 3:3, 4:4, 5:5, 6:5 | max level-window gap 1 |
| A3_line | 6 | 24 | 2:1, 3:3, 4:4, 5:5, 6:4 | max level-window gap 2 |
| A3_rad2 | 5 | 18 | 3:3, 4:3, 5:4 | max level-window gap 1 |
| D4_star | 12 | 192 | 1:1, 2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:8, 9:9, 10:10, 11:11, 12:11 | max level-window gap 4 |
| lollipop_dual | 7 | 20 | 1:1, 2:2, 3:3, 4:4, 5:4, 6:6, 7:6 | max level-window gap 1 |
| crossing | 13 | 504 | 1:1, 2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:8, 9:9, 10:10, 11:11, 12:12, 13:12 | max level-window gap 2 |

Verdict: across the battery and both orders the minimal suffix window is
never more than 4 below the level: it grows linearly with
the level, so the defect function admits NO bounded suffix-window
compression in these orders (a transfer-matrix conservation proof of
weak OP along these orders is impossible).
Scope: exactly the six listed algebras and the two listed orders.
