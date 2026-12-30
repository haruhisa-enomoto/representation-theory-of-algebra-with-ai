# Exact common-core fiber transport obstruction

Date: 2026-07-15T14:13:21+09:00
Command: `uv run python experiments/op-invariance/common_core_exact_fiber_transport_obstruction.py`
Conventions: right modules over GF(2); zero-based module masks; quotient closure uses traces from direct sums and submodule closure uses joint-kernel rejects; Omega=ind B-Inj B; c(R)=Fac(Inj B union R) intersect Omega; d(R)=tau(Sub(Proj B union tau^-R) minus Proj B); exact fibers are grouped by the common core d(R) on Fix(c) and c(R) on Fix(d).
Scope: the shared 23-algebra GF(2) mechanism battery plus the reversed lollipop control. This is not a census and does not establish the universal common-core identity.

## Outcome

All `684` common cores have equal Q/S exact-fiber cardinalities and equal coordinate-rank profiles. Nevertheless, `31` exact fibers fail to be isomorphic under any permutation of their ground coordinates.

The test is exact: a fiber is represented by its colored coordinate/state incidence graph. A color-preserving graph isomorphism is precisely a ground-coordinate permutation carrying one set system to the other. Coordinate occurrence degrees and pair-occurrence degrees are fast necessary invariants; remaining cases are decided by exact colored graph isomorphism.

| case | common cores | failed coordinate transports |
|---|---:|---:|
| `D5_hereditary` | 280 | 5 |
| `comm_square_tail` | 17 | 2 |
| `crossing_tail` | 7 | 1 |
| `comm_square_tail2` | 63 | 13 |
| `grid_2x3` | 10 | 4 |
| `crossing_two_tails` | 25 | 6 |

## Hereditary D5 certificates

At exact core `519186`, both fibers contain `42` states and have rank profile `{'4': 1, '5': 5, '6': 10, '7': 12, '8': 9, '9': 4, '10': 1}`. Their coordinate occurrence-degree multisets are already different:

```text
Q: [14, 18, 18, 21, 24, 28, 42, 42, 42, 42]
S: [16, 18, 18, 20, 21, 30, 42, 42, 42, 42]
```

Every ground-coordinate permutation preserves that multiset, so this is a short certificate against literal coordinate transport.

At the maximal core `1047583`, both fibers contain `312` states with rank profile `{'5': 1, '6': 8, '7': 26, '8': 50, '9': 66, '10': 64, '11': 48, '12': 29, '13': 14, '14': 5, '15': 1}`, but their inclusion posets have `1156` and `1126` Hasse covers. Thus these exact fibers are not even isomorphic as inclusion posets.

The obstruction does not refute a signed incidence transform, a nonmonotone cardinality argument, or another tool-bearing OP-equivalent reformulation. It rules out only the tempting pointwise coordinate-permutation and exact-fiber poset-transport shortcuts.

## Source integrity

- `lib/python/subcat/faithful_closure.py`: `4aef643ab92615ed92c0a673bfb74313390ac2a2fe9a348814b62e2f927ed4d9`
- `lib/python/subcat/faithful_oracle.py`: `95972f182eb358872b50c44eaa37725b8df66638ee248513ed8c569d25e4d9c7`
- `lib/python/subcat/qpa_pipeline_lib.py`: `a8614ac3b72c3bd6cbbe22069feec96827afa96133bdc5fb59ade5ee51d820d0`
