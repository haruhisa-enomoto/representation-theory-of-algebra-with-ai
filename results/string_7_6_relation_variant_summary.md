# String Algebra Section 7.6 Relation Variant Scan

The HTML brief states the quiver `1->2:alpha, 2->3:beta, 3->2:delta` with expected relation `beta*delta=0` and expected rank polynomial:

```text
[1, 3, 6, 10, 12, 12, 9, 6, 3, 1]
```

The current QPA trace-top closure computation over `GF(2)` does not match this expectation under the literal relation or the two obvious convention variants.

| relation case | relation | indecomposables | closed sets | rank polynomial | matches expected |
|---|---|---:|---:|---|---|
| `beta_delta` | `beta*delta=0` | 11 | 96 | `[1, 3, 6, 10, 13, 15, 15, 13, 10, 6, 3, 1]` | no |
| `delta_beta` | `delta*beta=0` | 12 | 120 | `[1, 3, 6, 10, 14, 17, 18, 17, 14, 10, 6, 3, 1]` | no |
| `both` | `beta*delta=0, delta*beta=0` | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | no |

Current interpretation: the section 7.6 candidate is not verified as written. The expected 9-indecomposable list/rank polynomial requires either a corrected algebra specification or a convention not captured by these three QPA encodings.

Machine-readable outputs:

- `data/string_7_6_rank_beta_delta.json`
- `data/string_7_6_rank_delta_beta.json`
- `data/string_7_6_rank_both.json`
