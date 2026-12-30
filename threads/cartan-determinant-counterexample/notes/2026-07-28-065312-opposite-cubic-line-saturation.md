# Opposite cubic lines force coupled quartic bounds

Date: 2026-07-28T06:53:12+09:00

Agent: codex

Status: proved/agent for the all-field theorem; verified-computationally for
the stated D29/G6 benchmark

## Setup

Let `X,Y` be finite-dimensional vector spaces over a field, let

```text
A subset X tensor Y,       C subset Y tensor X,
A intersect tau(C)=0,
```

and let

```text
E subset (A tensor X) intersect (X tensor C),
F subset (C tensor Y) intersect (Y tensor A).
```

Put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

Suppose `dim F=1`, and write

```text
p=dim X,       r=dim E>=1,
u=dim W0,      v=dim W1.
```

## Theorem

The two quartic overlaps satisfy

```text
u,v <= min(p-1,r).
```

Their total dimension satisfies

```text
u+v <= min(2p-2,r)     if r<=2,
u+v <= min(2p-2,r+1)   if r>=3.
```

Moreover,

```text
u=r implies v=0,       v=r implies u=0.
```

The component bounds and the total bounds for `r=1,2` are sharp over every
field. No sharpness assertion is made here for the `r+1` bound when `r>=3`.

## Pure-tensor factorization

We repeatedly use the following elementary fact. If

```text
0 != e tensor z = x tensor f
```

for `e in U tensor V`, `f in V tensor Z`, `x in U`, and `z in Z`, then
there is a nonzero `y in V` such that

```text
e=x tensor y,       f=y tensor z.
```

Choose a functional on `U` taking `x` to one, contract the equality, and
then cancel the nonzero vector `z`. This works over every field.

## Proof of the component bounds

Write `F=k f`. Choose a last-factor contraction of `f` which is nonzero:

```text
c=(1 tensor beta)(f) in Y tensor X.
```

The same contraction maps `X tensor F` injectively onto `X tensor k c`
and maps `E tensor Y` into `E`. Its restriction to `W0` therefore embeds
`W0` into `E`, so `u<=r`. A nonzero first-factor contraction of `f`
similarly embeds `W1` into `E`, so `v<=r`.

Since `W0 subset X tensor F` and `W1 subset F tensor X`, both dimensions
are at most `p`. Equality contradicts quadratic transversality. If
`W0=X tensor F`, the contraction above gives

```text
X tensor c subset E subset (A tensor X) intersect (X tensor C).
```

Thus `c in C`. Write `c=sum_i y_i tensor x_i` with the `x_i` independent.
Contracting the final `X` factor shows `X tensor y_i subset A` for every
`i`, hence `0!=tau(c) in A intersect tau(C)`, a contradiction.

If `W1=F tensor X`, its inclusion in `Y tensor E subset Y tensor A tensor X`
first gives `F subset Y tensor A`. Contracting the first factor of `f`
gives a nonzero `a in A subset X tensor Y`. The other child inclusion gives

```text
a tensor X subset X tensor C.
```

Writing `a=sum_i x_i tensor y_i` with the `x_i` independent shows
`y_i tensor X subset C` and hence `tau(a) in C`, again contradicting
transversality. Therefore `u,v<=p-1`.

## The general total bound

There are subspaces `H,K subset X` with

```text
W0=H tensor F,       W1=F tensor K,
dim H=u,             dim K=v.
```

Use a nonzero last-factor contraction `c in Y tensor X` and a nonzero
first-factor contraction `a in X tensor Y` of `f`. The preceding
contractions give product subspaces

```text
U=H tensor c subset E,       V=a tensor K subset E,
dim U=u,                     dim V=v.
```

Their intersection has dimension at most one. Indeed, any nonzero element
of the intersection has the form

```text
h tensor c=a tensor k.
```

Pure-tensor factorization gives a nonzero `y in Y` with

```text
a=h tensor y,       c=y tensor k.
```

The already fixed nonzero tensors `a,c` determine the lines `k h` and
`k k`, so every other intersection element is proportional to this one.
Consequently,

```text
u+v=dim(U+V)+dim(U intersect V)<=r+1.
```

Together with the component caps this gives
`u+v<=min(2p-2,r+1)`.

## Saturation

Suppose first that `u=r`. Then the contractions above force

```text
E=H tensor c,       f=c tensor y
```

for some nonzero `y`: the first equality follows from dimensions, and
varying the final contraction shows that every slice of `f` lies in `k c`.
If `W1` were nonzero, pure-tensor factorization would also give

```text
f=y' tensor a,       a tensor k in E
```

for nonzero factors. Comparing `c tensor y=y' tensor a` gives
`c=y' tensor x` and `a=x tensor y`. Membership
`a tensor k in H tensor y' tensor x` forces `x in H` and
`k y=k y'`. Now `E subset A tensor X` gives `H tensor y' subset A`,
whereas `c=y' tensor x` belongs to `C`. Thus
`0!=x tensor y' in A intersect tau(C)`, a contradiction. Hence `v=0`.

The reverse implication needs a direct argument because tensor reversal
would exchange the unequal dimensions of `E` and `F`. If `v=r`,
first-factor contractions give

```text
E=a tensor K,       f=y' tensor a.
```

If `W0` were nonzero, factorization would give
`x tensor c in E` and `f=c tensor y`. Comparing the expressions for `f`
gives `c=y' tensor z` and `a=z tensor y`. Membership
`x tensor c in a tensor K` forces `k x=k z`, `k y'=k y`, and `z in K`.
Thus `a=z tensor y` belongs to `A`, while `c=y' tensor z` belongs to `C`,
again giving a nonzero element of `A intersect tau(C)`. Hence `u=0`.

## The low-rank improvements

For `r=2`, saturation shows that if one component has dimension two then
the other vanishes; otherwise both have dimension at most one. Hence
`u+v<=2`.

For `r=1`, suppose both overlaps were nonzero. Writing `E=k e`, repeated
pure-tensor factorization gives nonzero tensors and vectors with

```text
e=x tensor c=a tensor x',
f=c tensor y=y' tensor a,
a=x tensor z,       c=z tensor x'.
```

The remaining equality

```text
z tensor x' tensor y=y' tensor x tensor z
```

forces `k x'=k x`. Therefore `tau(c)` is proportional to `a`; the child
inclusions put `c` in `C` and `a` in `A`, contradicting transversality.
Thus `u+v<=1`.

## Sharp boundaries

For any `1<=m<=p-1`, choose `x0 in X`, an `m`-plane `H subset X` not
containing `x0`, and independent `z,y in Y`. Set

```text
C=k(z tensor x0),
A=(H tensor z)+k(x0 tensor y),
E=H tensor z tensor x0,
F=k(z tensor x0 tensor y).
```

The pair is transverse and both children are compatible, while

```text
W0=H tensor z tensor x0 tensor y,       W1=0.
```

This attains `u=m=r`, and taking `m=p-1` attains the `p-1` cap. The case
`m=1` attains the line-line total cap.

For the total-two boundary, take bases `x0,x1` of `X` and `y0,y1` of `Y`
and set

```text
A=span{x1 tensor y0, x0 tensor y1},
C=span{y0 tensor x0, y1 tensor x1},
E=span{x1 tensor y0 tensor x0,
       x0 tensor y1 tensor x1},
F=span{y0 tensor x0 tensor y1}.
```

Then `p=r=2` and `u=v=1`.

## Filtered-algebra consequence

For either source `s` in the quotient-dual radical layers of a split-basic
rank-two finite-global-dimension algebra, take

```text
p=h1(s),       r=h3(s),       h3(1-s)=1.
```

Then, for `t=0,1`,

```text
h4(t)<=min(p-1,r).
```

Moreover,

```text
h4(0)+h4(1)<=r     if r<=2,
h4(0)+h4(1)<=r+1   if r>=3,
```

and `h4(t)=r` forces `h4(1-t)=0`.

## Exact implementation and benchmark

The reusable certificate is
`rank_two_opposite_cubic_line_saturation_certificate` in
`lib/cartan_rank_two/commutators.py`. Route 1 applies it after the earlier
opposite-line component screen and before the three-by-two hyperplane
screen. It checks every eligible orientation independently and intersects
the resulting component and total caps. Equality saturation is reported
only when `r<=p-1`; otherwise the component cap already excludes equality.

The paired benchmark covers every one/two-arrow profile in the complete
dimension-29 binary rank-two census at global dimension at most six:
6,004 profiles. The control disables only this new stage. Both runs use
Python 3.12.11, `swiglpk 5.0.13 / GLPK 5.0` exact rational LP, and
Z3 5.0.0 QF_LIA fallback.

| Quantity | Control | Production | Difference |
|---|---:|---:|---:|
| profile screen | 58.283 s | 41.867 s | -16.416 s |
| survivors | 325 | 237 | -88 |
| prescreen calls | 7,008 | 5,179 | -1,829 |
| solver calls | 5,441 | 4,039 | -1,402 |
| exact infeasibility audits | 2,082 | 1,580 | -502 |

The new stage intercepts 449 profiles. Relative to the control partition,
these replace 85 generic Route-1 closures, 112 overlap-infeasible outcomes,
one filtered-rank closure, 163 uniform-Loewy closures, and 88 survivors.
Timing was measured while an independent hunt was running in another
worktree, so the exact population and work counts, rather than wall time,
are the durable comparison.

Commands and machine-readable artifact paths are recorded in
[`rank-two-opposite-cubic-line-saturation.md`](../../../results/cartan-determinant-counterexample/rank-two-opposite-cubic-line-saturation.md).

## Canonical implications

- Strengthen Claim 53 by the component, coupled-total, and equality-saturation
  bounds above.
- Remove Claim 52's now-subsumed line-line total bound and retain only its
  nonredundant mixed symmetry, cyclic-trace, saturation, and higher-transition
  conclusions.
- Insert the new exact Claim-53 screen in Route 1 before the remaining
  quartic stages.
- Retain D29/G6 as the Profile/Route-1 benchmark: its production screen is
  still above the documented advancement threshold under concurrent load.
