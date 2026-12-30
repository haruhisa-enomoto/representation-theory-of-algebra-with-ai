# Restricted-representable bypass top gates

Date: 2026-07-15T18:42:20+09:00

Command: `uv run python experiments/op-invariance/factor_hom_bypass_top_gates.py`

This is a targeted exact Hom-space audit of the frozen Kupisch `(2,3,4,3)`
and `kC3/J^3` controls, not an algebra census.

For `U=(mod A)/[B]`, `P` the old-wall sum, `E=End_U(P)^op`, and
`M_y=U(P,y)`, the checked one-boundary gates are

```text
v_x M_x subset J(E) M_b,
ker(M_a -> M_x) subset J(E) M_a.
```

| condition | Kupisch Q (`100` bases) | Kupisch S (`104` bases) |
|---|---:|---:|
| literal `v_x M_x=0` / mesh-kernel surjectivity | 72 | 76 |
| full faithfulness after killing `x` | 72 | 76 |
| componentwise monicity `M_a -> M_x` | 82 | 92 |
| radical boundary gate at `b` | 100 | 104 |
| radical-kernel FS gate at `a` | 100 | 104 |
| all old `x`-traces lie in `J(E)M_w` | 100 | 104 |
| old-death invariance `(OD)` | 100 | 104 |
| frame-shadowing `(FS)` | 100 | 104 |

Thus literal mesh annihilation explains only `72/100` Q bases and `76/104`
S bases; component monicity explains only `82/100` and `92/104`.  Passing to
the old-wall `E`-top closes exactly the missing bases: both radical gates hold
on all `100/104` slices.  The single boundary inclusion at `b` propagates to
`[x](P,w) subset J(E)M_w` for every old `w`, so Nakayama gives `(OD)` without
following any positive factor ladder.  The radical-kernel inclusion similarly
gives `(FS)`.

The exact top-escape condition

```text
[x](P,w) + J(E)M_w != M_w
```

is equivalent, by Nakayama, to `(U/[x])(P,w) != 0` when `M_w != 0`; it is a
tool-bearing reformulation of `(OD)`, not an independent proof.  The checked
boundary condition is genuinely stronger: it forces the whole `x`-trace into
the radical and is local to `b`.

At the `kC3/J^3` obstruction `459 -> 463`, the old-wall calculation already
fails before using the fact that `x=2` is a new projective.  At `b=8`,
`U(P0,b)=[x](P0,b)` is one-dimensional, `J(E)M_b=0`, and the base quotient is
zero.  Hence literal annihilation, radical containment, and top escape all
fail; the projective cover of `b` is precisely the toggled `x`.  The FS
radical-kernel gate still holds, agreeing with the fact that this witness
obstructs `(OD)`, not `(FS)`.
