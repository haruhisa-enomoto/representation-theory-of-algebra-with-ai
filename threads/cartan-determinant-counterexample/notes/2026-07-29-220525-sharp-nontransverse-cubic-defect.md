# The nontransverse cubic correction is at most one

Date: 2026-07-29T22:05:25+09:00

Agent: codex

Status: proved/agent

## Theorem

Let `X,Y` be finite-dimensional vector spaces over a field, let

```text
A <= X tensor Y,       C <= Y tensor X,
E <= (A tensor X) intersect (X tensor C),
F <= (C tensor Y) intersect (Y tensor A),
```

and put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

Writing `e=dim E`, `f=dim F`, and
`g=dim(A intersect tau(C))`, one has the sharp characteristic-free bound

```text
dim W0+dim W1 <= ef+min(1,g).                         (1)
```

Thus an arbitrarily large failure of quadratic transversality costs at most
one dimension in the coupled cubic-to-quartic product bound.

## Proof

Use the structural descent from
[`2026-07-29-133400-nontransverse-coupled-product.md`](2026-07-29-133400-nontransverse-coupled-product.md).
Its line-child and aligned-rectangular terminal branches already contribute
at most `min(1,g)`, while its expansion, defect-total, and
support--rank--defect branches contribute no correction. Only the
common-middle estimate there used the full integer `g`.

Retain that branch's notation. For a fixed middle line `k y<=Y`, strip the
two displayed copies of `y` from

```text
H=E intersect (X tensor k y tensor X)
```

and regard the result as `H'<=X tensor X`, with `h=dim H'`. Put

```text
D={x in X:y tensor x tensor y in F},       j=dim D,
l=dim(H' intersect (D tensor X)),
r=dim(H' intersect (X tensor D)).
```

If `s,t` are the two fixed-middle dimensions of `F`, the two corresponding
kernel terms satisfy

```text
K0<=h(s-j)+r,       K1<=h(t-j)+l.                    (2)
```

Set `q=1` when `j>0` and `q=0` otherwise. Then

```text
l+r<=hj+q.                                           (3)
```

Indeed, for `j=0` both terms vanish. For `j=1`, the two subspaces of `H'`
meet inside the line `D tensor D`, so the dimension formula gives
`l+r<=h+1`. For `j>=2`, the elementary bounds `l,r<=h` give
`l+r<=2h<=hj`.

Combining (2)--(3) with the unchanged quotient-image estimates gives

```text
dim W0+dim W1
 <=2(e-h)f+(2h-e)(s+t)-hj+q.                         (4)
```

In this branch `2h>=e`, and the fixed-middle intersection identity gives
`s+t<=f+j`. Hence

```text
dim W0+dim W1
 <=ef+(h-e)j+q
 <=ef+q.                                             (5)
```

Compatibility injects `D` into `A intersect tau(C)`. Therefore
`q<=min(1,g)`, proving (1) in the common-middle branch. The shared-kernel
reduction invokes one strictly smaller compatible child pair, so induction
with (1) carries this single correction once rather than accumulating it.
The remaining terminal and descent branches are the unchanged branches
listed above. Scalar extension preserves every dimension and intersection
used in (1), so the algebraically closed proof descends to the original
field.

If all six input and child spaces are the unique one-dimensional compatible
spaces, then `e=f=g=1` and both `W0,W1` are one-dimensional. Thus equality
holds in (1), and the extra unit cannot be removed.

## Higher-word boundary

The proof is specific to the cubic window, whose common middle is one tensor
factor. It does not prove the analogous assertion after a longer even
parent. In particular, ordinary product equality does not by itself force a
rotation-fixed class in the long parent: exact binary coordinate examples
already have zero cyclic defect and
`dim W0+dim W1=ef`. Any higher-degree extension must use more than the
equality case of the ordinary product bound.

## Canonical implications

- Strengthen Claim 52's nontransverse bound by replacing the correction
  `g` with `min(1,g)`.
- Keep the transverse radical-profile screen unchanged: finite global
  dimension already gives `g=0` in its quadratic window.
- Do not infer the corresponding higher-word theorem or add a new runner
  screen from this proof.
