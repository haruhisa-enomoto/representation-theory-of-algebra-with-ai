# Quaternion-valued lollipop probe

Date: `2026-07-11T23:13:29+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/quaternion_lollipop_probe.py`

Conventions: right modules over `Q`; `E=Q(i)`, `H=(-1,-1)_Q`, `C_m=H[x]/(x^m)` with central `x`, and `A_m=[[E,H],[0,C_m]]`. Every Hom space is solved exactly over `Q`. Fac uses all Hom-image spans; Sub uses the full joint kernel.

The mixed all-arrows-monic locus of the `B_(m+1)` species is `U_r`, `X_r`, `Z_r`, `W_rs`. Adjoining the separately split kernel module `S0` gives the complete list, with 8 indecomposables at `m=2` and 13 at `m=3`.

| m | indecomposables | Fac closed | Sub closed | common profile |
|---:|---:|---:|---:|---|
| 2 | 8 | 24 | 24 | `[1, 2, 3, 4, 4, 4, 3, 2, 1]` |
| 3 | 13 | 64 | 64 | `[1, 2, 3, 5, 6, 7, 8, 8, 7, 6, 5, 3, 2, 1]` |

Thus `m=2` has common profile `[4]_q[6]_q`, and `m=3` has common profile `[4]_q[8]_q(1+q^3)`. This is an exact two-case result, not an extrapolation to arbitrary `m`.

The complete minimal Horn rules agree with the independent radicial-quadratic B-type certificate, while every `Q`-Hom dimension is exactly twice the corresponding dimension there. Exactness is certified by testing every claimed minimal generating premise and every inclusion-maximal subset avoiding them. By monotonicity, the latter test rules out every extra premise. At `m=3` this uses 20 maximal Q nonpremises and 13 maximal S nonpremises; all are listed in the JSON.
