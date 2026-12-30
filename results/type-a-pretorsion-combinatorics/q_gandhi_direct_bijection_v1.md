# Direct q-Gandhi bijection audit

Generated: 2026-08-11T21:35:38+09:00

The recursive map preserves image-family size versus middle size and terminal boundary versus alive-row count. It is intentionally not the middle map.

| n | objects | labelled transitions | direct coverage | exact middle matches | one per first half | non-middle matches |
|---:|---:|---:|---|---:|---|---:|
| 1 | 2 | 2 | yes | 2 | yes | 0 |
| 2 | 8 | 8 | yes | 6 | yes | 2 |
| 3 | 56 | 56 | yes | 24 | yes | 32 |
| 4 | 608 | 608 | yes | 120 | yes | 488 |
| 5 | 9440 | 9440 | yes | 720 | yes | 8720 |
| 6 | 198272 | 198272 | - | 5040 | yes | 193232 |

For every generated object, the audit checks intersection closure, the exact alpha/beta pretorsion criterion, event-freeness, both inverse algorithms, injectivity on both sides, and the two preserved statistics.

Direct exhaustive coverage of both independently enumerated classes is checked through `n<=5`; the recursive bijection itself is checked through `n<=6`.

Exact invocation from repository root:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/q_gandhi_direct_bijection.py --max-n 6 --direct-check-through 5
```

Python: `3.12.11`. The computation is deterministic and uses only standard-library integer arithmetic.
