# Legal approximation-exchange normalization

Script: `experiments/op-invariance/legal_exchange_normalization.py`
Command: `uv run python experiments/op-invariance/legal_exchange_normalization.py`
Date: 2026-07-16T08:13:31+09:00
Conventions: GF(2); zero-based QPA indecomposable indices; covariant right modules over End(G)^op (claim 76 handedness); pieces are quotient modules of sums of representables; a legal exchange replaces a bad piece by the kernel of a greedy top-covering epi approximation from the remaining summands; acceptance = F-support free + pd<=1 + top count n-|F| + faithful over Gamma/(F); scope is exactly the listed fixed algebras over GF(2)

| case | n | #LQ | unique | bijection |
|---|---:|---:|---|---|
| A2_linear | 3 | 6 | True | True |
| A3_linear | 6 | 24 | False | False |
| A3_zigzag | 6 | 24 | False | False |
| lollipop_r3 | 7 | 20 | False | False |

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
- E=[5] -> [[2]]
- E=[1, 5] -> [[2, 3]]
- E=[2, 3] -> [[4, 5]]
- E=[2, 5] -> NONE
- E=[3, 4] -> [[1, 2]]
- E=[3, 5] -> [[1, 2]]
- E=[0, 3, 4] -> [[0, 1, 2], [1, 2, 5]]
- E=[1, 2, 5] -> [[1, 2, 3]]
- E=[1, 3, 5] -> [[1, 2, 3]]
- E=[2, 3, 4] -> [[2, 4, 5], [3, 4, 5]]
- E=[2, 3, 5] -> NONE
- E=[3, 4, 5] -> [[0, 1, 2], [1, 2, 5]]
- E=[0, 2, 3, 4] -> [[0, 1, 2, 5]]
- E=[0, 3, 4, 5] -> [[0, 1, 2, 5]]
- E=[1, 2, 3, 5] -> [[1, 2, 3, 5]]
- E=[1, 3, 4, 5] -> NONE
- E=[2, 3, 4, 5] -> [[0, 1, 2, 5], [2, 3, 4, 5]]
- E=[0, 1, 3, 4, 5] -> [[0, 1, 2, 4, 5]]
- E=[0, 2, 3, 4, 5] -> [[0, 1, 2, 4, 5]]
- E=[1, 2, 3, 4, 5] -> NONE
- E=[0, 1, 2, 3, 4, 5] -> [[0, 1, 2, 3, 4, 5]]

## A3_zigzag: accepted map

- E=[] -> [[]]
- E=[1] -> NONE
- E=[3] -> [[1]]
- E=[5] -> [[1]]
- E=[0, 3] -> [[0, 1]]
- E=[1, 3] -> [[3, 5]]
- E=[1, 5] -> [[3, 5]]
- E=[2, 5] -> [[1, 2]]
- E=[3, 5] -> [[0, 1], [1, 2]]
- E=[0, 1, 3] -> [[0, 1, 5]]
- E=[0, 3, 5] -> [[1, 2, 5]]
- E=[1, 2, 5] -> [[1, 2, 3]]
- E=[1, 3, 5] -> [[1, 3, 5]]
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
- E=[0, 2, 3, 4, 5, 6] -> [[0, 1, 3, 4, 5, 6]]
- E=[1, 2, 3, 4, 5, 6] -> NONE
- E=[0, 1, 2, 3, 4, 5, 6] -> [[0, 1, 2, 3, 4, 5, 6]]

