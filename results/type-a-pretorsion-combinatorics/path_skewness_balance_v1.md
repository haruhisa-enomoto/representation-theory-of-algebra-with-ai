# Computation: latent-path third-cumulant balance

Date: 2026-08-12T05:58:55.218606+09:00
Agent: codex
Status: verified-computationally

## Predicted continuum constants

- path third cumulant / `n^4`: `-0.000625937216`
- covariance / `n^4`: `0.000570332347`
- total third cumulant / `n^4`: `0.001085059826`
- path skewness times `sqrt(n)`: `-1.3019662943`

| family | `n` | path `kappa_3/n^4` | covariance / `n^4` | total `kappa_3/n^4` | path skew `*sqrt(n)` |
|:--|--:|--:|--:|--:|--:|
| pretorsion | 40 | -0.000768408 | 0.000699823 | 0.001331060 | -1.3046874 |
| image_closed | 40 | -0.000735830 | 0.000665706 | 0.001261287 | -1.3135524 |
| pretorsion | 80 | -0.000695395 | 0.000632986 | 0.001203563 | -1.3039654 |
| image_closed | 80 | -0.000679385 | 0.000617362 | 0.001172700 | -1.3082125 |
| pretorsion | 160 | -0.000660216 | 0.000601143 | 0.001143212 | -1.3031339 |
| image_closed | 160 | -0.000652297 | 0.000593677 | 0.001128733 | -1.3052124 |
| pretorsion | 320 | -0.000642964 | 0.000585609 | 0.001113865 | -1.3025932 |
| image_closed | 320 | -0.000639027 | 0.000581961 | 0.001106856 | -1.3036214 |

## Result

Both families approach the same balance.  The path mean has a
negative third cumulant, while three times its positive covariance
with conditional label variance is larger and reverses the sign of
the full rank third cumulant.  This is a bounded high-precision
check of the continuum response formulas.

Machine-readable artifact:
`data/type-a-pretorsion-combinatorics/path_skewness_balance_v1.json`.
