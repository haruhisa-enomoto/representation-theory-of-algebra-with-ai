# Unique-arrow Route-1 benchmark

The benchmark contains every non-uniform dimension-25 profile carrying the
exact unique-arrow second-syzygy certificate: `245` profiles at
`gldim<=6` over `GF(2)`.

| Mode | Screen time | GLPK calls | CBC audits | Passed onward |
|---|---:|---:|---:|---:|
| Screen disabled | 75.192 s | 4,039 | 2,805 | 67 |
| Screen enabled | 0.0055 s | 0 | 0 | 0 |

The profile theorem is field-independent; `GF(2)` is only the maintained
runner's coefficient field. This comparison measures the affected Route-1
stage. The separate medium benchmark remains the primary
presentation-and-QPA workload.

Data:
`cartan-route1-unique-arrow-benchmark.json`.
