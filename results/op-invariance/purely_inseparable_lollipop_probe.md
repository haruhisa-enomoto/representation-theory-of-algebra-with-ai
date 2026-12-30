# Purely inseparable quadratic lollipop probe

Date: `2026-07-11T20:52:37+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/purely_inseparable_lollipop_probe.py`

Conventions: right modules; `k0=F_2(t)`, `L0=k0(u)/(u^2-t)`.  Every Hom space is solved exactly.  Fac uses the sum of all Hom-image spans from all selected indecomposables; Sub uses the joint kernel of all maps to all selected indecomposables.

The classification is `S0`, `U_r`, `X_r`, `Z_r`, and `W_{r,s}` as specified in the JSON.  It gives 8 indecomposables at `m=2` and 13 at `m=3`.

| m | indecomposables | Fac closed | Sub closed | common profile |
|---:|---:|---:|---:|---|
| 2 | 8 | 24 | 24 | `[1, 2, 3, 4, 4, 4, 3, 2, 1]` |
| 3 | 13 | 64 | 64 | `[1, 2, 3, 5, 6, 7, 8, 8, 7, 6, 5, 3, 2, 1]` |

Thus `m=2` has profile `[4]_q[6]_q`; `m=3` has profile `[4]_q[8]_q(1+q^3)`.  These are respectively the parabolic Poincare quotients `P(B3)/P(A1)` and `P(B4)/P(A2)`.

This polynomial agreement is not a closure-poset dictionary.  For `m=2`, the Q/S inclusion posets have 39/42 covers, whereas the corresponding parabolic weak/Bruhat orders have 20/50.  For `m=3`, the four counts are 122/138 and 48/162.  The socle-flag functor is nonexact (already `U_2 ->> U_1` induces zero on socles), so these checks block an automatic all-`m` profile extrapolation from the valued-root classification.

Universality: if `L/k` is any purely inseparable quadratic extension, write `L=k(u)`, `u^2=a`.  Since `a` is nonsquare it is transcendental over `F_2`, so `F_2(t)` embeds into `k` by `t -> a`.  The exact Hom systems above base-change to `k`, as do every image span and joint kernel.  The certificate therefore covers every such `L/k`, not only a generic example.
