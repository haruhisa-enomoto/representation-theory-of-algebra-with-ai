# String Algebra Section 7.6 Rank Verification

## Case

- Field: `GF(2)`
- Quiver: `1->2:alpha,2->3:beta,3->2:delta`
- Relation case: `delta_beta`
- Relation: `delta*beta=0`
- Indecomposable count found by AR-BFS: `12`
- Quotient-closed set count: `120`

## Rank Polynomial

Computed coefficients:

```text
[1, 3, 6, 10, 14, 17, 18, 17, 14, 10, 6, 3, 1]
```

Computed polynomial:

```text
1 + 3q + 6q^2 + 10q^3 + 14q^4 + 17q^5 + 18q^6 + 17q^7 + 14q^8 + 10q^9 + 6q^10 + 3q^11 + q^12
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
| 5 | [0, 2, 1] | [0, 1, 0] |
| 6 | [1, 0, 0] | [1, 0, 0] |
| 7 | [1, 1, 0] | [1, 0, 0] |
| 8 | [1, 1, 1] | [1, 0, 0] |
| 9 | [1, 1, 1] | [1, 0, 1] |
| 10 | [1, 2, 1] | [1, 0, 0] |
| 11 | [1, 2, 1] | [1, 1, 0] |
| 12 | [2, 2, 1] | [2, 0, 0] |
