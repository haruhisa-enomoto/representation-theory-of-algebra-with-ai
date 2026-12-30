# Exact n=9 A--D exclusion for the affine-D5 `R=b+z` packet

Date: 2026-07-14T14:03:02+09:00

## Scope

This is a mechanism-guided nonrealizability test, not a positive OP census. It exhausts a theorem-containing over-approximation of the connected unvalued translation-quiver completions on exactly nine vertices after the proved strict-core, Four Terms, clean affine-D5, and F0-injective wall reductions.

Conventions: right-module AR orientation; `tau(v)` is the translate of a nonprojective target; all vertex weights and arrow valuations are one. The fixed data are `tau(u)=y`, `tau(b)=a`, `tau(x)=u`, `tau(z)=x`, `tau(y)=q`, the exact strict core, the full affine-D5 section on `{y,x,q,a,b,z}`, and the closed predecessor sets `N^-(u)={a,x,q}`, `N^-(x)={b,z,y}`. At least one of `b,z` is injective; every existing inverse-tau arm of `b` or `z` is required to be noninjective by its forced proper monomorphism into `z`. The remaining b- and z-meshes satisfy the Four Terms caps.

## Exact counts

| selected tau | inconsistent tau | admissible tau | orbit assignments | structural candidates | connected / A--D tested | fail A | fail B | accepted |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 55 | 24 | 31 | 1085738 | 70546 | 69428 | 69424 | 4 | 0 |

The larger run deliberately retains projective-injective outside `b` carriers, which the later corrected wall theorem excludes. This is a safe over-approximation, so its zero-hit result proves the desired nonexistence. The exact corrected-`b`-wall sublayer inside that over-approximation has the following counts:

| exact structural | exact disconnected | exact connected / A--D tested | exact fail A | exact fail B | exact accepted |
|---:|---:|---:|---:|---:|---:|
| 19346 | 606 | 18740 | 18736 | 4 | 0 |

No theorem-selected nine-vertex completion satisfies Igusa--Todorov A--D.

## Reproduction

Script: `experiments/op-invariance/c5_rbz_affine_d5_n9.py`

```text
bash tools/uv-run python experiments/op-invariance/c5_rbz_affine_d5_n9.py --write
```

The A--D checker is `experiments/op-invariance/it_abcd_battery.py`.
