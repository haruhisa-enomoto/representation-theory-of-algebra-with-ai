# One-sided rank-two boundary and the dimension-six product bound

Date: 2026-07-29T08:38:20+09:00

Agent: codex, with proof development by `coupled_product_e4` and independent
audit by `audit_coupled_product`

Status: proved/agent

## Setup

Use the coupled cubic-child notation

```text
A <= X tensor Y,       C <= Y tensor X,
A intersect tau(C)=0,
E <= (A tensor X) intersect (X tensor C),
F <= (C tensor Y) intersect (Y tensor A),
```

and put

```text
e=dim E,       f=dim F,
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E),
u=dim W0,      v=dim W1.
```

The coupled product inequality is

```text
u+v <= ef.                                             (1)
```

As in the preceding coupled-product notes, extend scalars to an algebraic
closure and recompute all boundary ranks there. Flat base change preserves
transversality, the defining intersections, and their dimensions.

## One upper-rank-two boundary suffices

Suppose `e>=4` and one reduced boundary contraction space of `E` has upper
rank at most two. Then (1) holds.

Upper rank at most one makes `E` an aligned rectangular child. Assume
therefore that the upper rank is two. The reduced upper-rank-two
classification, oriented with `E` as its source, has only these possibilities:

- the essential target has dimension two;
- the operator space is contained in `R(1,1)`; or
- the primitive part is the three-dimensional alternating-matrix space.

The primitive alternative is impossible because its source has dimension
three, whereas `e>=4`. An `R(1,1)` boundary closes (1) by the
compression-hyperplane theorem from the preceding note.

It remains that the essential target is a two-plane, say
`C0<=C`, so

```text
E <= X tensor C0.
```

If the opposite boundary has upper rank `e`, its single-contraction defect is
at least `e-1`; the rank-two boundary contributes at least one, and boundary
expansion proves (1).

Otherwise every evaluation map

```text
C0 -> Y
```

obtained by contracting the last `X` factor has rank at most one. Indeed, a
rank-two evaluation is injective on `C0`, hence its tensor extension is
injective on `X tensor C0` and gives an opposite boundary contraction of
rank `e`. The space of these evaluation maps has zero common kernel: a tensor
in `C0` killed by every covector is zero. The rank-one-space dichotomy
therefore gives a fixed image line `k y<=Y`. Thus

```text
C0 <= k y tensor X,       E <= X tensor k y tensor X.
```

The common-middle coupling theorem proves (1). This exhausts the
upper-rank-two case. Exchanging the two sources gives the same criterion from
a boundary contraction space of `F`.

The classification input is C. de Seguins Pazzis, *Primitive spaces of
matrices with upper rank two over the field with two elements*,
arXiv:1405.1575v3, source lines
`165--191`
and
`204--235`.

## Six-dimensional children

If `e=6`, then

```text
u+v <= 6f.                                             (2)
```

Let `r>=s` be the upper ranks of the two reduced boundary contraction spaces
of `E`. The preceding theorem handles `s<=2`. If `r+s>=8`, the two
single-contraction defects total at least

```text
(r-1)+(s-1)>=6,
```

so boundary expansion proves (2). The only remaining rank pairs are

```text
(4,3),       (3,3).
```

For either pair, if a side has its minimal possible defect `rank-1`, the
minimal-defect compression theorem applies because
`1<=rank<=e-2`. If neither side has minimal defect, the two defects total at
least six, and expansion again proves (2).

Combining (2) with the previous dimensions and exchanging the sources yields,
over every field,

```text
min(e,f)<=6       implies       u+v<=ef.               (3)
```

## Search consequence

Every current exact D29/G6 survivor already satisfies the numerical product
bound, so (3) does not justify a redundant profile-only runner stage. Boundary
ranks can nevertheless close future presentation strata structurally. The
first dimension-only branch not covered by the coupled-product theorem has
both cubic children of dimension at least seven.

## Canonical implications

- Strengthen Claim 52 from child dimension at most five to at most six.
- Replace the two-sided upper-rank-two hypothesis by the stronger one-sided
  criterion.
- Keep the criterion available for structural presentation screens rather
  than adding a currently redundant profile-only stage.
