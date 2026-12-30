# Bounded A--D completion search for the corank-five `R=b+z` core

Date: 2026-07-14T12:47:31+09:00

## Scope and conventions

- Right-module AR orientation; `tau(v)` is the translate of a nonprojective target `v`.
- Unvalued translation quivers only: every arrow has valuation `(1,1)` and every vertex weight is `1`.
- Distinguished strict core `D={a,u,b,x,z}` with `tau(u)=y`, `tau(b)=a`, `tau(x)=u`, `tau(z)=x`; `a` is the unique projective in `D`.
- The optional return `b->a` is retained; `z->a` is excluded by the proved projective-defect equation.
- Loops are forbidden only on `D`; outside loops are retained.  The edge `y->u=tau(u)->u` is separately forbidden by R7.
- The exact equality-orbit law is `s->v` iff `tau(v)->s` for every nonprojective `v`.
- The ambient length boundary `ell(x)=e_u+e_b+e'_x+e_z>0` is imposed.

This is a mechanism-guided bounded nonrealizability test, not a positive OP census.

## Exact counts

| vertices | tau extensions | core-inconsistent tau | admissible tau | assignments length-excluded | orbit assignments tested | no legal boundary | disconnected | A--D tested | fail A | accepted |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 2 | 1 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 13 | 6 | 7 | 4096 | 163 | 16 | 0 | 147 | 147 | 0 |
| 8 | 73 | 26 | 47 | 8388608 | 400702 | 3152 | 16536 | 381014 | 381014 | 0 |

No completion on at most eight vertices satisfies A--D.  Every tested candidate fails condition A.
At six vertices the only possible outside vertex is `y`.  Translation incidence ties `y->b` to the forbidden reverse `b->u` and `y->z` to `z->u`; `y->u` is R7-forbidden and the forced `y->x` is omitted from `e'_x`.  Thus no six-vertex assignment has the compulsory boundary.
At each size, the single tau extension in which `y` and all new vertices are projective is excluded before arrow enumeration by the exact projective-boundary length inequality described in the data and script.  All other tau extensions are exhaustively enumerated.

## Reproduction

Script: `experiments/op-invariance/c5_rbz_it_abcd_bounded.py`

```text
bash tools/uv-run python experiments/op-invariance/c5_rbz_it_abcd_bounded.py --write
```

The A--D checker is `experiments/op-invariance/it_abcd_battery.py`.
