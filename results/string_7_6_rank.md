# String Algebra Section 7.6 Rank Verification

## Case

- Field: `GF(2)`
- Quiver: `1->2:alpha,2->3:beta,3->2:delta`
- Relation case: `beta_delta`
- Relation: `beta*delta=0`
- Indecomposable count found by AR-BFS: `11`
- Quotient-closed set count: `96`

## Rank Polynomial

Computed coefficients:

```text
[1, 3, 6, 10, 13, 15, 15, 13, 10, 6, 3, 1]
```

Computed polynomial:

```text
1 + 3q + 6q^2 + 10q^3 + 13q^4 + 15q^5 + 15q^6 + 13q^7 + 10q^8 + 6q^9 + 3q^10 + q^11
```

Expected coefficients from the HTML brief:

```text
[1, 3, 6, 10, 12, 12, 9, 6, 3, 1]
```

Matches expected: `False`

## Indecomposable Summary

| index | dimension vector | top vector |
|---:|---|---|
| 1 | [0, 0, 1] | [0, 0, 1] |
| 2 | [0, 1, 0] | [0, 1, 0] |
| 3 | [0, 1, 1] | [0, 0, 1] |
| 4 | [0, 1, 1] | [0, 1, 0] |
| 5 | [0, 1, 2] | [0, 0, 1] |
| 6 | [1, 0, 0] | [1, 0, 0] |
| 7 | [1, 1, 0] | [1, 0, 0] |
| 8 | [1, 1, 1] | [1, 0, 0] |
| 9 | [1, 1, 1] | [1, 0, 1] |
| 10 | [1, 1, 2] | [1, 0, 1] |
| 11 | [1, 2, 2] | [1, 0, 1] |
