# Wide D4 Shard NMP Verification

Date: 2026-07-02
Time: 09:01 JST

This verifies the normalized-matching calculation requested in `agents/agent-tasks-wide-sperner.md` for the shard intersection order `Psi(D4)`.

## Construction

- Model: weak order on `W(D4)` as even signed permutations.
- Generators: `s0(w1,w2,...) = (-w2,-w1,...)` and adjacent swaps `s1,s2,s3`.
- CU label on a cover `y < x`: unique minimal join-irreducible `j` with `j join y = x`.
- Core label set: `psi(w)` is the set of labels on cover edges inside `[w_+, w]`, where `w_+` is the meet of lower covers of `w`.
- Order on `Psi(D4)`: containment of core label sets.
- Rank: down-degree of `w` in weak order.

## Basic Checks

- Weyl group size: `192`
- Weak-order length histogram: `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]`
- Shard-order Whitney vector by down-degree: `[1, 44, 102, 44, 1]`
- Distinct core label sets: `192`
- Shard cover edges: `694`

## Adjacent-Rank NMP

| ranks | sizes | cover edges | maxflow | target | result | certificate |
|---|---:|---:|---:|---:|---|---|
| 0-1 | 1, 44 | 44 | 44 | 44 | PASS |  |
| 1-2 | 44, 102 | 306 | 4488 | 4488 | PASS |  |
| 2-3 | 102, 44 | 300 | 4326 | 4488 | FAIL | `|A|=57`, `|N(A)|=23`, `2346 < 2508` |
| 3-4 | 44, 1 | 44 | 44 | 44 | PASS |  |

The only failed adjacent-rank normalized-matching test is between ranks `2` and `3`.
The min-cut certificate has `|A|=57` rank-2 elements and `|N(A)|=23` rank-3 neighbors, giving

```text
102 * 23 = 2346 < 44 * 57 = 2508.
```

Thus `Psi(D4)` violates NMP between ranks `2` and `3`, while the other adjacent rank pairs pass.
