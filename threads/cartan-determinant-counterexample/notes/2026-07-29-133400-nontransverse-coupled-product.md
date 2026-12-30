# Nontransverse coupled cubic-product bound

Date: 2026-07-29T13:34:00+09:00

Agent: codex

Status: proved/agent

## Outcome

The coupled cubic-to-quartic product theorem has a sharp form without
quadratic transversality. Let `X,Y` be finite-dimensional vector spaces over
a field, let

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

Then

```text
dim W0+dim W1
 <= dim(E)dim(F)+dim(A intersect tau(C)),             (1)
```

where `tau` exchanges the two factors. Equality in the correction is already
possible when all spaces are one-dimensional. Claim 52's transverse product
bound is the special case `A intersect tau(C)=0`.

The support--rank--defect estimate used in the proof also holds with an
arbitrary last factor. Over an algebraically closed field, if

```text
H <= V tensor k y tensor Q,
```

every `Q*` contraction of `H` has rank at most `b`, and the maximal
first-factor expansion defect is `d`, then

```text
dim H<=b+d.                                           (2)
```

Over another ground field the ranks and defects may be recomputed after
extension to an algebraic closure.

## Proof of the correction

Write

```text
e=dim E, f=dim F, u=dim W0, v=dim W1,
g=dim(A intersect tau(C)).
```

The boundary-expansion, maximal-kernel, operator-space, and defect-descent
parts of the proof of Claim 52 never use transversality. The only places
where that proof used `g=0` were its line, aligned-rectangular, and
common-middle terminal cases. The following three replacements carry a
single `g` correction.

### Line child

Suppose `F=kf` and `dim E=e`. The transversality-free line-child argument
gives `u+v<=e+1`. Write

```text
W0=H tensor F,       W1=F tensor K
```

and choose nonzero first and last boundary contractions `a in A` and
`c in C` of `f`. If `u+v>e`, the images `H tensor c` and `a tensor K`
inside `E` meet. A nonzero equality

```text
h tensor c=a tensor k
```

forces `c=y tensor k` and `a=h tensor y` for some `y`, hence
`0!=a=tau(c) in A intersect tau(C)`. Thus either `u+v<=e` or `g>=1`,
and in both cases `u+v<=e+g=ef+g`. Source exchange handles `e=1`.

### Aligned rectangular child

Suppose, after factor or source reversal,

```text
E=P tensor k c,       dim P=e,
F intersect (k c tensor Y)=c tensor R,       dim R=s.
```

Then `u=es`. Contracting a nonzero final factor of `c` injects `W1` into
`F`. Its image meets `c tensor R` in dimension at most one. If that
intersection is nonzero, then `c in Y tensor P`; compatibility of
`P tensor c` implies `tau(c) in A`, while `c in C`, so `g>=1`. Therefore

```text
v<=f-s+min(1,g),
u+v<=es+f-s+min(1,g)
     <=ef+g.
```

### Common-middle slice

Fix a line `k y<=Y` and set

```text
H=E intersect (X tensor k y tensor X),       h=dim H,
F_L=F intersect (k y tensor X tensor Y),     s=dim F_L,
F_R=F intersect (Y tensor X tensor k y),     t=dim F_R.
```

Assume `2h>=e`. Define

```text
D_y={x in X:y tensor x tensor y in F},       j=dim D_y.
```

The simultaneous fixed-first/fixed-last description gives

```text
F_L intersect F_R=k y tensor D_y tensor k y.
```

Compatibility sends `x` injectively to
`x tensor y in A intersect tau(C)`, so `j<=g` and `s+t<=f+j`.

After stripping the fixed `y`, regard `H` as a subspace `H'<=X tensor X`.
Let

```text
r=dim(H' intersect (X tensor D_y)),
l=dim(H' intersect (D_y tensor X)).
```

The adjacent-overlap estimate, applied on both sides after quotienting the
last factor by `k y`, gives kernel dimensions whose sum is at most

```text
h(s+t)-(h-1)j.
```

Indeed, the two subspaces counted by `l,r` lie in `H'`, meet inside
`D_y tensor D_y`, and satisfy

```text
l+r<=min(2h,h+j^2)<=hj+j.
```

The two quotient images have ordinary adjacent-product bounds. Hence

```text
u+v
 <=2(e-h)f+(2h-e)(s+t)-(h-1)j
 <=ef+(h-e+1)j
 <=ef+j
 <=ef+g.
```

### Completion of the descent

These replacements cover the terminal alternatives in the existing
rank/defect proof:

- `min(e,f)<=3`;
- a boundary of upper rank at most two;
- a minimal-defect boundary;
- an aligned rectangular compression; and
- the asymmetric rank slice, where a large common-middle slice uses the
  preceding calculation and a smaller slice is already closed by the
  ordinary defect total.

In the remaining reduced case, both boundary upper ranks `r,s` are at least
three, their defects are at least `r,s`, and their sum is at most `e-1`.
Write the excess defects as `x,y>=1`, with `x<=y`. Maximal-kernel descent
produces a subspace of dimension `N=e-r`, selected defect at most `D=x+1`,
and opposing upper rank at most `s`. Then

```text
N-s=e-r-s>=x+y+1>=2x+1>=ceil(3D/2),
```

contradicting the support--rank--defect threshold. This proves (1).

## Proof of the arbitrary-last-factor estimate

Extend scalars to an algebraic closure. Choose a last-factor contraction
`a:H->V tensor k y` of maximal rank `r<=b`. For every other contraction
`c`,

```text
c(ker a)<=im a.                                      (3)
```

Otherwise, in rank normal form a nonzero block from `ker a` to `coker a`
makes some `(r+1)`-minor of `a+t c` a nonzero polynomial in `t`; a suitable
scalar then gives rank greater than `r`.

Choose an `r`-plane `L<=V*` whose evaluation is injective on `im a`.
Simultaneous contraction by `L` is injective on `H`: if it kills `z`, then
it kills `a(z)`, hence `a(z)=0`; by (3), every `c(z)` lies in `im a` and is
also killed, so every last-factor contraction kills `z`, whence `z=0`.
Thus the corresponding first-factor rank is `dim H`, and

```text
d>=dim H-r>=dim H-b.
```

This is (2).

## Exact boundary

The proof applies to the cubic window, where the alternating middle block is
one factor. It does not prove the tempting all-even profile inequality

```text
h_(n+2)(0)+h_(n+2)(1)
 <=h_(n+1)(0)h_(n+1)(1)+min(h_n(0),h_n(1))
```

for `n>=4`: there the two overlapping words append only one arrow at a time,
whereas collapsing the long middle word to one tensor factor changes the
child construction. New overlapping-word rigidity would be required.

## Canonical implications

- Strengthen Claim 52 by replacing its transverse opening bound with (1)
  and by allowing arbitrary `Q` in the support--rank--defect lemma.
- Retain the transverse radical-profile consequence already used by the
  runner. Do not add an all-even profile screen from this argument.
