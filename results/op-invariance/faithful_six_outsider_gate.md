# Faithful six-outsider gate

- Date: 2026-07-13
- Script: `experiments/op-invariance/faithful_six_outsider_gate.py`
- Data: `data/op-invariance/faithful_six_outsider_gate.json`
- Inputs: the existing exact faithful trace/joint-kernel certificates over `GF(2)`
- Command: `bash tools/uv-run python experiments/op-invariance/faithful_six_outsider_gate.py`

The script reconstructs each faithful relative closure system from all minimal direct-sum covering implications.  This is not a single-module quotient test.

| six-outsider case | relative profile | f1 Q/S | implications Q/S | Q/S hypergraphs | unary bounded-component class |
|---|---|---:|---:|---|---|
| comm_square | `[1, 3, 5, 6, 5, 3, 1]` | 3/3 | 5/5 | isomorphic | no |
| A4_linear | `[1, 3, 5, 6, 5, 3, 1]` | 3/3 | 4/4 | isomorphic | yes |
| A4_zigzag | `[1, 5, 11, 13, 9, 4, 1]` | 5/5 | 2/2 | isomorphic | no |
| crossing | `[1, 3, 5, 6, 5, 3, 1]` | 3/3 | 5/5 | isomorphic | yes |

All four currently certified six-outsider cases have isomorphic Q/S minimal-cover hypergraphs after an unlabelled permutation.  This is a diagnostic, not a theorem or a proposed pointwise transport.

## Exact finite obstruction

Two height-two poset closure systems on six points have profiles

```text
overlap plus isolate: [1,3,5,6,6,4,1]
disjoint pairs:       [1,2,5,6,6,4,1]
```

so every coefficient in relative ranks 2 through 6 agrees while FL1 differs.  Both have four unary kill edges, two victims, and two coverable targets.  Thus corank-four tail data, coatom/coverability balance, acyclicity, height two, and even the elementary edge/victim marginals do not determine the six-outsider singleton count.  The missing datum is the overlap pattern: in the first system one killer covers both victims and an isolated point compensates; in the second the four kills have distinct sources.

The mandatory controls also confirm that unlabelled hypergraph isomorphism is not a general mechanism: hereditary D4 already has nonisomorphic Q/S hypergraphs despite FL1.
