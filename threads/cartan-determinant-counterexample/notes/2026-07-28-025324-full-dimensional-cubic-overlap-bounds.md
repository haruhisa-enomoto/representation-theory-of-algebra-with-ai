# Full-dimensional and outer-wedge bounds for cubic overlaps

Date: 2026-07-28T02:53:24+09:00

Agent: codex, with independent proof audit by
`general_cubic_record_audit`, implementation and proof review by
`general_cubic_code_audit`, and finite-field stress testing by
`next_rank2_theory`

Status: proved/agent; verified-computationally for the stated finite tests and
benchmark

## Statement

Retain the notation of the preceding two-sided contraction theorem. Thus
`X,Y` are finite-dimensional vector spaces over an arbitrary field,

```text
p=dim X, q=dim Y,
A subset X tensor Y,       dim A=a>0,
C subset Y tensor X,       dim C=b>0,
B=tau(C),                  A intersect B=0,
```

and

```text
U_X=(A tensor X) intersect (X tensor C),
U_Y=(C tensor Y) intersect (Y tensor A).
```

Write `u=dim U_X` and `v=dim U_Y`. For a nonnegative integer `r`, define

```text
F_p^r(1,m)=min(p-1,max(m-r,0)),

F_p^r(n,m)
 = min(
     n p,
     max(
       min(p,n-1) m,
       n min(max(m-r,0),max(p-n,0))
     )
   )                                      for n>=2,

G_p^r(a,b)=min(F_p^r(a,b),F_p^r(b,a)).
```

Then the full opposite-overlap dimensions give the coupled bounds

```text
u <= G_p^v(a,b),
v <= G_q^u(a,b).                           (1)
```

Independently, outer-factor antisymmetrization gives

```text
u <= binom(p,2) q,
v <= binom(q,2) p.                         (2)
```

There is also the following small sharp strengthening:

```text
p=2, q=3, and (a=2 or b=2)  implies  u<=2. (3)
```

Factor reversal gives the corresponding statement for `v`.

## Full-dimensional contraction

The previous proof split the contraction space of `A` into a branch
containing a map of rank at least two and a common-image-line branch. The
rank-at-least-two branch is unchanged:

```text
u<=min(p,a-1)b.
```

In the common-image branch, write

```text
A=V tensor ell,             dim V=a,
C intersect (ell tensor X)=ell tensor R.
```

Then

```text
U_X=V tensor ell tensor R,
U_Y=(C intersect (Y tensor V)) tensor ell.
```

Transversality gives `R intersect V=0`. Hence the two subspaces

```text
ell tensor R,
C intersect (Y tensor V)
```

of `C` are disjoint. If `r=dim R`, this gives

```text
r+v<=b,
u=a r<=a min(b-v,max(p-a,0)).               (4)
```

Thus the former use of merely `v>0` can be replaced by the full value of
`v`.

When `a=1`, choose a generator `a_0` of `A`, and let `S subset Y` and
`V subset X` be its Schmidt supports, both of dimension `d`. There are
subspaces `R subset X` and `T subset Y` with

```text
U_X=a_0 tensor R,       dim R=u,
U_Y=T tensor a_0,       dim T=v,
S tensor R subset C,
T tensor V subset C.
```

Transversality forces both `S` not to be contained in `T` and `V` not to be
contained in `R`. If

```text
e=dim(S intersect T),   f=dim(R intersect V),
```

then

```text
b
 >= dim(S tensor R + T tensor V)
  = d(u+v)-ef
 >= u+v.
```

Consequently `u<=min(p-1,b-v)`, which is the `n=1` line of the formula.
Combining this with the unchanged rank-at-least-two branch and (4) proves
`u<=F_p^v(a,b)`. Reversing the three tensor factors exchanges `a` and `b`
while preserving `u` and `v`, giving the minimum `G_p^v(a,b)`. Exchanging
`X` and `Y` proves the second inequality in (1).

## Outer-wedge injection

Let

```text
omega_X:X tensor Y tensor X -> Lambda^2(X) tensor Y
```

wedging the two outer factors. In every characteristic, its kernel is exactly
the subspace fixed by outer-factor reversal: basiswise it is spanned by the
outer diagonals and

```text
x_i tensor y tensor x_j + x_j tensor y tensor x_i.
```

If `t in U_X` lies in this kernel, then it is fixed by outer reversal. On the
one hand `t in A tensor X`; on the other, reversing
`t in X tensor C` puts it in `B tensor X`. Therefore

```text
t in (A intersect B) tensor X=0.
```

Thus `omega_X` is injective on `U_X`, proving the first inequality in (2).
Factor reversal proves the second.

## The `(2,3,2)` strengthening

Assume `dim X=2`, `dim Y=3`, and `dim A=2`. The outer-wedge bound gives
`u<=3`. Suppose for contradiction that `u=3`, and choose a three-plane
`W subset U_X`. Its last-factor contractions span all of `A`; otherwise
`W` would lie in a two-dimensional space `A' tensor X`. Hence `W` is a
hyperplane in the four-space `A tensor X`.

Let the defining nonzero functional in `A* tensor X*` have tensor rank one
or two.

If its rank is one, suitable nonzero `a_0 in A` satisfies

```text
a_0 tensor X subset W.
```

Writing `a_0=x_0 tensor r+x_1 tensor s`, outer reversal and membership in
`X tensor C` put all four tensors

```text
x_i tensor r, x_i tensor s       (i=0,1)
```

in `B`. This puts `a_0` in `A intersect B`, a contradiction.

If the functional has rank two, choose bases so that `W` has basis

```text
a_0 tensor x_1,
a_1 tensor x_0,
-a_0 tensor x_0+a_1 tensor x_1.
```

Write

```text
a_i=x_0 tensor r_i+x_1 tensor s_i.
```

Outer reversal shows that `B` contains

```text
x_1 tensor r_0,       x_1 tensor s_0,
x_0 tensor r_1,       x_0 tensor s_1,
-x_0 tensor r_0+x_1 tensor r_1,
-x_0 tensor s_0+x_1 tensor s_1.
```

Since `A intersect B=0`, the map from `A` to `(X tensor Y)/B` is injective.
Choose a left inverse

```text
L:X tensor Y -> k^2
```

that kills `B` and sends `a_0,a_1` to the standard basis. Put

```text
f(y)=L(x_0 tensor y),    g(y)=L(x_1 tensor y).
```

The six displayed elements force

```text
g(r_0)=g(s_0)=0,
f(r_1)=f(s_1)=0,
g(r_1)=f(r_0),
g(s_1)=f(s_0).
```

The images `f(r_0),f(s_0)` are independent, so `f` has rank two and its
kernel in the three-space `Y` is one-dimensional. But that kernel contains
`r_1,s_1`, whose `g`-images are independent. This contradiction proves
`u<=2`. The signs simply become plus signs in characteristic two, so the
argument is characteristic-free. Reversing the outer factors replaces `A`
by `B` and proves the same assertion when `b=2`.

## Rank-two algebra consequence

For a determinant-minus-one finite-global-dimension rank-two algebra, put

```text
q_s=h_1(s),       a=h_2(0),       b=h_2(1).
```

Claims 10, 14, and 46 give quadratic transversality, at least two arrows in
each direction, and positive cubic layers. The actual cubic layer is a
subspace of the corresponding universal overlap. Since `G_p^r` is
nonincreasing in `r`, (1) may use the prescribed opposite cubic dimension as
a lower bound for the full universal overlap. Therefore, at each source,

```text
h_3(s)
 <= min(
      G_(q_s)^(h_3(1-s))(a,b),
      binom(q_s,2) q_(1-s),
      K_s
    ),                                             (5)
```

where `K_s=2` when

```text
(q_s,q_(1-s))=(2,3) and 2 is one of a,b,
```

and the `K_s` term is omitted otherwise.

This strictly strengthens the former nonzero-opposite-cubic estimate but
does not change the four-profile D24 or one-profile D25 arbitrary-field
bound-five frontiers.

## Exact impact

The current D27/G9 Profile/Route-1 fixture is entirely outside the new
one-sided strata and sees no change. The benchmark therefore advances to the
smallest harder complete cover that exercises the theorem: every
dimension-28 profile with a one- or two-arrow direction at `gldim<=6`,
exactly `2,626` profiles. The paired result is:

| Quantity | Previous cubic bounds | Full overlap bounds |
|---|---:|---:|
| profile screen | 40.274 s | 32.116 s |
| new overlap-stage closures | 0 | 225 |
| survivors | 342 | 281 |
| prescreen calls | 4,725 | 3,813 |
| solver calls | 3,627 | 2,919 |
| exact infeasibility audits | 1,302 | 1,035 |

Among the 225 intercepted profiles, the prior path classified 42 as generic
Route-1 closures, 43 as overlap-infeasible, 79 as uniform-Loewy closures,
and 61 as survivors. The new stage therefore avoids 912 prescreens, 708
solver calls, and 267 exact audits. Its screen time is about 20.3% lower.

In the already certified D28/G5 binary cover, the special bound removes
exactly the two former presentation entrants

```text
D28-S011-(2,3)-P472,
D28-S011-(2,3)-P489.
```

Their prescribed cubic dimensions are respectively `(3,1)` and `(3,2)`,
while (3) bounds the first component by two. This is an optimization and an
arbitrary-field structural explanation; Claim 19 already closes the whole
binary D28/G5 dimension and remains the reusable dimension-wide certificate.

## Falsification and verification

The natural hope that simultaneous nonvanishing always makes the two
separate bounds strictly incompatible is false. For any `p,q>=2`, the
arbitrary-field family

```text
A=span{x_0 tensor y_0,(x_0+x_1) tensor y_1},
B=span{(x_0+x_1) tensor y_0,x_0 tensor y_1}
```

is transverse and has `a=b=u=v=2`, attaining both former conditional bounds.
Simple proposed sum and product inequalities either remove no current
survivor or are refuted by exact cubic prefixes. In particular,
`u+v<=a+b` fails over `GF(2)` at `(p,q,a,b,u,v)=(3,2,3,3,4,3)`.

The tempting bound `p=2 => u<=min(a,b)` is also false even with both overlaps
nonzero. In `GF(2)` bit coordinates ordered by `x*q+y`, the disjoint spaces

```text
p=2, q=6,
A=(129,516,16),
B=(64,128,257,514,4,8,1040,32)
```

have `(a,b,u,v)=(3,8,4,3)`.

Independent finite checks found:

- no outer-wedge violation among `14,486,390` exhaustive disjoint pairs;
- no quantitative-coupling violation among `6,767,842` exact pairs, with
  equality in `171,750` pairs in each orientation;
- no quantitative violation in six further exact `GF(2)` orbit covers with
  `69,474` representatives standing for `6,918,472,320` raw pairs;
- no special `(2,3,2)` violation among all `2,025,912` relevant `GF(2)`
  pairs; and
- no violation in `140,000` targeted `GF(3)` and `GF(5)` samples.

These calculations are non-load-bearing checks of the arbitrary-field
proofs. The maintained code tests the formulas, source reversal, equality
boundaries, runner ordering, cache validation, and candidate rejection.

## Canonical implications

- Strengthen Claim 47 by replacing the nonzero-opposite-cubic parameter with
  the full opposite cubic dimension and adjoining the outer-wedge and
  `(2,3,2)` bounds.
- Advance the Profile/Route-1 benchmark from D27/G9 to D28/G6.
- Keep the arbitrary-field D24 and D25 bound-five frontiers unchanged.
- Mark simple coupled sum/product inequalities exhausted for the current
  runner strata.
