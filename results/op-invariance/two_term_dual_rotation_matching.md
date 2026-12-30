# Two-term dual-rotation matching

Script: `experiments/op-invariance/two_term_dual_rotation_matching.py`
Command: `uv run python experiments/op-invariance/two_term_dual_rotation_matching.py`
Date: 2026-07-16T07:23:17+09:00
Conventions: GF(2); zero-based QPA indecomposable indices; contravariant = left modules over End(G)^op detect quotient closure, covariant = right modules detect submodule closure (claim 76 handedness); Tr(B_E) is presented by the dual of the minimal contravariant presentation; M_F = M_rot/(F-trace); acceptance compares componentwise dimensions and top vectors with B_F; scope is exactly the listed fixed algebras over GF(2)

| case | n | #LQ | zero-kill unique | zero-kill bijection |
|---|---:|---:|---|---|
| A2_linear | 3 | 6 | True | True |
| A3_linear | 6 | 24 | False | False |
| A3_zigzag | 6 | 24 | False | False |
| lollipop_r3 | 7 | 20 | False | False |

## A2_linear: zero-kill map

- E=[] (size 0, eperp=[0, 1, 2]) -> [[]]
- E=[1] (size 1, eperp=[2]) -> [[2]]
- E=[2] (size 1, eperp=[0, 1]) -> [[1]]
- E=[0, 2] (size 2, eperp=[1]) -> [[0, 1]]
- E=[1, 2] (size 2, eperp=[]) -> [[1, 2]]
- E=[0, 1, 2] (size 3, eperp=[]) -> [[0, 1, 2]]

## A3_linear: zero-kill map

- E=[] (size 0, eperp=[0, 1, 2, 3, 4, 5]) -> [[]]
- E=[2] (size 1, eperp=[3, 4, 5]) -> NONE
- E=[3] (size 1, eperp=[0, 1, 2, 4, 5]) -> [[2]]
- E=[5] (size 1, eperp=[0, 1, 2, 3]) -> [[2]]
- E=[1, 5] (size 2, eperp=[2, 3]) -> [[2, 3]]
- E=[2, 3] (size 2, eperp=[4, 5]) -> [[4, 5]]
- E=[2, 5] (size 2, eperp=[3]) -> NONE
- E=[3, 4] (size 2, eperp=[0, 1, 2, 5]) -> [[1, 2]]
- E=[3, 5] (size 2, eperp=[0, 1, 2]) -> [[1, 2]]
- E=[0, 3, 4] (size 3, eperp=[1, 2, 5]) -> [[0, 1, 2], [1, 2, 5]]
- E=[1, 2, 5] (size 3, eperp=[3]) -> [[1, 2, 3]]
- E=[1, 3, 5] (size 3, eperp=[2]) -> [[1, 2, 3]]
- E=[2, 3, 4] (size 3, eperp=[5]) -> [[2, 4, 5], [3, 4, 5]]
- E=[2, 3, 5] (size 3, eperp=[]) -> NONE
- E=[3, 4, 5] (size 3, eperp=[0, 1, 2]) -> [[0, 1, 2], [1, 2, 5]]
- E=[0, 2, 3, 4] (size 4, eperp=[5]) -> NONE
- E=[0, 3, 4, 5] (size 4, eperp=[1, 2]) -> [[0, 1, 2, 5]]
- E=[1, 2, 3, 5] (size 4, eperp=[]) -> [[1, 2, 3, 5]]
- E=[1, 3, 4, 5] (size 4, eperp=[2]) -> NONE
- E=[2, 3, 4, 5] (size 4, eperp=[]) -> [[2, 3, 4, 5]]
- E=[0, 1, 3, 4, 5] (size 5, eperp=[2]) -> [[0, 1, 2, 4, 5]]
- E=[0, 2, 3, 4, 5] (size 5, eperp=[]) -> NONE
- E=[1, 2, 3, 4, 5] (size 5, eperp=[]) -> NONE
- E=[0, 1, 2, 3, 4, 5] (size 6, eperp=[]) -> [[0, 1, 2, 3, 4, 5]]

## A3_zigzag: zero-kill map

- E=[] (size 0, eperp=[0, 1, 2, 3, 4, 5]) -> [[]]
- E=[1] (size 1, eperp=[3, 5]) -> NONE
- E=[3] (size 1, eperp=[0, 1, 2, 4, 5]) -> [[1]]
- E=[5] (size 1, eperp=[0, 1, 2, 3, 4]) -> [[1]]
- E=[0, 3] (size 2, eperp=[1, 2, 5]) -> [[0, 1]]
- E=[1, 3] (size 2, eperp=[5]) -> [[3, 5]]
- E=[1, 5] (size 2, eperp=[3]) -> [[3, 5]]
- E=[2, 5] (size 2, eperp=[0, 1, 3]) -> [[1, 2]]
- E=[3, 5] (size 2, eperp=[0, 1, 2, 4]) -> [[0, 1], [1, 2]]
- E=[0, 1, 3] (size 3, eperp=[5]) -> [[0, 1, 5]]
- E=[0, 3, 5] (size 3, eperp=[1, 2]) -> [[1, 2, 5]]
- E=[1, 2, 5] (size 3, eperp=[3]) -> [[1, 2, 3]]
- E=[1, 3, 5] (size 3, eperp=[]) -> [[1, 3, 5]]
- E=[2, 3, 5] (size 3, eperp=[0, 1]) -> [[0, 1, 3]]
- E=[3, 4, 5] (size 3, eperp=[0, 1, 2]) -> [[0, 1, 2]]
- E=[0, 1, 3, 5] (size 4, eperp=[]) -> NONE
- E=[0, 3, 4, 5] (size 4, eperp=[1, 2]) -> [[0, 1, 2, 4]]
- E=[1, 2, 3, 5] (size 4, eperp=[]) -> NONE
- E=[1, 3, 4, 5] (size 4, eperp=[]) -> NONE
- E=[2, 3, 4, 5] (size 4, eperp=[0, 1]) -> [[0, 1, 2, 4]]
- E=[0, 1, 3, 4, 5] (size 5, eperp=[]) -> NONE
- E=[0, 2, 3, 4, 5] (size 5, eperp=[1]) -> [[0, 1, 2, 3, 4], [0, 1, 2, 4, 5]]
- E=[1, 2, 3, 4, 5] (size 5, eperp=[]) -> NONE
- E=[0, 1, 2, 3, 4, 5] (size 6, eperp=[]) -> [[0, 1, 2, 3, 4, 5]]

## lollipop_r3: zero-kill map

- E=[] (size 0, eperp=[0, 1, 2, 3, 4, 5, 6]) -> [[]]
- E=[2] (size 1, eperp=[0, 1, 3, 4, 5, 6]) -> NONE
- E=[4] (size 1, eperp=[2]) -> NONE
- E=[0, 2] (size 2, eperp=[1, 4, 5]) -> NONE
- E=[2, 4] (size 2, eperp=[]) -> NONE
- E=[4, 5] (size 2, eperp=[2]) -> NONE
- E=[0, 2, 4] (size 3, eperp=[]) -> NONE
- E=[1, 4, 5] (size 3, eperp=[2]) -> NONE
- E=[2, 4, 5] (size 3, eperp=[]) -> NONE
- E=[2, 4, 6] (size 3, eperp=[]) -> NONE
- E=[0, 2, 4, 6] (size 4, eperp=[]) -> NONE
- E=[1, 2, 4, 5] (size 4, eperp=[]) -> NONE
- E=[2, 3, 4, 5] (size 4, eperp=[]) -> NONE
- E=[2, 4, 5, 6] (size 4, eperp=[]) -> NONE
- E=[0, 2, 4, 5, 6] (size 5, eperp=[]) -> NONE
- E=[1, 2, 3, 4, 5] (size 5, eperp=[]) -> NONE
- E=[2, 3, 4, 5, 6] (size 5, eperp=[]) -> NONE
- E=[0, 2, 3, 4, 5, 6] (size 6, eperp=[]) -> NONE
- E=[1, 2, 3, 4, 5, 6] (size 6, eperp=[]) -> NONE
- E=[0, 1, 2, 3, 4, 5, 6] (size 7, eperp=[]) -> [[0, 1, 2, 3, 4, 5, 6]]

