# String Algebra Section 7.6 Rank Verification

## Case

- Field: `GF(2)`
- Quiver: `1->2:alpha,2->3:beta,3->2:delta`
- Relation case: `both`
- Relation: `beta*delta=0,delta*beta=0`
- Indecomposable count found by AR-BFS: `8`
- Quotient-closed set count: `48`

## Rank Polynomial

Computed coefficients:

```text
[1, 3, 6, 9, 10, 9, 6, 3, 1]
```

Computed polynomial:

```text
1 + 3q + 6q^2 + 9q^3 + 10q^4 + 9q^5 + 6q^6 + 3q^7 + q^8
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
| 5 | [1, 0, 0] | [1, 0, 0] |
| 6 | [1, 1, 0] | [1, 0, 0] |
| 7 | [1, 1, 1] | [1, 0, 0] |
| 8 | [1, 1, 1] | [1, 0, 1] |
