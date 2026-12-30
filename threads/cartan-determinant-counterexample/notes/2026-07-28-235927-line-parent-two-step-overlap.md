# A line parent controls the next two universal overlap layers

Date: 2026-07-28T23:59:27+09:00

Agent: codex

Status: proved/agent; the stated dimension-29 Route-1 comparison is
verified-computationally

## Statement

Let `V_(i+2)=V_i`, let `n>=2`, and let

```text
E <= V_0 tensor ... tensor V_(n-1),       dim E=r>0,
F = kf <= V_1 tensor ... tensor V_n.
```

Choose arbitrary actual children

```text
A <= (E tensor V_n) intersect (V_0 tensor F),       dim A=u,
B <= (F tensor V_(n+1)) intersect (V_1 tensor E),   dim B=v.
```

Let `Z_0,Z_1` be their two following universal overlap spaces, with the
second tensor window shifted by two positions in each case. Then

```text
dim Z_0=uv.
```

If `u,v>0`, then `dim Z_1<=1`; if either child is zero, both following
universal spaces vanish. The source-exchanged statement is identical.

The one-step line-parent inequality gives `u+v<=r+1`. If equality holds,
then the two following universal dimensions are exactly `(uv,1)` in the
orientation above. This exact equality concerns the universal overlap
spaces. The actual next radical layers may be proper subspaces, including
zero.

All assertions hold over an arbitrary field and require no transversality or
arrow-dimension hypothesis.

For the source-indexed quotient-dual radical layers `H_d^s` of a split-basic
loopless two-vertex algebra, this gives the completion-monotone consequence

```text
dim H_n^s=r,       dim H_n^(1-s)=1,
dim H_(n+1)^s=u,   dim H_(n+1)^(1-s)=v
```

implies

```text
dim H_(n+2)^s<=uv,       dim H_(n+2)^(1-s)<=1,
```

with both upper bounds zero if `uv=0`.

## Proof of the two-step bounds

Because `F` is a line and `A<=V_0 tensor F`, there is a unique `u`-plane
`H<=V_0` such that `A=H tensor F`. Likewise there is a unique `v`-plane
`K<=V_(n+1)` such that `B=F tensor K`. Hence

```text
Z_0
 = (H tensor F tensor V_(n+1))
   intersect (V_0 tensor F tensor K)
 = H tensor F tensor K.
```

The last equality follows after choosing complements to `H` and `K`, or by
applying the quotient maps by those subspaces. Thus `dim Z_0=uv`.

When `u,v>0`, this is the full tensor-product overlap for the parent pair
`(A,B)` at degree `n+1>=3`. Claim 14's saturation-gap theorem therefore
bounds the opposite following universal overlap by one. If either child is
zero, each defining intersection for the next step contains a zero tensor
factor and both overlaps vanish.

Actual quotient-dual radical layers are subspaces of their universal
overlaps, so the displayed profile inequalities follow without assuming that
either actual child fills its universal space.

## Equality case

Assume `u+v=r+1` and first suppose `u,v>1`. Let `C` be the span of the
last-factor contractions of `f`, with `q=dim C`, and let `D` be the span of
its first-factor contractions, with `p=dim D`. Compatibility of `A` and `B`
with the parent gives

```text
H tensor C <= E,       D tensor K <= E.
```

For nonzero `a in D`, contraction at a nonzero slice of `a` injects
`ka tensor K` and maps `(H tensor C) intersect (ka tensor K)` into `C`.
Consequently

```text
r >= uq+v-q = (u-1)q+v.
```

Since `r=u+v-1` and `u>1`, this forces `q=1`. Reversing the tensor factors
similarly gives `p=1`. Thus `f` has tensor rank one at both boundary cuts.
The subspaces `H tensor C` and `D tensor K` of `E` have dimensions `u` and
`v`, whose sum is `r+1`, so they meet nontrivially. A nonzero tensor in that
intersection produces a nonzero element of `Z_1`. The preceding upper bound
then gives `dim Z_1=1`.

If `u=1`, equality gives `v=r`; if `v=1`, it gives `u=r`. One child then
saturates the preceding `r`-dimensional product bound, and Claim 14's exact
saturation relay gives the same conclusion. This includes `r=u=v=1`.

## Sharp boundary

Without `u+v=r+1`, the line-side universal dimension need not equal one. For
the same parent and child dimensions it can be zero or one. Therefore the
unconditional result is the upper bound `(uv,epsilon)` with
`epsilon in {0,1}`, not an exact nonzero actual layer.

## Maintained screen and exact comparison

The maintained certificate checks the source-oriented cap at every parent
degree and records the one-step and two-step violations separately. The
Route-1 schema is `cartan-campaign-route1-v7`; candidate and parked artifacts
must carry the current numerical schema.

The exact comparison used every one of the `6,004` dimension-29 profiles
with a one- or two-arrow direction at global-dimension bound six. The
coefficient-field label is `GF(2)`, although the screen itself is
characteristic-free.

```text
former post-relay residual                         185
with line-parent two-step screen only              155
with radical-landing screen only                   180
with both screens                                  150
```

Thus this theorem removes `30` of the former residual profiles. Those
closures are disjoint from the five additional radical-landing closures on
this fixture.

The production and two control commands were:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-line-parent-radical-landing-production.json

PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-line-parent-two-step \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-pre-line-parent-two-step.json

PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-radical-landing \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-pre-radical-landing.json
```

The run used Python `3.12.11`, `swiglpk 5.0.13` with GLPK `5.0`, and
`z3-solver 5.0.0.0`. Runtime measurements were load-affected by the separate
production hunt and are not used as performance evidence.

## Canonical implications

- Claim 54 gains the source-oriented two-step capacity and its equality
  classification.
- Claim 14 remains independently necessary: it handles arbitrary parent
  ranks and exact relays from any saturated actual child.
- The complete D29/G6 one/two-arrow Route-1 residual is now `150`, jointly
  with the radical-landing theorem recorded at the same checkpoint.
