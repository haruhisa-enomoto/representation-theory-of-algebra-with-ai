# Double-boundary Schur pivot

Run: `2026-07-16T21:42:29+09:00`

Command: `uv run python experiments/op-invariance/double_boundary_schur_pivot.py`

Conventions: right modules; `K=H^{-1}`; `E` is selected and `F` is the residual complement after deleting the unit-column endpoint `omega` and unit-row endpoint `z`.

| control | endpoints `(omega,z)` | states | pivot diamonds | cross identity | nonnegative-Hom LHS / RHS-shift / RHS-same | C1-failure partner strata |
|---|---:|---:|---:|---|---|---|
| hereditary inward A3 | `(1,3)` | 16 | 32 | yes | 2 / 0 / 0 | `{"has_positive_partner": 2}` |
| hereditary inward A3 | `(1,5)` | 16 | 32 | yes | 2 / 0 / 0 | `{"has_positive_partner": 2}` |
| hereditary subspace D4 | `(1,4)` | 1024 | 5120 | yes | 52 / 0 / 0 | `{"all_partners_negative": 5, "has_positive_partner": 36, "zero_partner_only": 19}` |
| hereditary subspace D4 | `(2,4)` | 1024 | 5120 | yes | 52 / 0 / 0 | `{"all_partners_negative": 5, "has_positive_partner": 36, "zero_partner_only": 19}` |
| hereditary subspace D4 | `(3,4)` | 1024 | 5120 | yes | 52 / 0 / 0 | `{"all_partners_negative": 5, "has_positive_partner": 36, "zero_partner_only": 19}` |
| hereditary equioriented A4 | `(3,4)` | 256 | 1024 | yes | 27 / 0 / 0 | `{"has_positive_partner": 4, "zero_partner_only": 26}` |

For every state the inverse on `omega,F,z` is exactly `[[1,v,rho],[0,G,u],[0,0,1]]`. For every `x in F`, removing `x` gives the exact Schur-diamond identities `C2_x=u_x`, `D2_x=v_x`, and `rho_F=rho_(F-x)+u_x v_x`; all pivot scalars are one. The run also checks the full rank-one inverse downdate on `G,u,v,rho`, not only its scalar corner.

Every RHS term of the two-boundary cross-identity has zero nonnegative-Hom-window eligibility: the shifted term fails `C1`, and the same-grade term fails `C1 and rho>=0`. Thus Iyama invertible-pair transport cannot start on the unchanged target state. A Schur pivot/toppling step is necessary before a wall-avoiding ladder can be used.

The D4 branch control has five shifted RHS states for which every negative `C1` coordinate has a negative paired `D1` coordinate. The JSON records them explicitly; the other controls have no such same-negative residue. This is a mechanism diagnostic, not a census or a proof of OP.

For each same-negative D4 state, the JSON also records the term dimensions of the augmented factorization bars whose Euler characteristics are the negative `u`, negative `v`, and positive `rho` entries. At the characteristic cap, the `u_8` terms are `[2,3,0,...]`: the differential is the already certified three-arm mesh quotient `k^3 -> k^2` with diagonal kernel.

The smallest literal support-incidence model also fails on every endpoint frame. It permits only identical-support edges to the same-grade RHS term and one-added-selection edges to the shifted RHS term. Maximum matchings cover `4/6` LHS states on inward A3, `55/88` on each D4 frame, and `19/36` on A4; respectively `2`, `26`, and `15` LHS states are isolated. Thus the reversed rank-one pivot exact sequence supplies the grading shift but cannot by itself realize the cross-identity state complex. Complete multi-rung AR characteristics are necessary already in inward A3.

On inward A3 the complete characteristic can be identified exactly. The bicartesian AR square `P_1 -> P_0`, `P_2 -> I_1`, with horizontal cokernel `I_0` and vertical cokernel `I_2`, adds precisely the two missing same-grade exchange edges. In each endpoint frame the resulting perfect matching is unique and consists of two identities, two shifted pivots, and two bicartesian exchanges. This is a fixed mechanism control, not a proposed pointwise matching theorem for arbitrary AR quivers.
