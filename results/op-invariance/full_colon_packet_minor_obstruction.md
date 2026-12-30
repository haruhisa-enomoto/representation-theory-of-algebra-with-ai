# Full-colon packet-minor recursion obstruction

Date: 2026-07-15T14:30:29+09:00
Command: `uv run python experiments/op-invariance/full_colon_packet_minor_obstruction.py`
Conventions: right modules over GF(2); zero-based module masks; Omega=ind B-Inj B; c(R)=Fac(Inj B union R) intersect Omega; d(R)=tau(Sub(Proj B union tau^-R)-Proj B); interval rank is coordinate rank after contracting the mandatory lower wall.
Scope: exact maximal common-core intervals for inward hereditary `A3`, `lollipop_r3`, `crossing`, and `loop_two_exits`, read from the fixed GF(2) rank-forgetting certificate. This is a mechanism test, not a census or an OP counterexample.

## Packet-minor law being tested

For `J_R=H e_R H`, a boundary ideal `U`, an eligible coordinate ground `Y`, and a packet `P subset Y`, conditioning on `R intersect P=T` descends the left full-colon test exactly to `H/J_T`; the right-colon statement is dual. Consequently the marked polynomial is the sum of its `2^|P|` quotient-minor branches, weighted by `q^|T|`.

The verifier gives this route every combinatorial advantage: Q and S packets may differ in size, pattern labels may be forgotten, and branches may be paired arbitrarily whenever their rank polynomials agree. The weak test remembers only branch cardinality.

| control | residual states | weak/graded singleton pivots | weak/graded adaptive singleton tree | minimum weak/graded packet size |
|---|---:|---:|---:|---:|
| `A3_zigzag` | 8 | 9/9 | yes/yes | 1/1 |
| `lollipop_r3` | 6 | 3/3 | yes/yes | 1/1 |
| `crossing` | 24 | 18/10 | yes/yes | 1/1 |
| `loop_two_exits` | 52 | 0/0 | **no**/**no** | 6/7 |

## Exact loop obstruction

The maximal loop interval has mandatory Q/S anchors `6/7`. After their exact contraction, both shores have 52 states on seven residual coordinates with rank profile

```text
{'0': 1, '1': 6, '2': 12, '3': 13, '4': 10, '5': 6, '6': 3, '7': 1}
```

There is no weak singleton pivot, hence no graded singleton pivot and no adaptive singleton deletion-contraction tree. The coordinate occurrence counts are already disjoint:

```text
Q: {'0': 4, '1': 26, '2': 26, '7': 36, '8': 24, '9': 24, '10': 24}
S: {'0': 8, '1': 32, '2': 32, '6': 32, '8': 20, '9': 20, '10': 20}
```

The first graded packet-minor match has maximum packet size seven and is uniquely the pair of full residual grounds. Thus every proper packet (even with arbitrary pattern relabelling and unequal packet sizes) fails branch-polynomial balance. The whole-ground match merely restates the already-known total rank profile and is target-strength, not a recursion.

Weak cardinality matching first appears at maximum packet size six; a first packet pair is Q `[1, 2, 8, 9, 10]` and S `[0, 1, 2, 6, 8, 9]`. This is not a signed inclusion-exclusion circuit. Equal-size size-six matches simply partition along one omitted coordinate with 20 toggle edges and 12 singleton fibers on each shore:

```text
Q toggle edges: {'0': 4, '1': 26, '2': 26, '7': 16, '8': 20, '9': 20, '10': 20}
S toggle edges: {'0': 7, '1': 20, '2': 20, '6': 20, '8': 20, '9': 20, '10': 20}
```

It supplies no categorical branch map and has no graded lift. A surviving common-core recursion must therefore use a signed or linear coupling across packet branches, rather than pair the minors term by term.

## Source integrity

- `data/op-invariance/full_hull_rank_forgetting_divergence.json`: `0a2db2a30696bc6572cdc07ae048600265aaecbe46f3aa8d8c7837c1bf8e6e40`
