# Loop x^2 Trace-Top Verification

## Case

- Field: `GF(2)`
- Quiver: `1->2:a,2->2:x`
- Relation: `x*x=0`
- Target index: `7`
- Target dimension vector: `[2, 2]`
- Target top vector: `[2, 0]`
- Indecomposable count found by AR-BFS: `7`

The target module is the representation with `a = I_2` and `x = J_2`.
Thus `top N = S_1^2` in this convention.

## Trace-Top Semilattice

Masks encode subspaces of `GF(2)^2` by setting bit `2^v` for each vector `v`.

- Semilattice masks: `[1, 3, 15]`
- Semilattice vectors: `[[[0, 0]], [[0, 0], [1, 0]], [[0, 0], [1, 0], [0, 1], [1, 1]]]`
- Coatom masks: `[3]`
- Coatom vectors: `[[[0, 0], [1, 0]]]`
- `mu(N) = 1`
- Fac-prime: `True`

Conclusion: in this exact QPA computation over `GF(2)`, the target has non-simple homogeneous top `S_1^2` but has a unique trace-top coatom, hence `mu(N)=1` by the trace-top formula.
This is the clean-start computational verification of the loop example from the HTML research brief.

## Module Trace Data

| index | dim | top | trace-top mask | trace-top vectors | trace-top dim |
|---:|---|---|---:|---|---:|
| 1 | [0, 1] | [0, 1] | 1 | `[[0, 0]]` | 0 |
| 2 | [0, 2] | [0, 1] | 1 | `[[0, 0]]` | 0 |
| 3 | [1, 0] | [1, 0] | 1 | `[[0, 0]]` | 0 |
| 4 | [1, 1] | [1, 0] | 3 | `[[0, 0], [1, 0]]` | 1 |
| 5 | [1, 2] | [1, 0] | 15 | `[[0, 0], [1, 0], [0, 1], [1, 1]]` | 2 |
| 6 | [1, 2] | [1, 1] | 3 | `[[0, 0], [1, 0]]` | 1 |
| 7 | [2, 2] | [2, 0] | 15 | `[[0, 0], [1, 0], [0, 1], [1, 1]]` | 2 |
