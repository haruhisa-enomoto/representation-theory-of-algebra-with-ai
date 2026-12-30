# The saturation gap forces backward packing

Date: 2026-07-29T07:59:23+09:00

Agent: codex, with theorem selection and finite-scope audit by
`audit_dim3_canonical`

Status: proved/agent; verified-computationally on the stated exact D29/G6
residual

## Statement

Let `(V_i)` be two-periodic and let positive actual consecutive children

```text
A <= (E tensor V_n) intersect (V_0 tensor F),
B <= (F tensor V_(n+1)) intersect (V_1 tensor E)
```

have dimensions

```text
u=dim A>0,       v=dim B>0.
```

Let `D_s` be an actual following child at either source, contained in the
corresponding universal overlap of `A` and `B`. If

```text
dim D_s > uv-min(u,v),                                (1)
```

then that universal overlap has dimension exactly `uv`. Consequently the
backward-saturation bounds apply:

```text
dim(parent at source s)>=u+v-1.                       (2)
```

At a cubic parent in the split-basic rank-two finite-global-dimension
setting, quadratic transversality strengthens this to

```text
dim(parent at source s)>=u+v,
u,v<=arrow_dimension_at_source_s-1.                  (3)
```

These statements hold over every field.

## Proof

Claim 14's saturation-gap theorem says that the universal overlap of two
positive children of dimensions `u,v` has dimension either

```text
at most uv-min(u,v),       or exactly uv.
```

The actual following child `D_s` is a subspace of that universal overlap.
Condition (1) excludes the first alternative, so the universal overlap is
saturated at `uv`. Its equality normal form is the aligned middle-line form
used in the backward-saturation proof. That proof depends only on the
universal overlap being saturated, not on the actual following child filling
it. It gives (2). Claim 46's transverse cubic strengthening gives (3).

Thus the former numerical trigger

```text
dim D_s=uv
```

was sufficient but unnecessarily restrictive. The exact trigger is (1).
The strict inequality is sharp: at the boundary
`dim D_s=uv-min(u,v)`, the universal overlap may remain nonsaturated.

## Exact D29/G6 consequence

The current exact D29/G6 Route-1 residual contains 110 profiles. Applying
(1)--(3) closes exactly nine and leaves 101:

```text
D29-S039-(3,2)-P43
D29-S039-(3,2)-P227
D29-S039-(3,2)-P278
D29-S039-(3,2)-P593
D29-S043-(4,2)-P45
D29-S043-(4,2)-P212
D29-S043-(4,2)-P414
D29-S043-(4,2)-P539
D29-S043-(4,2)-P686
```

Every closure has cubic parent dimension below four, quartic children
`(u,v)=(2,2)`, and a prescribed quintic component of dimension three.
Since

```text
3 > 2*2-min(2,2)=2,
```

the universal quintic overlap is four-dimensional, while (3) requires the
corresponding cubic parent to have dimension at least four.

The exact replay is recorded in
[`rank-two-gap-forced-backward-saturation.md`](../../results/cartan-determinant-counterexample/rank-two-gap-forced-backward-saturation.md).

The live dimension-32 profile

```text
D32-S026-(3,3)-P3109:
(h1,...,h6)=((3,3),(4,4),(3,3),(2,2),(2,2),(0,2))
```

is not affected. Its relevant following components equal the nonsaturated
ceiling two rather than exceeding it. The result therefore does not justify
interrupting the active stable hunt.

## Implementation

The maintained backward-saturation certificate now records both the product
dimension `uv` and the nonsaturated ceiling `uv-min(u,v)`, and treats every
prescribed following component above the ceiling and at most the product as
forcing universal saturation. Route-1 schema v11 records the stronger
certificate. The screen remains before any feasibility or presentation
construction.

Focused boundary tests include the exact new `3>2` trigger and the live
P3109 equality boundary. The three affected campaign test groups pass in
full: 191 tests.

## Canonical implications

- Strengthen Claim 14's backward-saturation trigger from actual equality
  `dim D_s=uv` to the exact gap condition (1).
- Update the current D29/G6 residual from 110 to 101.
- Retain the live stable hunt unchanged because its current P3109 workload
  lies on, not above, the gap boundary.
