# Canonical Shapley mesh-current discriminator

Date: `2026-07-17`

Scope: all 13 fixed algebraic bounded-harmonic controls with retained heights; exact full-box enumeration; mechanism discriminator, not census.

Conventions: pair the Q gate at `y` with the S gate at `sigma(y)`, where `sigma` extends `tau` by the Nakayama projective-injective pairing; take the Shapley order-average of the pointwise product-replacement identity at `q=1`; the hybrid interpolation is `sum_delta product_i((1-t)B_i+tA_i)`.

Script: `experiments/op-invariance/shapley_mesh_current.py`

Command: `SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/shapley_mesh_current.py`.

The order-averaged product current was computed exactly at `q=1` on the fixed bounded-harmonic algebra controls below.

| case | n | box states | weak total | extended-translation cycles | cycle currents | all cycles zero | interpolation constant | `t -> 1-t` symmetric |
|---|---:|---:|---:|---|---|---|---|---|
| A3_fork | 6 | 288 | 24 | `[[0, 3, 2, 5], [1, 4]]` | `['-39/10', '39/10']` | False | False | False |
| A3_line | 6 | 288 | 24 | `[[0, 3, 5, 2], [1, 4]]` | `['0', '0']` | True | False | True |
| A3_rad2 | 5 | 72 | 18 | `[[0, 3, 4, 2, 1]]` | `['0']` | True | False | True |
| D4_star | 12 | 829,440 | 192 | `[[0, 4, 8], [1, 5, 9], [2, 6, 10], [3, 7, 11]]` | `['-902879/9240', '902879/27720', '902879/27720', '902879/27720']` | False | False | False |
| lollipop_dual | 7 | 2,880 | 20 | `[[0, 2, 4, 6, 5, 1, 3]]` | `['0']` | True | False | False |
| crossing | 13 | 663,552 | 504 | `[[0, 5, 8], [1, 6, 12, 9, 3], [2, 7, 11, 10, 4]]` | `['0', '0', '0']` | True | False | True |
| kx4 | 4 | 120 | 5 | `[[0], [1], [2], [3]]` | `['0', '0', '0', '0']` | True | True | True |
| kx5 | 5 | 720 | 6 | `[[0], [1], [2], [3], [4]]` | `['0', '0', '0', '0', '0']` | True | True | True |
| nak2c3 | 6 | 576 | 16 | `[[0], [1], [2, 3], [4, 5]]` | `['0', '0', '0', '0']` | True | False | True |
| loop_two_exits | 11 | 414,720 | 96 | `[[0, 3, 10, 6, 7], [1, 4, 8], [2, 5, 9]]` | `['-48133/1155', '48133/2310', '48133/2310']` | False | False | False |
| comm_square | 11 | 103,680 | 168 | `[[0, 4, 10, 9, 3], [1, 5, 8], [2, 6, 7]]` | `['0', '0', '0']` | True | False | True |
| A4_line | 10 | 34,560 | 120 | `[[0, 4, 7, 8, 3], [1, 5, 9, 2, 6]]` | `['0', '0']` | True | False | True |
| A4_mixed | 10 | 34,560 | 120 | `[[0, 4, 9, 3, 7], [1, 5, 2, 6, 8]]` | `['0', '0']` | True | False | True |

Independent characteristic cancellation is false on inward `A3`, hereditary `D4`, and loop-two-exits.  On those controls the nonzero vectors have the Kirchhoff form `(-r a,a,...,a)` at the unique chiral branch (`r=1,3,2`).  The simpler claim that the hybrid Q/S interpolation is constant or reflection-symmetric is also false.

This is a bounded mechanism discriminator, not a proof of weak OP.
