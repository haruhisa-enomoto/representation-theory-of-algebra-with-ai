# Two-term-complex-level exchange normalization

Script: `experiments/op-invariance/complex_level_exchange.py`
Command: `timeout 550 uv run python experiments/op-invariance/complex_level_exchange.py`
Date: 2026-07-16T11:40:58+09:00
Conventions: GF(2); zero-based QPA indecomposable indices; covariant right modules (claim 76 handedness); pieces are two-term complexes (P1 -> P0) of sums of representables in degrees (-1, 0), differential stored as Yoneda A-map blocks dmat[i][j]: s0[i] -> s1[j]; H0 = coker, H-1 = ker; a legal exchange replaces a bad piece (F-support in H0 or H-1 != 0) by the minimized cocone of a greedy chain-map covering (jointly surjective on H0 and on H-1) from the remaining summands plus the ambient shifted stalks (W^ -> 0), W in F, the latter contributing both their degree-0 chain maps (into ker d, hitting H-1) and their degree-one maps W^[1] -> C[1] realized as chain maps from (0 -> W^) (into C0, hitting H0; v3's F-projective epi sources); the covering is mandatory on both H0 and H-1, otherwise no replacement is taken and the reduced cocone shape is recorded (three-term/shifted/stuck); acceptance = all H-1 = 0 + H0 F-support free + top count n-|F| + faithful over Gamma/(F); scope is exactly the listed fixed algebras over GF(2)

| case | n | #LQ | unique | none | multi | three-term | shifted | bijection |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| A2_linear | 3 | 6 | 6 | 0 | 0 | 0 | 2 | True |
| A3_linear | 6 | 24 | 9 | 13 | 2 | 7 | 39 | False |
| A3_zigzag | 6 | 24 | 14 | 8 | 2 | 9 | 35 | False |
| lollipop_r3 | 7 | 20 | 2 | 18 | 0 | 14 | 4 | False |

Outcome totals per case (over all (E, F) attempts with |F| = |E|): A2_linear: {'ok': 6, 'stuck': 2, 'shifted': 2}; A3_linear: {'ok': 18, 'stuck': 39, 'shifted': 39, 'three-term': 7, 'blowup': 3}; A3_zigzag: {'ok': 19, 'stuck': 43, 'shifted': 35, 'three-term': 9}; lollipop_r3: {'ok': 2, 'shifted': 4, 'stuck': 18, 'blowup': 22, 'three-term': 14}

## A2_linear: accepted map

- E=[] -> [[]]
- E=[1] -> [[2]]
- E=[2] -> [[1]]
- E=[0, 2] -> [[0, 1]]
- E=[1, 2] -> [[1, 2]]
- E=[0, 1, 2] -> [[0, 1, 2]]

## A3_linear: accepted map

- E=[] -> [[]]
- E=[2] -> NONE
- E=[3] -> [[2]]
- E=[5] -> NONE
- E=[1, 5] -> NONE
- E=[2, 3] -> [[4, 5]]
- E=[2, 5] -> NONE
- E=[3, 4] -> [[1, 2]]
- E=[3, 5] -> NONE
- E=[0, 3, 4] -> [[0, 1, 2], [1, 2, 5]]
- E=[1, 2, 5] -> NONE
- E=[1, 3, 5] -> NONE
- E=[2, 3, 4] -> [[2, 4, 5]]
- E=[2, 3, 5] -> NONE
- E=[3, 4, 5] -> [[0, 1, 2], [1, 2, 5]]
- E=[0, 2, 3, 4] -> NONE
- E=[0, 3, 4, 5] -> [[0, 1, 2, 5]]
- E=[1, 2, 3, 5] -> [[1, 2, 3, 5]]
- E=[1, 3, 4, 5] -> NONE
- E=[2, 3, 4, 5] -> NONE
- E=[0, 1, 3, 4, 5] -> [[0, 1, 2, 4, 5]]
- E=[0, 2, 3, 4, 5] -> NONE
- E=[1, 2, 3, 4, 5] -> NONE
- E=[0, 1, 2, 3, 4, 5] -> [[0, 1, 2, 3, 4, 5]]

## A3_zigzag: accepted map

- E=[] -> [[]]
- E=[1] -> NONE
- E=[3] -> [[1]]
- E=[5] -> [[1]]
- E=[0, 3] -> NONE
- E=[1, 3] -> [[3, 5]]
- E=[1, 5] -> [[3, 5]]
- E=[2, 5] -> NONE
- E=[3, 5] -> [[0, 1], [1, 2]]
- E=[0, 1, 3] -> NONE
- E=[0, 3, 5] -> [[1, 2, 5]]
- E=[1, 2, 5] -> [[1, 2, 3]]
- E=[1, 3, 5] -> NONE
- E=[2, 3, 5] -> [[0, 1, 3]]
- E=[3, 4, 5] -> [[0, 1, 2]]
- E=[0, 1, 3, 5] -> NONE
- E=[0, 3, 4, 5] -> [[0, 1, 2, 4]]
- E=[1, 2, 3, 5] -> NONE
- E=[1, 3, 4, 5] -> NONE
- E=[2, 3, 4, 5] -> [[0, 1, 2, 4]]
- E=[0, 1, 3, 4, 5] -> [[0, 1, 2, 4, 5]]
- E=[0, 2, 3, 4, 5] -> [[0, 1, 2, 3, 4], [0, 1, 2, 4, 5]]
- E=[1, 2, 3, 4, 5] -> [[0, 1, 2, 3, 4]]
- E=[0, 1, 2, 3, 4, 5] -> [[0, 1, 2, 3, 4, 5]]

## lollipop_r3: accepted map

- E=[] -> [[]]
- E=[2] -> NONE
- E=[4] -> NONE
- E=[0, 2] -> NONE
- E=[2, 4] -> NONE
- E=[4, 5] -> NONE
- E=[0, 2, 4] -> NONE
- E=[1, 4, 5] -> NONE
- E=[2, 4, 5] -> NONE
- E=[2, 4, 6] -> NONE
- E=[0, 2, 4, 6] -> NONE
- E=[1, 2, 4, 5] -> NONE
- E=[2, 3, 4, 5] -> NONE
- E=[2, 4, 5, 6] -> NONE
- E=[0, 2, 4, 5, 6] -> NONE
- E=[1, 2, 3, 4, 5] -> NONE
- E=[2, 3, 4, 5, 6] -> NONE
- E=[0, 2, 3, 4, 5, 6] -> NONE
- E=[1, 2, 3, 4, 5, 6] -> NONE
- E=[0, 1, 2, 3, 4, 5, 6] -> [[0, 1, 2, 3, 4, 5, 6]]

