# D4 Rank Polynomial Check For Fable

This report independently checks the `kD_4` three-subspace example specified by Fable.

## Convention

- Field for the main check: `GF(3)`.
- Right modules.
- Paths compose left-to-right.
- Vertex order in dimension vectors: `[center, outer1, outer2, outer3]`, corresponding to Fable's `(d_0; d_1,d_2,d_3)`.
- Target orientation: all three arrows point into the center, encoded as `[1, 1, 1]`.
- Closure: `cl(X)=ind Fac(add X)`, computed from trace-top reaches.

## Main Result

The exact QPA computation **does not match** Fable's claimed polynomial.

- Fable predicted closed sets: `248`.
- QPA closed sets over `GF(3)`: `192`.
- Fable predicted rank polynomial: `[1, 4, 9, 16, 23, 34, 46, 47, 35, 19, 9, 4, 1]`.
- QPA rank polynomial: `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]`.
- Matches Fable polynomial: `False`.
- Rank symmetric: `True`.
- Rank unimodal: `True`.
- Rank log-concave: `True`.
- Sperner: `True`.
- Normalized matching: `False`.
- Strong Sperner / Peck: `True` / `True` via `greene_kleitman`.

So this computation does **not** refute log-concavity. It gives a symmetric, unimodal, log-concave rank polynomial:

```text
[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]
```

## Sanity Checks

{
  "module_count_is_12": true,
  "expected_dimension_vectors_present": true,
  "P0_is_simple_projective_shape": true,
  "outer_projective_shapes": true
}

The 12 indecomposables are exactly the expected dimension-vector list:

```text
['S3=[0, 0, 0, 1]', 'S2=[0, 0, 1, 0]', 'S1=[0, 1, 0, 0]', 'S0=[1, 0, 0, 0]', 'P3=[1, 0, 0, 1]', 'P2=[1, 0, 1, 0]', 'X23=[1, 0, 1, 1]', 'P1=[1, 1, 0, 0]', 'X13=[1, 1, 0, 1]', 'X12=[1, 1, 1, 0]', 'Y=[1, 1, 1, 1]', 'R=[2, 1, 1, 1]']
```

## Where The Disagreement Comes From

The rank-4 count agrees with Fable: both give `23`. The disagreement starts at rank 5: Fable predicts `34`, while QPA gives `28`.

The key issue is that Fable's hand rule table omits additional ways to generate `Y`. In the exact reach computation, the following minimal generators force `Y`:

- `['R'] -> Y`
- `['P3', 'X12'] -> Y`
- `['P2', 'X13'] -> Y`
- `['X23', 'P1'] -> Y`
- `['X23', 'X13'] -> Y`
- `['X23', 'X12'] -> Y`
- `['X13', 'X12'] -> Y`
- `['P3', 'P2', 'P1'] -> Y`

For example, `P3` reaches the `S3` top direction of `Y`, while `X12` reaches the `S1+S2` top directions, so their reaches jointly span `top Y`; hence `Y in Fac(P3 ⊕ X12)`. Similarly, two different `X_ij` modules jointly cover all three top directions of `Y`.

This explains why the exact QPA lattice is smaller than the 248-count hand model.

## Rank 4 Closed Sets

These are the exact rank-4 closed sets. This is the rank where Fable's hand count also gives `23`.

- `['S3', 'S2', 'S1', 'S0']`
- `['S3', 'S2', 'S1', 'P3']`
- `['S3', 'S2', 'S0', 'P3']`
- `['S3', 'S1', 'S0', 'P3']`
- `['S3', 'S2', 'S1', 'P2']`
- `['S3', 'S2', 'S0', 'P2']`
- `['S2', 'S1', 'S0', 'P2']`
- `['S3', 'S2', 'S1', 'X23']`
- `['S3', 'S2', 'S0', 'X23']`
- `['S3', 'S2', 'P3', 'X23']`
- `['S3', 'S2', 'P2', 'X23']`
- `['S3', 'S2', 'S1', 'P1']`
- `['S3', 'S1', 'S0', 'P1']`
- `['S2', 'S1', 'S0', 'P1']`
- `['S3', 'S2', 'S1', 'X13']`
- `['S3', 'S1', 'S0', 'X13']`
- `['S3', 'S1', 'P3', 'X13']`
- `['S3', 'S1', 'P1', 'X13']`
- `['S3', 'S2', 'S1', 'X12']`
- `['S2', 'S1', 'S0', 'X12']`
- `['S2', 'S1', 'P2', 'X12']`
- `['S2', 'S1', 'P1', 'X12']`
- `['S3', 'S2', 'S1', 'Y']`

## Rank 5 Closed Sets

These are the exact rank-5 closed sets. There are `28`, not Fable's predicted `34`.

- `['S3', 'S2', 'S1', 'S0', 'P3']`
- `['S3', 'S2', 'S1', 'S0', 'P2']`
- `['S3', 'S2', 'S1', 'S0', 'X23']`
- `['S3', 'S2', 'S1', 'P3', 'X23']`
- `['S3', 'S2', 'S0', 'P3', 'X23']`
- `['S3', 'S2', 'S1', 'P2', 'X23']`
- `['S3', 'S2', 'S0', 'P2', 'X23']`
- `['S3', 'S2', 'P3', 'P2', 'X23']`
- `['S3', 'S2', 'S1', 'S0', 'P1']`
- `['S3', 'S2', 'S1', 'S0', 'X13']`
- `['S3', 'S2', 'S1', 'P3', 'X13']`
- `['S3', 'S1', 'S0', 'P3', 'X13']`
- `['S3', 'S2', 'S1', 'P1', 'X13']`
- `['S3', 'S1', 'S0', 'P1', 'X13']`
- `['S3', 'S1', 'P3', 'P1', 'X13']`
- `['S3', 'S2', 'S1', 'S0', 'X12']`
- `['S3', 'S2', 'S1', 'P2', 'X12']`
- `['S2', 'S1', 'S0', 'P2', 'X12']`
- `['S3', 'S2', 'S1', 'P1', 'X12']`
- `['S2', 'S1', 'S0', 'P1', 'X12']`
- `['S2', 'S1', 'P2', 'P1', 'X12']`
- `['S3', 'S2', 'S1', 'S0', 'Y']`
- `['S3', 'S2', 'S1', 'P3', 'Y']`
- `['S3', 'S2', 'S1', 'P2', 'Y']`
- `['S3', 'S2', 'S1', 'X23', 'Y']`
- `['S3', 'S2', 'S1', 'P1', 'Y']`
- `['S3', 'S2', 'S1', 'X13', 'Y']`
- `['S3', 'S2', 'S1', 'X12', 'Y']`

## GF(2) Comparison

Running the same target orientation over `GF(2)` gives the same rank polynomial and closed-set count:

```json
{
  "field": "GF(2)",
  "closed_set_count": 192,
  "rank_polynomial": [
    1,
    4,
    9,
    16,
    23,
    28,
    30,
    28,
    23,
    16,
    9,
    4,
    1
  ],
  "rank_log_concave": true
}
```

The `GF(3)` computation is still the main one reported above because it avoids finite-field generic-line concerns.

## All D4 Orientations Over GF(3)

Orientation encoding: `1` means outer vertex points into the center; `0` means center points outward.

| orientation | arrows into center | closed | rank polynomial | rank properties | Peck status |
|---|---:|---:|---|---|---|
| `[0, 0, 0]` | 0 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[0, 0, 1]` | 1 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[0, 1, 0]` | 1 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[0, 1, 1]` | 2 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[1, 0, 0]` | 1 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[1, 0, 1]` | 2 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[1, 1, 0]` | 2 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[1, 1, 1]` | 3 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |

## Conclusion For Fable

I would send this as the correction:

> Your `kD_4` indecomposable list and the rank-4 count are consistent with QPA, but the rank polynomial `1,4,9,16,23,34,46,47,35,19,9,4,1` is not reproduced. Exact trace-top closure over `GF(3)` gives 192 closed sets and rank polynomial `1,4,9,16,23,28,30,28,23,16,9,4,1`, which is symmetric and log-concave. The discrepancy appears to be missing generation rules for `Y`: besides `R` and `P1,P2,P3`, the exact reach computation has `P_k + X_ij -> Y` and `X_ij + X_ik -> Y` whenever the top directions cover `S1,S2,S3`.
