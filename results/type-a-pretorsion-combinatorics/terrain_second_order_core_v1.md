# Computation: second-order Genocchi core

Date: 2026-08-13T10:37:20+09:00
Agent: codex
Status: verified-computationally

## Question and exact scope

For the path-edge-free terrain polynomial `P_(2r)(q)` and the canonical
right-covered Genocchi lift polynomial

```text
C_r(q)=q^(r-1)B_(r-1)(1,q^2),
```

the companion proof establishes the all-rank integral identity

```text
P_(2r)=C_r+(1+q)C_r'+(1+q)^2D_r,     D_r in Z[q].
```

This computation verifies the stronger coefficientwise assertion

```text
D_r in N[q]
```

for the closed exact stratum `1<=r<=20`.  It also verifies an embedded
point/edge/square partition of the terrain flip graph for `r=2,3`, with
base-rank polynomials `C_r`, `C_r'`, and `D_r`, respectively.

No all-rank positivity or cubical-partition claim is made.

## Programs and commands

Exact polynomial verifier:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_second_order_core.py --max-r 20 --output-json data/type-a-pretorsion-combinatorics/terrain_second_order_core_v1.json
```

Exact cubical-partition search and verifier:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_second_order_cube_tiling.py --max-r 3 --output-json data/type-a-pretorsion-combinatorics/terrain_second_order_cube_tiling_v1.json
```

Both computations are deterministic and use exact integer arithmetic.  The
second uses `scipy.optimize.milp` with the HiGHS backend to select cells, then
independently verifies exact coverage and the prescribed rank distribution.
The JSON artifacts record Python, platform, NumPy, and SciPy versions as
applicable.

## Independent checks

The polynomial program computes `P_(2r)` from the second-kind q-Gandhi
recurrence and `C_r` from the first-kind Stieltjes fraction.  It independently
checks `P_(2r)` through `r=8` using the contracted Motzkin model with weights

```text
level at height k:     (1+q)a_(k+1)(q),
down from height k:    q a_k(q)a_(k+1)(q).
```

It also verifies the contracted/canonical weight value and first-derivative
identities at `q=-1` through height `40`.

## Output summary

The exact second quotient has nonnegative coefficients in all twenty rows.
The minimum coefficient is `1` for `3<=r<=20`; the two boundary rows are
`D_1=0` and `D_2=q`.  Selected row data are

```text
 r    degree D_r       sum coefficients of D_r       D_r(-1)
 2          1                         1                     -1
 3          8                        69                     15
 4         19                     10520                   -274
 5         34                   3840982                   6272
 6         53                2965137191                -178551
 7         76             4308313242039                6237965
 8        103         10803031465044934             -263671984
```

The two exact cubical partitions have

```text
 r    canonical points    marked-core edges    residual squares
 2            1                    1                    1
 3            3                    8                   69.
```

The machine-readable core artifact stores every coefficient of every
`D_r` through `r=20`.  The cubical artifact stores every selected edge and
square mask, its toggled coordinate(s), and its base rank.
